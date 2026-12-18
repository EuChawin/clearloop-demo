"use client";

import Link from "next/link";
import { useParams, useRouter } from "next/navigation";
import { useCallback, useEffect, useState } from "react";
import {
  AlertCircle,
  ArrowLeft,
  CalendarClock,
  CheckCircle2,
  ClipboardCheck,
  CopyCheck,
  FileSearch,
  History,
  ShieldAlert,
  UserCheck,
  XCircle,
} from "lucide-react";
import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";
import {
  closeCaseUnresolved,
  completeCase,
  getCaseDetail,
  getCaseDuplicates,
  overrideCaseDueDate,
  resolveCaseDuplicate,
  updateCaseAppointment,
  updateCaseAssignment,
  type AppointmentStatus,
  type CaseDetailResponse,
  type CaseDuplicatesResponse,
  type UnresolvedReasonCode,
} from "@/lib/api";
import { formatRoleLabel, getStoredSession } from "@/lib/auth";

const TRACKING_CLOSURE_ROLES = new Set([
  "coordinator_nurse",
  "clinic_nurse",
  "physician",
  "admin",
]);

function getRelativeDueLabel(dueDateStr: string | null, status: string): string | null {
  if (!dueDateStr || TERMINAL_STATUSES.has(status)) return null;
  const dueMs = new Date(`${dueDateStr}T00:00:00Z`).getTime();
  const now = new Date();
  const todayUtcMs = Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate());
  const diffDays = Math.round((dueMs - todayUtcMs) / 86400000);
  if (diffDays < 0) return `${Math.abs(diffDays)}d overdue`;
  if (diffDays === 0) return "Due today";
  return `Due in ${diffDays}d`;
}

const ASSIGNABLE_ROLES = [
  "coordinator_nurse",
  "clinic_nurse",
  "radiology_staff",
  "physician",
  "reviewer",
  "admin",
];

const APPOINTMENT_STATUSES: AppointmentStatus[] = [
  "NOT_SCHEDULED",
  "ORDER_PLACED",
  "APPOINTMENT_BOOKED",
  "REFERRAL_SENT",
  "COMPLETED",
  "CANCELLED",
];

const UNRESOLVED_REASON_CODES: UnresolvedReasonCode[] = [
  "PATIENT_DECLINED",
  "TRANSFERRED_ELSEWHERE",
  "CLINICIAN_CANCELLED",
  "UNREACHABLE_AFTER_ATTEMPTS",
  "APPOINTMENT_RESCHEDULED",
  "ALREADY_COMPLETED_EXTERNALLY",
  "DUPLICATE_CASE",
  "NOT_CLINICALLY_INDICATED",
];

const TERMINAL_STATUSES = new Set([
  "COMPLETED_CLOSED",
  "UNRESOLVED_CLOSED",
  "DISMISSED_NO_ACTION",
]);

export default function CaseTrackingDetailPage() {
  const params = useParams<{ caseId: string }>();
  const router = useRouter();
  const caseId = params.caseId;

  const [detail, setDetail] = useState<CaseDetailResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [feedback, setFeedback] = useState<string | null>(null);

  // Operational form states
  const [assignedRole, setAssignedRole] = useState("coordinator_nurse");
  const [appointmentStatus, setAppointmentStatus] =
    useState<AppointmentStatus>("NOT_SCHEDULED");
  const [appointmentDate, setAppointmentDate] = useState("");
  const [referralRef, setReferralRef] = useState("");

  const [overrideDate, setOverrideDate] = useState("");
  const [overrideReason, setOverrideReason] = useState("");

  const [completionRef, setCompletionRef] = useState("");
  const [completionNote, setCompletionNote] = useState("");

  const [unresolvedCode, setUnresolvedCode] =
    useState<UnresolvedReasonCode>("PATIENT_DECLINED");
  const [unresolvedNote, setUnresolvedNote] = useState("");
  const [duplicates, setDuplicates] = useState<CaseDuplicatesResponse | null>(null);
  const userRole = getStoredSession()?.user.role ?? null;
  const canMutateTracking = userRole !== null && TRACKING_CLOSURE_ROLES.has(userRole);

  const loadCase = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await getCaseDetail(caseId);
      setDetail(data);
      const c = data.case;
      setAssignedRole(c.assigned_role);
      setAppointmentStatus(c.appointment_status as AppointmentStatus);
      setAppointmentDate(c.appointment_date ?? "");
      setReferralRef(c.referral_reference ?? "");
      setOverrideDate(c.due_date ?? "");
      if (c.duplicate_flag) {
        const dupData = await getCaseDuplicates(caseId);
        setDuplicates(dupData);
      } else {
        setDuplicates(null);
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to load case details.");
    } finally {
      setLoading(false);
    }
  }, [caseId]);

  useEffect(() => {
    void loadCase();
  }, [loadCase]);

  async function runAction(action: () => Promise<CaseDetailResponse>, message: string, redirect = false) {
    setError(null);
    setFeedback(null);
    setSaving(true);
    try {
      const updated = await action();
      setDetail(updated);
      setFeedback(message);
      if (redirect) {
        router.push("/dashboard");
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : "Operation failed.");
    } finally {
      setSaving(false);
    }
  }

  if (loading) {
    return (
      <div className="mx-auto max-w-6xl space-y-4">
        <Skeleton className="h-8 w-64" />
        <Skeleton className="h-44 w-full" />
        <Skeleton className="h-64 w-full" />
      </div>
    );
  }

  if (!detail) {
    return (
      <div className="mx-auto max-w-4xl space-y-4">
        <Alert variant="destructive">
          <AlertCircle className="h-4 w-4" />
          <AlertTitle>Case not found</AlertTitle>
          <AlertDescription>{error ?? "Unable to load case details."}</AlertDescription>
        </Alert>
        <Link href="/dashboard" className="text-sm text-teal-700 hover:underline">
          Back to Dashboard
        </Link>
      </div>
    );
  }

  const { case: c, report, protocol_rule, status_history, audit_logs } = detail;
  const isClosed = TERMINAL_STATUSES.has(c.status);
  const relativeDue = getRelativeDueLabel(c.due_date, c.status);

  return (
    <div className="mx-auto max-w-6xl space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="flex flex-wrap items-center gap-2.5">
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
          {c.priority_tier && (
            <Badge
              variant="outline"
              className={
                c.priority_tier === "URGENT_T1"
                  ? "border-rose-200 bg-rose-50 text-rose-800"
                  : c.priority_tier === "SURVEILLANCE_T2"
                  ? "border-amber-200 bg-amber-50 text-amber-900"
                  : "border-sky-200 bg-sky-50 text-sky-900"
              }
            >
              {c.priority_tier}
            </Badge>
          )}
          <Badge
            variant="outline"
            className={
              c.status === "OVERDUE"
                ? "border-rose-300 bg-rose-50 text-xs font-medium text-rose-800"
                : "border-slate-300 bg-white text-xs"
            }
          >
            {c.status}
          </Badge>
          <Link
            href={`/cases/${c.id}/review`}
            className="inline-flex items-center gap-1 rounded border border-slate-200 bg-white px-2 py-0.5 text-xs font-medium text-teal-700 hover:bg-teal-50"
          >
            <FileSearch className="h-3 w-3" />
            Full Signed Report
          </Link>
        </div>

        <div className="flex flex-wrap items-center gap-2 text-xs text-slate-600">
          <CalendarClock className="h-4 w-4 text-slate-500" />
          <span>
            Due Date:{" "}
            <strong className="font-mono text-slate-900">{c.due_date ?? "--"}</strong>
          </span>
          {relativeDue && (
            <Badge
              variant="outline"
              className={
                c.status === "OVERDUE" || relativeDue.includes("overdue")
                  ? "border-rose-200 bg-rose-50 text-[11px] text-rose-800"
                  : "border-slate-200 bg-slate-50 text-[11px] text-slate-700"
              }
            >
              {relativeDue}
            </Badge>
          )}
          {c.due_date_overridden && (
            <Badge variant="outline" className="border-amber-300 bg-amber-50 text-[11px] text-amber-900">
              Overridden
            </Badge>
          )}
        </div>
      </div>

      {!canMutateTracking && !isClosed && (
        <Alert className="border-amber-200 bg-amber-50 text-amber-950">
          <ShieldAlert className="h-4 w-4 text-amber-700" />
          <AlertTitle>Read-Only Case Tracking</AlertTitle>
          <AlertDescription className="text-xs text-amber-900">
            Signed in as <strong>{formatRoleLabel(userRole ?? "staff")}</strong>. Case reassignment, appointment tracking, due-date override, and loop closure require Coordinator Nurse, Clinic Nurse, Physician, or Admin access.
          </AlertDescription>
        </Alert>
      )}

      {error && (
        <Alert variant="destructive" className="border-rose-200 bg-rose-50 text-rose-900">
          <AlertCircle className="h-4 w-4 text-rose-700" />
          <AlertTitle>Update Rejected</AlertTitle>
          <AlertDescription className="text-xs text-rose-800">{error}</AlertDescription>
        </Alert>
      )}

      {feedback && (
        <Alert className="border-teal-200 bg-teal-50 text-teal-900">
          <CheckCircle2 className="h-4 w-4 text-teal-700" />
          <AlertTitle>Saved</AlertTitle>
          <AlertDescription className="text-xs text-teal-800">{feedback}</AlertDescription>
        </Alert>
      )}

      {c.duplicate_flag && duplicates && duplicates.candidate_matches.length > 0 && !isClosed && (
        <Card className="border-amber-300 bg-amber-50/70 shadow-none">
          <CardHeader className="pb-2">
            <CardTitle className="flex items-center gap-2 text-sm font-semibold text-amber-950">
              <CopyCheck className="h-4 w-4 text-amber-700" />
              Potential Duplicate Follow-Up Case Detected (180-Day Lookback)
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-3 text-xs text-amber-950">
            {duplicates.candidate_matches.slice(0, 2).map((match) => (
              <div
                key={match.case_id}
                className="flex flex-wrap items-center justify-between gap-2 rounded border border-amber-200 bg-white p-2.5"
              >
                <div>
                  <span className="font-mono font-semibold text-slate-900">
                    {match.case_number}
                  </span>{" "}
                  · {match.status} · Site: {match.verified_anatomical_site ?? "--"} · Due:{" "}
                  {match.due_date ?? "--"}
                  <div className="text-[11px] text-slate-600">{match.verified_finding}</div>
                </div>
                <div className="flex items-center gap-2">
                  <Badge variant="outline" className="border-amber-300 bg-amber-50 text-[11px]">
                    Similarity: {(match.similarity_score * 100).toFixed(0)}%
                  </Badge>
                  <Button
                    type="button"
                    size="sm"
                    variant="outline"
                    disabled={saving}
                    onClick={() =>
                      void runAction(
                        () =>
                          resolveCaseDuplicate(caseId, {
                            resolution: "LINK_AS_DUPLICATE",
                            target_case_id: match.case_id,
                            note: `Linked as duplicate of ${match.case_number}`,
                          }),
                        `Linked as duplicate of ${match.case_number} and dismissed.`,
                        true
                      )
                    }
                  >
                    Link as Duplicate &amp; Dismiss
                  </Button>
                </div>
              </div>
            ))}
            <div className="flex justify-end">
              <Button
                type="button"
                size="sm"
                variant="ghost"
                disabled={saving}
                onClick={() =>
                  void runAction(
                    () =>
                      resolveCaseDuplicate(caseId, {
                        resolution: "MARK_DISTINCT",
                        note: "Confirmed clinically distinct follow-up obligation.",
                      }),
                    "Marked as distinct case.",
                    false
                  ).then(() => setDuplicates(null))
                }
              >
                Mark Distinct (Keep Active)
              </Button>
            </div>
          </CardContent>
        </Card>
      )}

      {/* VERIFIED CLINICAL OBLIGATION */}
      <Card className="border-slate-200 bg-white shadow-none">
        <CardHeader className="border-b border-slate-100 pb-3">
          <CardTitle className="flex items-center justify-between text-sm font-semibold text-slate-900">
            <span className="flex items-center gap-2">
              <ClipboardCheck className="h-4 w-4 text-teal-700" />
              Verified Clinical Obligation
            </span>
            <span className="text-xs font-normal text-slate-500">
              {report.external_report_id} · {report.modality} · {report.department_origin}
              {protocol_rule ? ` · Rule: ${protocol_rule.rule_code}` : ""}
            </span>
          </CardTitle>
        </CardHeader>
        <CardContent className="grid grid-cols-1 gap-4 pt-4 md:grid-cols-2">
          <div className="space-y-2 text-xs">
            <div>
              <span className="font-medium text-slate-500">Verified Finding:</span>{" "}
              <span className="text-slate-900">{c.verified_finding ?? "--"}</span>
            </div>
            <div>
              <span className="font-medium text-slate-500">Category / Site:</span>{" "}
              <span className="font-mono text-slate-900">
                {c.verified_category ?? "--"}
                {c.verified_anatomical_site ? ` (${c.verified_anatomical_site})` : ""}
              </span>
            </div>
            <div>
              <span className="font-medium text-slate-500">Recommended Next Step:</span>{" "}
              <span className="text-slate-900">{c.verified_recommendation ?? "--"}</span>
            </div>
            <div>
              <span className="font-medium text-slate-500">Quoted Interval:</span>{" "}
              <span className="text-slate-900">
                {c.verified_timeframe_text ?? "--"} ({c.verified_interval_days ?? "--"} days)
              </span>
            </div>
          </div>
          <div className="rounded-md border border-slate-200 bg-slate-50/80 p-3 text-xs">
            <div className="flex items-center justify-between gap-2 font-medium text-slate-700">
              <span>
                Verbatim Grounded Quote [{c.supporting_quote_start}..{c.supporting_quote_end}]:
              </span>
              <span className="text-[11px] font-normal text-slate-500">
                Signed: {new Date(report.signed_at).toLocaleString()}
              </span>
            </div>
            <p className="mt-1.5 leading-relaxed text-slate-900">
              &ldquo;{c.supporting_quote ?? "--"}&rdquo;
            </p>
          </div>
        </CardContent>
      </Card>

      {isClosed ? (
        <Card className="border-emerald-200 bg-emerald-50/60 shadow-none">
          <CardHeader className="pb-2">
            <CardTitle className="flex items-center gap-2 text-sm font-semibold text-emerald-950">
              <CheckCircle2 className="h-4 w-4 text-emerald-700" />
              Case Closed ({c.status})
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-1 text-xs text-emerald-900">
            {c.completion_reference && (
              <div>
                <strong>Completion Reference:</strong> {c.completion_reference}
              </div>
            )}
            {c.completion_evidence_note && (
              <div>
                <strong>Evidence Note:</strong> {c.completion_evidence_note}
              </div>
            )}
            {c.unresolved_reason_code && (
              <div>
                <strong>Reason Code:</strong> {c.unresolved_reason_code} —{" "}
                {c.unresolved_reason_note}
              </div>
            )}
          </CardContent>
        </Card>
      ) : (
        <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
          {/* ASSIGNMENT & APPOINTMENT */}
          <Card className="border-slate-200 bg-white shadow-none">
            <CardHeader className="border-b border-slate-100 pb-3">
              <CardTitle className="flex items-center gap-2 text-sm font-semibold text-slate-900">
                <UserCheck className="h-4 w-4 text-teal-700" />
                Ownership &amp; Appointment Tracking
              </CardTitle>
            </CardHeader>
            <CardContent className="space-y-4 pt-4">
              <fieldset
                disabled={!canMutateTracking || saving}
                className={!canMutateTracking ? "space-y-4 opacity-60" : "space-y-4"}
              >
              <div className="flex items-end gap-2">
                <label className="flex-1 space-y-1 text-xs font-medium text-slate-700">
                  <span>Assigned Operational Role</span>
                  <select
                    value={assignedRole}
                    onChange={(e) => setAssignedRole(e.target.value)}
                    className="w-full rounded-md border border-slate-300 bg-white px-2.5 py-1.5 text-xs text-slate-900"
                  >
                    {ASSIGNABLE_ROLES.map((r) => (
                      <option key={r} value={r}>
                        {formatRoleLabel(r)}
                      </option>
                    ))}
                  </select>
                </label>
                <Button
                  type="button"
                  size="sm"
                  variant="outline"
                  disabled={!canMutateTracking || saving}
                  onClick={() =>
                    void runAction(
                      () => updateCaseAssignment(caseId, { assigned_role: assignedRole }),
                      `Assigned role updated to ${formatRoleLabel(assignedRole)}.`
                    )
                  }
                >
                  Update Role
                </Button>
              </div>

              <div className="space-y-3 border-t border-slate-100 pt-3">
                <label className="block space-y-1 text-xs font-medium text-slate-700">
                  <span>Appointment / Referral Status</span>
                  <select
                    value={appointmentStatus}
                    onChange={(e) =>
                      setAppointmentStatus(e.target.value as AppointmentStatus)
                    }
                    className="w-full rounded-md border border-slate-300 bg-white px-2.5 py-1.5 text-xs text-slate-900"
                  >
                    {APPOINTMENT_STATUSES.map((st) => (
                      <option key={st} value={st}>
                        {st}
                      </option>
                    ))}
                  </select>
                </label>

                <div className="grid grid-cols-2 gap-2">
                  <label className="space-y-1 text-xs font-medium text-slate-700">
                    <span>Appointment Date</span>
                    <input
                      type="date"
                      value={appointmentDate}
                      onChange={(e) => setAppointmentDate(e.target.value)}
                      className="w-full rounded-md border border-slate-300 px-2.5 py-1.5 text-xs text-slate-900"
                    />
                  </label>
                  <label className="space-y-1 text-xs font-medium text-slate-700">
                    <span>Referral Reference</span>
                    <input
                      type="text"
                      value={referralRef}
                      onChange={(e) => setReferralRef(e.target.value)}
                      placeholder="e.g. REF-CT-2027-09"
                      className="w-full rounded-md border border-slate-300 px-2.5 py-1.5 text-xs text-slate-900"
                    />
                  </label>
                </div>

                <Button
                  type="button"
                  size="sm"
                  variant="outline"
                  disabled={saving}
                  onClick={() =>
                    void runAction(
                      () =>
                        updateCaseAppointment(caseId, {
                          appointment_status: appointmentStatus,
                          appointment_date: appointmentDate || null,
                          referral_reference: referralRef.trim() || null,
                        }),
                      "Appointment tracking updated."
                    )
                  }
                >
                  Save Appointment Status
                </Button>
              </div>

              <div className="space-y-2 border-t border-slate-100 pt-3">
                <div className="text-xs font-semibold text-slate-800">
                  Manual Due-Date Override
                </div>
                <div className="grid grid-cols-1 gap-2 sm:grid-cols-2">
                  <input
                    type="date"
                    value={overrideDate}
                    onChange={(e) => setOverrideDate(e.target.value)}
                    className="rounded-md border border-slate-300 px-2.5 py-1.5 text-xs text-slate-900"
                  />
                  <input
                    type="text"
                    value={overrideReason}
                    onChange={(e) => setOverrideReason(e.target.value)}
                    placeholder="Reason (min 10 chars)"
                    className="rounded-md border border-slate-300 px-2.5 py-1.5 text-xs text-slate-900"
                  />
                </div>
                <Button
                  type="button"
                  size="sm"
                  variant="outline"
                  disabled={!canMutateTracking || saving}
                  onClick={() =>
                    void runAction(
                      () =>
                        overrideCaseDueDate(caseId, {
                          new_due_date: overrideDate,
                          reason: overrideReason,
                        }),
                      "Due date override recorded."
                    )
                  }
                >
                  Override Due Date
                </Button>
              </div>
              </fieldset>
            </CardContent>
          </Card>

          {/* LOOP CLOSURE */}
          <Card className="border-slate-200 bg-white shadow-none">
            <CardHeader className="border-b border-slate-100 pb-3">
              <CardTitle className="flex items-center gap-2 text-sm font-semibold text-slate-900">
                <CheckCircle2 className="h-4 w-4 text-teal-700" />
                Loop Closure
              </CardTitle>
            </CardHeader>
            <CardContent className="space-y-5 pt-4">
              <fieldset
                disabled={!canMutateTracking || saving}
                className={!canMutateTracking ? "space-y-5 opacity-60" : "space-y-5"}
              >
              <form
                onSubmit={(e) => {
                  e.preventDefault();
                  void runAction(
                    () =>
                      completeCase(caseId, {
                        completion_reference: completionRef,
                        completion_evidence_note: completionNote.trim() || null,
                      }),
                    "Case marked COMPLETED_CLOSED.",
                    true
                  );
                }}
                className="space-y-3 rounded-md border border-teal-200 bg-teal-50/40 p-3"
              >
                <div className="text-xs font-semibold text-teal-950">
                  Confirm Investigation Completion
                </div>
                <label className="block space-y-1 text-xs font-medium text-slate-700">
                  <span>Completion Reference ID</span>
                  <input
                    type="text"
                    required
                    value={completionRef}
                    onChange={(e) => setCompletionRef(e.target.value)}
                    placeholder="e.g. CT-CHEST-FU-2027-0315"
                    className="w-full rounded-md border border-slate-300 bg-white px-2.5 py-1.5 text-xs text-slate-900"
                  />
                </label>
                <label className="block space-y-1 text-xs font-medium text-slate-700">
                  <span>Completion Evidence Note</span>
                  <input
                    type="text"
                    value={completionNote}
                    onChange={(e) => setCompletionNote(e.target.value)}
                    placeholder="Follow-up imaging/consultation completed; results reviewed"
                    className="w-full rounded-md border border-slate-300 bg-white px-2.5 py-1.5 text-xs text-slate-900"
                  />
                </label>
                <Button
                  type="submit"
                  size="sm"
                  disabled={saving}
                  className="bg-teal-700 text-white hover:bg-teal-800"
                >
                  Mark Completed &amp; Close Loop
                </Button>
              </form>

              <form
                onSubmit={(e) => {
                  e.preventDefault();
                  void runAction(
                    () =>
                      closeCaseUnresolved(caseId, {
                        unresolved_reason_code: unresolvedCode,
                        unresolved_reason_note: unresolvedNote,
                      }),
                    "Case closed as UNRESOLVED_CLOSED.",
                    true
                  );
                }}
                className="space-y-3 rounded-md border border-slate-200 bg-slate-50/70 p-3"
              >
                <div className="flex items-center gap-1.5 text-xs font-semibold text-slate-800">
                  <XCircle className="h-3.5 w-3.5 text-slate-600" />
                  Close as Unresolved (Structured Reason Code)
                </div>
                <select
                  value={unresolvedCode}
                  onChange={(e) =>
                    setUnresolvedCode(e.target.value as UnresolvedReasonCode)
                  }
                  className="w-full rounded-md border border-slate-300 bg-white px-2.5 py-1.5 text-xs text-slate-900"
                >
                  {UNRESOLVED_REASON_CODES.map((code) => (
                    <option key={code} value={code}>
                      {code}
                    </option>
                  ))}
                </select>
                <input
                  type="text"
                  required
                  value={unresolvedNote}
                  onChange={(e) => setUnresolvedNote(e.target.value)}
                  placeholder="Document outreach attempts or reason..."
                  className="w-full rounded-md border border-slate-300 bg-white px-2.5 py-1.5 text-xs text-slate-900"
                />
                <Button type="submit" size="sm" variant="outline" disabled={!canMutateTracking || saving}>
                  Close as Unresolved
                </Button>
              </form>
              </fieldset>
            </CardContent>
          </Card>
        </div>
      )}

      {/* AUDIT & LIFECYCLE HISTORY */}
      <Card className="border-slate-200 bg-white shadow-none">
        <CardHeader className="border-b border-slate-100 pb-3">
          <CardTitle className="flex items-center gap-2 text-sm font-semibold text-slate-900">
            <History className="h-4 w-4 text-slate-600" />
            Append-Only Audit &amp; Lifecycle Timeline
          </CardTitle>
        </CardHeader>
        <CardContent className="grid grid-cols-1 gap-4 pt-4 md:grid-cols-2">
          <div className="space-y-2">
            <div className="text-xs font-semibold uppercase tracking-wide text-slate-500">
              Status Transitions ({status_history.length})
            </div>
            {status_history.map((h) => (
              <div
                key={h.id}
                className="rounded border border-slate-200 bg-slate-50/70 p-2 text-xs"
              >
                <div className="flex items-center justify-between gap-2 font-mono text-slate-900">
                  <span>
                    {h.from_status ?? "INIT"} → {h.to_status}
                  </span>
                  <span className="text-[10px] text-slate-400">
                    {new Date(h.created_at).toLocaleString()}
                  </span>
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
                <div className="flex items-center justify-between gap-2 font-mono text-slate-900">
                  <span>
                    #{a.sequence_num} {a.action}
                  </span>
                  <span className="text-[10px] text-slate-400">
                    {new Date(a.created_at).toLocaleString()} · {a.entry_sha256.slice(0, 10)}...
                  </span>
                </div>
                <div className="text-[11px] text-slate-500">
                  {a.actor_type}
                  {a.actor_role ? ` (${formatRoleLabel(a.actor_role)})` : ""}{" "}
                  {a.reason ? `· ${a.reason}` : ""}
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
