"use client";

import Link from "next/link";
import { useParams, useRouter } from "next/navigation";
import { useCallback, useEffect, useRef, useState } from "react";
import {
  AlertCircle,
  ArrowLeft,
  CheckCircle2,
  FileText,
  History,
  ShieldAlert,
  SlidersHorizontal,
} from "lucide-react";
import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";
import {
  abstainCase,
  dismissCase,
  getCaseDetail,
  previewProtocolRule,
  verifyCase,
  type CaseDetailResponse,
  type ProtocolPreviewResponse,
} from "@/lib/api";
import { formatRoleLabel } from "@/lib/auth";

const FINDING_CATEGORIES = [
  "pulmonary_nodule",
  "lung_mass",
  "presumptive_tb",
  "pleural_effusion",
  "incidental_abdominal",
  "vascular_aneurysm",
  "other_actionable",
];

const ASSIGNABLE_ROLES = [
  "coordinator_nurse",
  "clinic_nurse",
  "radiology_staff",
  "physician",
  "reviewer",
  "admin",
];

export default function CaseReviewDetailPage() {
  const params = useParams<{ caseId: string }>();
  const router = useRouter();
  const caseId = params.caseId;

  const [detail, setDetail] = useState<CaseDetailResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);

  // Editable verification form fields
  const [finding, setFinding] = useState("");
  const [category, setCategory] = useState("pulmonary_nodule");
  const [site, setSite] = useState("");
  const [recommendation, setRecommendation] = useState("");
  const [timeframeText, setTimeframeText] = useState("");
  const [intervalDays, setIntervalDays] = useState<string>("");
  const [assignedRole, setAssignedRole] = useState("coordinator_nurse");

  // Verbatim grounded span state
  const [quoteText, setQuoteText] = useState("");
  const [quoteStart, setQuoteStart] = useState<number | null>(null);
  const [quoteEnd, setQuoteEnd] = useState<number | null>(null);

  // Deterministic protocol preview + optional override
  const [preview, setPreview] = useState<ProtocolPreviewResponse | null>(null);
  const [overrideDueDate, setOverrideDueDate] = useState("");
  const [overrideReason, setOverrideReason] = useState("");

  // Dismiss / Abstain drawer state
  const [secondaryMode, setSecondaryMode] = useState<"none" | "dismiss" | "abstain">("none");
  const [dismissReasonCode, setDismissReasonCode] = useState<
    "NOT_CLINICALLY_INDICATED" | "ALREADY_COMPLETED_EXTERNALLY" | "DUPLICATE_CASE"
  >("NOT_CLINICALLY_INDICATED");
  const [secondaryNote, setSecondaryNote] = useState("");
  const secondaryDrawerRef = useRef<HTMLDivElement | null>(null);
  const secondaryInputRef = useRef<HTMLInputElement | null>(null);

  const loadCase = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await getCaseDetail(caseId);
      setDetail(data);

      const c = data.case;
      const ext = data.extraction;
      setFinding(c.verified_finding ?? ext?.finding_summary ?? "");
      setCategory(
        c.verified_category ??
          (ext?.finding_category && ext.finding_category !== "none"
            ? ext.finding_category
            : "pulmonary_nodule")
      );
      setSite(c.verified_anatomical_site ?? ext?.anatomical_site ?? "");
      setRecommendation(c.verified_recommendation ?? ext?.recommended_action ?? "");
      setTimeframeText(c.verified_timeframe_text ?? ext?.quoted_timeframe_text ?? "");
      const days = c.verified_interval_days ?? ext?.parsed_interval_days;
      setIntervalDays(days !== null && days !== undefined ? String(days) : "");
      setAssignedRole(c.assigned_role || "coordinator_nurse");

      setQuoteText(c.supporting_quote ?? ext?.verbatim_quote ?? "");
      setQuoteStart(c.supporting_quote_start ?? ext?.quote_start_char ?? null);
      setQuoteEnd(c.supporting_quote_end ?? ext?.quote_end_char ?? null);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to load case details.");
    } finally {
      setLoading(false);
    }
  }, [caseId]);

  useEffect(() => {
    void loadCase();
  }, [loadCase]);

  useEffect(() => {
    if (!detail) return;
    let active = true;
    const parsedDays = intervalDays.trim() === "" ? null : Number(intervalDays);
    if (parsedDays !== null && (Number.isNaN(parsedDays) || parsedDays < 0)) {
      return;
    }

    async function refreshPreview() {
      if (!detail) return;
      try {
        const res = await previewProtocolRule({
          finding_category: category,
          modality: detail.report.modality,
          interval_days: parsedDays,
          signed_at: detail.report.signed_at,
        });
        if (active) setPreview(res);
      } catch {
        if (active) setPreview(null);
      }
    }

    void refreshPreview();
    return () => {
      active = false;
    };
  }, [detail, category, intervalDays]);

  useEffect(() => {
    function handleKeyDown(e: KeyboardEvent) {
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      const target = e.target as HTMLElement | null;
      const tag = target?.tagName?.toLowerCase();
      if (
        tag === "input" ||
        tag === "textarea" ||
        tag === "select" ||
        target?.isContentEditable
      ) {
        if (e.key === "Escape") {
          setSecondaryMode("none");
        }
        return;
      }

      if (e.key === "d" || e.key === "D") {
        e.preventDefault();
        setSecondaryMode((prev) => (prev === "dismiss" ? "none" : "dismiss"));
      } else if (e.key === "a" || e.key === "A") {
        e.preventDefault();
        setSecondaryMode((prev) => (prev === "abstain" ? "none" : "abstain"));
      } else if (e.key === "Escape") {
        setSecondaryMode("none");
      }
    }

    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, []);

  useEffect(() => {
    if (secondaryMode !== "none") {
      secondaryDrawerRef.current?.scrollIntoView({ behavior: "smooth", block: "center" });
      secondaryInputRef.current?.focus();
    }
  }, [secondaryMode]);

  function handleReportSelection() {
    if (!detail) return;
    const selected = window.getSelection()?.toString().trim();
    if (!selected) return;

    const fullText = detail.report.report_text;
    const idx = fullText.indexOf(selected);
    if (idx === -1) {
      setError("Selection could not be matched verbatim against the original report.");
      return;
    }
    if (fullText.indexOf(selected, idx + 1) !== -1) {
      setError("Selected snippet appears multiple times; highlight a slightly longer unique phrase.");
      return;
    }
    setError(null);
    setQuoteText(selected);
    setQuoteStart(idx);
    setQuoteEnd(idx + selected.length);
  }

  async function handleVerify(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    if (!detail) return;
    setError(null);

    if (quoteStart === null || quoteEnd === null || !quoteText) {
      setError("A grounded verbatim quote from the left pane is required before verifying.");
      return;
    }

    const parsedDays = intervalDays.trim() === "" ? null : Number(intervalDays);
    setSubmitting(true);
    try {
      await verifyCase(caseId, {
        verification_outcome:
          detail.case.status === "ABSTAINED_MANUAL_REVIEW"
            ? "MANUALLY_ENTERED"
            : "VERIFIED_AS_EXTRACTED",
        verified_finding: finding,
        verified_category: category,
        verified_anatomical_site: site.trim() || null,
        verified_recommendation: recommendation,
        verified_timeframe_text: timeframeText.trim() || null,
        verified_interval_days: parsedDays,
        supporting_quote: quoteText,
        supporting_quote_start: quoteStart,
        supporting_quote_end: quoteEnd,
        assigned_role: assignedRole,
        override_due_date: overrideDueDate.trim() || null,
        override_reason: overrideDueDate.trim() ? overrideReason.trim() : null,
      });
      router.push("/dashboard");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Verification failed.");
    } finally {
      setSubmitting(false);
    }
  }

  async function handleSecondarySubmit() {
    if (!secondaryNote.trim()) {
      setError("A reason note is required before submitting.");
      return;
    }
    setError(null);
    setSubmitting(true);
    try {
      if (secondaryMode === "dismiss") {
        await dismissCase(caseId, {
          reason_code: dismissReasonCode,
          note: secondaryNote.trim(),
        });
      } else if (secondaryMode === "abstain") {
        await abstainCase(caseId, {
          target_role: assignedRole,
          note: secondaryNote.trim(),
        });
      }
      router.push("/dashboard");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Action failed.");
    } finally {
      setSubmitting(false);
    }
  }

  if (loading) {
    return (
      <div className="mx-auto max-w-7xl space-y-4">
        <Skeleton className="h-8 w-64" />
        <div className="grid grid-cols-1 gap-6 lg:grid-cols-12">
          <Skeleton className="h-96 lg:col-span-5" />
          <Skeleton className="h-96 lg:col-span-7" />
        </div>
      </div>
    );
  }

  if (!detail) {
    return (
      <div className="mx-auto max-w-4xl space-y-4">
        <Alert variant="destructive">
          <AlertCircle className="h-4 w-4" />
          <AlertTitle>Unable to load case</AlertTitle>
          <AlertDescription>{error ?? "Case not found."}</AlertDescription>
        </Alert>
        <Link href="/dashboard" className="text-sm text-teal-700 hover:underline">
          Back to Dashboard
        </Link>
      </div>
    );
  }

  const { case: c, report, extraction, status_history, audit_logs } = detail;
  const fullText = report.report_text;
  const hasValidHighlight =
    quoteStart !== null &&
    quoteEnd !== null &&
    quoteStart >= 0 &&
    quoteEnd <= fullText.length &&
    quoteStart < quoteEnd &&
    fullText.slice(quoteStart, quoteEnd) === quoteText;

  return (
    <div className="mx-auto max-w-7xl space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="flex items-center gap-3">
          <Link
            href="/dashboard"
            className="inline-flex items-center gap-1 text-xs font-medium text-slate-600 hover:text-slate-900"
          >
            <ArrowLeft className="h-3.5 w-3.5" />
            Dashboard
          </Link>
          <span className="text-slate-300">/</span>
          <h2 className="font-mono text-base font-semibold text-slate-900">
            {c.case_number}
          </h2>
          <Badge variant="outline" className="font-mono text-xs">
            {c.patient_pseudonym}
          </Badge>
          <Badge
            variant="outline"
            className={
              c.status === "ABSTAINED_MANUAL_REVIEW"
                ? "border-amber-300 bg-amber-50 text-amber-900"
                : "border-teal-200 bg-teal-50 text-teal-900"
            }
          >
            {c.status}
          </Badge>
        </div>
        <div className="flex flex-wrap items-center gap-3 text-xs text-slate-500">
          <span>
            Report: <span className="font-mono">{report.external_report_id}</span> ·{" "}
            {report.modality} · {report.department_origin}
          </span>
          <span className="hidden sm:inline-flex items-center gap-1.5 rounded border border-slate-200 bg-white px-2 py-0.5 text-[11px] text-slate-600">
            Shortcuts: <kbd className="rounded bg-slate-100 px-1 font-mono text-[10px]">D</kbd> Dismiss ·{" "}
            <kbd className="rounded bg-slate-100 px-1 font-mono text-[10px]">A</kbd> Abstain ·{" "}
            <kbd className="rounded bg-slate-100 px-1 font-mono text-[10px]">Esc</kbd> Close Drawer
          </span>
        </div>
      </div>

      {c.status === "ABSTAINED_MANUAL_REVIEW" && (
        <Alert className="border-amber-300 bg-amber-50 text-amber-950">
          <ShieldAlert className="h-4 w-4 text-amber-700" />
          <AlertTitle>AI Abstained — Manual Verification Required</AlertTitle>
          <AlertDescription className="text-xs text-amber-900">
            Reason: <span className="font-mono">{extraction?.abstention_reason ?? "manual_review"}</span>.
            Highlight the exact supporting passage on the left report text to ground this case before verifying.
          </AlertDescription>
        </Alert>
      )}

      {error && (
        <Alert variant="destructive" className="border-rose-200 bg-rose-50 text-rose-900">
          <AlertCircle className="h-4 w-4 text-rose-700" />
          <AlertTitle>Verification Error</AlertTitle>
          <AlertDescription className="text-xs text-rose-800">{error}</AlertDescription>
        </Alert>
      )}

      <div className="grid grid-cols-1 gap-6 lg:grid-cols-12">
        {/* LEFT PANE: IMMUTABLE REPORT + HIGHLIGHT */}
        <Card className="border-slate-200 bg-white shadow-none lg:col-span-5">
          <CardHeader className="border-b border-slate-100 pb-3">
            <CardTitle className="flex items-center justify-between text-sm font-semibold text-slate-900">
              <span className="flex items-center gap-2">
                <FileText className="h-4 w-4 text-teal-700" />
                Signed Radiology Report
              </span>
              {hasValidHighlight ? (
                <Badge variant="outline" className="border-teal-200 bg-teal-50 text-[11px] text-teal-900">
                  VERIFIED_EXACT [{quoteStart}..{quoteEnd}]
                </Badge>
              ) : (
                <Badge variant="outline" className="border-amber-300 bg-amber-50 text-[11px] text-amber-900">
                  Ungrounded — Select Text
                </Badge>
              )}
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-3 pt-4">
            <div
              onMouseUp={handleReportSelection}
              className="rounded-md border border-slate-200 bg-slate-50/70 p-4 text-sm leading-relaxed whitespace-pre-wrap text-slate-800 select-text"
            >
              {hasValidHighlight && quoteStart !== null && quoteEnd !== null ? (
                <>
                  <span>{fullText.slice(0, quoteStart)}</span>
                  <mark className="rounded bg-amber-200/90 px-0.5 font-medium text-slate-950">
                    {fullText.slice(quoteStart, quoteEnd)}
                  </mark>
                  <span>{fullText.slice(quoteEnd)}</span>
                </>
              ) : (
                fullText
              )}
            </div>
            <p className="text-[11px] text-slate-500">
              Tip: Drag-select any unique sentence in the report above to update the supporting quote offsets manually.
            </p>
            <div className="rounded border border-slate-200 bg-white p-2.5 text-xs text-slate-600">
              <div className="font-medium text-slate-800">
                {hasValidHighlight
                  ? "Verified Grounded Quote:"
                  : "Unverified AI Quote (Mismatch — Not Grounded):"}
              </div>
              <div className="mt-1 leading-relaxed text-slate-800">
                {quoteText ? `“${quoteText}”` : "None selected yet"}
              </div>
            </div>
          </CardContent>
        </Card>

        {/* RIGHT PANE: STRUCTURED VERIFICATION & PROTOCOL PREVIEW */}
        <Card className="border-slate-200 bg-white shadow-none lg:col-span-7">
          <CardHeader className="border-b border-slate-100 pb-3">
            <CardTitle className="flex items-center gap-2 text-sm font-semibold text-slate-900">
              <CheckCircle2 className="h-4 w-4 text-teal-700" />
              Structured Verification &amp; Deterministic Protocol Rule
            </CardTitle>
          </CardHeader>
          <CardContent className="pt-4">
            <form onSubmit={(e) => void handleVerify(e)} className="space-y-4">
              <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
                <label className="space-y-1 text-xs font-medium text-slate-700 sm:col-span-2">
                  <span>Documented Finding Summary</span>
                  <input
                    type="text"
                    required
                    value={finding}
                    onChange={(e) => setFinding(e.target.value)}
                    className="w-full rounded-md border border-slate-300 px-2.5 py-1.5 text-xs text-slate-900 focus:border-teal-600 focus:outline-none"
                  />
                </label>

                <label className="space-y-1 text-xs font-medium text-slate-700">
                  <span>Finding Category (Protocol Key)</span>
                  <select
                    value={category}
                    onChange={(e) => setCategory(e.target.value)}
                    className="w-full rounded-md border border-slate-300 bg-white px-2.5 py-1.5 text-xs text-slate-900 focus:border-teal-600 focus:outline-none"
                  >
                    {FINDING_CATEGORIES.map((cat) => (
                      <option key={cat} value={cat}>
                        {cat}
                      </option>
                    ))}
                  </select>
                </label>

                <label className="space-y-1 text-xs font-medium text-slate-700">
                  <span>Anatomical Site</span>
                  <input
                    type="text"
                    value={site}
                    onChange={(e) => setSite(e.target.value)}
                    placeholder="e.g. RUL"
                    className="w-full rounded-md border border-slate-300 px-2.5 py-1.5 text-xs text-slate-900 focus:border-teal-600 focus:outline-none"
                  />
                </label>

                <label className="space-y-1 text-xs font-medium text-slate-700 sm:col-span-2">
                  <span>Recommended Follow-Up Action</span>
                  <input
                    type="text"
                    required
                    value={recommendation}
                    onChange={(e) => setRecommendation(e.target.value)}
                    className="w-full rounded-md border border-slate-300 px-2.5 py-1.5 text-xs text-slate-900 focus:border-teal-600 focus:outline-none"
                  />
                </label>

                <label className="space-y-1 text-xs font-medium text-slate-700">
                  <span>Quoted Timeframe Text</span>
                  <input
                    type="text"
                    value={timeframeText}
                    onChange={(e) => setTimeframeText(e.target.value)}
                    placeholder="e.g. 3 mo"
                    className="w-full rounded-md border border-slate-300 px-2.5 py-1.5 text-xs text-slate-900 focus:border-teal-600 focus:outline-none"
                  />
                </label>

                <label className="space-y-1 text-xs font-medium text-slate-700">
                  <span>Interval (Days)</span>
                  <input
                    type="number"
                    min={0}
                    max={3650}
                    value={intervalDays}
                    onChange={(e) => setIntervalDays(e.target.value)}
                    className="w-full rounded-md border border-slate-300 px-2.5 py-1.5 text-xs text-slate-900 focus:border-teal-600 focus:outline-none"
                  />
                </label>

                <label className="space-y-1 text-xs font-medium text-slate-700">
                  <span>Assigned Operational Role</span>
                  <select
                    value={assignedRole}
                    onChange={(e) => setAssignedRole(e.target.value)}
                    className="w-full rounded-md border border-slate-300 bg-white px-2.5 py-1.5 text-xs text-slate-900 focus:border-teal-600 focus:outline-none"
                  >
                    {ASSIGNABLE_ROLES.map((role) => (
                      <option key={role} value={role}>
                        {role}
                      </option>
                    ))}
                  </select>
                </label>
              </div>

              {/* DETERMINISTIC PROTOCOL PREVIEW */}
              <div className="rounded-md border border-slate-200 bg-slate-50/80 p-3 text-xs">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <span className="flex items-center gap-1.5 font-semibold text-slate-900">
                    <SlidersHorizontal className="h-3.5 w-3.5 text-teal-700" />
                    Deterministic Protocol Rule Preview
                  </span>
                  {preview?.matched_rule ? (
                    <Badge variant="outline" className="border-teal-200 bg-teal-50 font-mono text-[11px] text-teal-900">
                      {preview.matched_rule.rule_code}
                    </Badge>
                  ) : (
                    <Badge variant="outline" className="border-amber-300 bg-amber-50 text-[11px] text-amber-900">
                      No Matching Rule
                    </Badge>
                  )}
                </div>

                {preview && !preview.fallback_required && preview.matched_rule ? (
                  <div className="mt-2 grid grid-cols-1 gap-2 text-slate-700 sm:grid-cols-3">
                    <div>
                      <span className="text-slate-500">Priority Tier:</span>{" "}
                      <span className="font-semibold text-slate-900">{preview.priority_tier}</span>
                    </div>
                    <div>
                      <span className="text-slate-500">Computed Due Date:</span>{" "}
                      <span className="font-mono font-semibold text-slate-900">
                        {preview.calculated_due_date}
                      </span>
                    </div>
                    <div>
                      <span className="text-slate-500">Rule Role:</span>{" "}
                      <span className="font-medium text-slate-900">
                        {preview.default_assigned_role
                          ? formatRoleLabel(preview.default_assigned_role)
                          : "--"}
                      </span>
                    </div>
                    <div className="text-[11px] text-slate-500 sm:col-span-3">
                      {preview.matched_rule.clinical_guideline_ref}
                    </div>
                  </div>
                ) : (
                  <p className="mt-1.5 text-amber-900">
                    {preview?.reason ?? "No active protocol rule matched; enter manual due-date override below."}
                  </p>
                )}
              </div>

              {/* OPTIONAL MANUAL OVERRIDE */}
              <div className="grid grid-cols-1 gap-3 rounded-md border border-slate-200 p-3 sm:grid-cols-2">
                <label className="space-y-1 text-xs font-medium text-slate-700">
                  <span>Manual Due-Date Override (Optional)</span>
                  <input
                    type="date"
                    value={overrideDueDate}
                    onChange={(e) => setOverrideDueDate(e.target.value)}
                    className="w-full rounded-md border border-slate-300 px-2.5 py-1.5 text-xs text-slate-900 focus:border-teal-600 focus:outline-none"
                  />
                </label>
                <label className="space-y-1 text-xs font-medium text-slate-700">
                  <span>Override Reason (Required if date set)</span>
                  <input
                    type="text"
                    value={overrideReason}
                    onChange={(e) => setOverrideReason(e.target.value)}
                    placeholder="Clinician requested earlier date"
                    className="w-full rounded-md border border-slate-300 px-2.5 py-1.5 text-xs text-slate-900 focus:border-teal-600 focus:outline-none"
                  />
                </label>
              </div>

              <div className="flex flex-wrap items-center justify-between gap-2 border-t border-slate-200 pt-3">
                <div className="flex gap-2">
                  <Button
                    type="button"
                    variant="outline"
                    size="sm"
                    onClick={() =>
                      setSecondaryMode(secondaryMode === "dismiss" ? "none" : "dismiss")
                    }
                  >
                    Dismiss (No Action)
                  </Button>
                  <Button
                    type="button"
                    variant="outline"
                    size="sm"
                    onClick={() =>
                      setSecondaryMode(secondaryMode === "abstain" ? "none" : "abstain")
                    }
                  >
                    Escalate / Abstain
                  </Button>
                </div>

                <Button
                  type="submit"
                  size="sm"
                  disabled={submitting || !hasValidHighlight}
                  className="bg-teal-700 text-white hover:bg-teal-800"
                >
                  {submitting ? "Verifying..." : "Verify & Queue to Active"}
                </Button>
              </div>
            </form>

            {secondaryMode !== "none" && (
              <div
                ref={secondaryDrawerRef}
                className="mt-4 space-y-3 rounded-md border border-slate-200 bg-slate-50 p-3"
              >
                <div className="text-xs font-semibold text-slate-800">
                  {secondaryMode === "dismiss"
                    ? "Dismiss Case (No Follow-Up Required)"
                    : "Escalate / Hold for Manual Review"}
                </div>
                {secondaryMode === "dismiss" && (
                  <select
                    value={dismissReasonCode}
                    onChange={(e) =>
                      setDismissReasonCode(
                        e.target.value as
                          | "NOT_CLINICALLY_INDICATED"
                          | "ALREADY_COMPLETED_EXTERNALLY"
                          | "DUPLICATE_CASE"
                      )
                    }
                    className="w-full rounded-md border border-slate-300 bg-white px-2.5 py-1.5 text-xs text-slate-900"
                  >
                    <option value="NOT_CLINICALLY_INDICATED">NOT_CLINICALLY_INDICATED</option>
                    <option value="ALREADY_COMPLETED_EXTERNALLY">
                      ALREADY_COMPLETED_EXTERNALLY
                    </option>
                    <option value="DUPLICATE_CASE">DUPLICATE_CASE</option>
                  </select>
                )}
                <input
                  ref={secondaryInputRef}
                  type="text"
                  value={secondaryNote}
                  onChange={(e) => setSecondaryNote(e.target.value)}
                  placeholder="Enter required explanation note..."
                  className="w-full rounded-md border border-slate-300 bg-white px-2.5 py-1.5 text-xs text-slate-900"
                />
                <div className="flex justify-end gap-2">
                  <Button
                    type="button"
                    variant="ghost"
                    size="sm"
                    onClick={() => setSecondaryMode("none")}
                  >
                    Cancel
                  </Button>
                  <Button
                    type="button"
                    size="sm"
                    variant="destructive"
                    disabled={submitting}
                    onClick={() => void handleSecondarySubmit()}
                  >
                    Confirm
                  </Button>
                </div>
              </div>
            )}
          </CardContent>
        </Card>
      </div>

      {/* AUDIT & STATUS TIMELINE */}
      <Card className="border-slate-200 bg-white shadow-none">
        <CardHeader className="border-b border-slate-100 pb-3">
          <CardTitle className="flex items-center gap-2 text-sm font-semibold text-slate-900">
            <History className="h-4 w-4 text-slate-600" />
            Append-Only Audit &amp; Status History
          </CardTitle>
        </CardHeader>
        <CardContent className="grid grid-cols-1 gap-4 pt-4 md:grid-cols-2">
          <div className="space-y-2">
            <div className="text-xs font-semibold uppercase tracking-wide text-slate-500">
              Lifecycle Transitions ({status_history.length})
            </div>
            {status_history.map((h) => (
              <div
                key={h.id}
                className="rounded border border-slate-200 bg-slate-50/70 p-2 text-xs"
              >
                <div className="font-mono text-slate-900">
                  {h.from_status ?? "INIT"} → {h.to_status}
                </div>
                <div className="text-[11px] text-slate-500">
                  {h.actor_type} {h.note ? `· ${h.note}` : ""}
                </div>
              </div>
            ))}
          </div>
          <div className="space-y-2">
            <div className="text-xs font-semibold uppercase tracking-wide text-slate-500">
              Immutable Audit Log ({audit_logs.length})
            </div>
            {audit_logs.map((a) => (
              <div
                key={a.id}
                className="rounded border border-slate-200 bg-slate-50/70 p-2 text-xs"
              >
                <div className="flex items-center justify-between font-mono text-slate-900">
                  <span>
                    #{a.sequence_num} {a.action}
                  </span>
                  <span className="text-[10px] text-slate-400">
                    {a.entry_sha256.slice(0, 10)}...
                  </span>
                </div>
                <div className="text-[11px] text-slate-500">
                  {a.actor_type} {a.reason ? `· ${a.reason}` : ""}
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
