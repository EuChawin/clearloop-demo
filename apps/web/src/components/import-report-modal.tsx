"use client";

import Link from "next/link";
import { useState } from "react";
import { AlertCircle, ArrowRight, CheckCircle2, FileText, Layers, ShieldAlert, X } from "lucide-react";
import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import {
  importBatchReports,
  importSingleReport,
  type ReportBatchImportResponse,
  type ReportImportRequest,
  type ReportImportResponse,
  type ReportLanguage,
  type ReportModality,
} from "@/lib/api";

interface ImportReportModalProps {
  open: boolean;
  onClose: () => void;
  onImported: () => void;
}

interface SyntheticPreset {
  key: string;
  label: string;
  patient_pseudonym: string;
  modality: ReportModality;
  department_origin: string;
  report_language: ReportLanguage;
  report_text: string;
}

const SYNTHETIC_PRESETS: SyntheticPreset[] = [
  {
    key: "bilingual-nodule",
    label: "Bilingual Pulmonary Nodule",
    patient_pseudonym: "PT-SYNTH-1042",
    modality: "CT_CHEST",
    department_origin: "ED",
    report_language: "bilingual",
    report_text:
      "CT Chest without contrast: No acute pulmonary embolism.\n" +
      "Findings: 6 mm RUL nodule, cannot rule out early neoplasm; แนะนำ repeat LDCT chest 3 mo (แพทย์ ER นัดติดตาม).\n" +
      "Impression: Small indeterminate RUL nodule.",
  },
  {
    key: "thai-tb",
    label: "Thai Presumptive TB CXR",
    patient_pseudonym: "PT-SYNTH-2088",
    modality: "CXR",
    department_origin: "OPD",
    report_language: "th",
    report_text:
      "ภาพถ่ายรังสีทรวงอก (CXR PA): พบจุดผิดปกติที่ปอดขวาบน สงสัยวัณโรคปอด แนะนำส่งเสมหะตรวจ AFB และพบแพทย์ภายใน 7 วัน",
  },
  {
    key: "normal-stable",
    label: "Normal / Stable (No Follow-Up)",
    patient_pseudonym: "PT-SYNTH-3099",
    modality: "CXR",
    department_origin: "Check-up",
    report_language: "en",
    report_text:
      "CXR PA upright: No active pulmonary infiltrate. Calcified granuloma at LLL, stable compared to 2024 film. No follow-up needed.",
  },
];

function makeSampleId(prefix: string): string {
  const suffix = Math.floor(1000 + Math.random() * 9000);
  return `SYNTH-${prefix.toUpperCase()}-${suffix}`;
}

function buildSampleCsvBatch(): string {
  const stamp = Math.floor(1000 + Math.random() * 9000);
  const nowIso = new Date().toISOString();
  return [
    "external_report_id,patient_pseudonym,modality,department_origin,report_language,report_text,signed_at",
    `BATCH-${stamp}-1,PT-SYNTH-4011,CT_CHEST,ED,bilingual,"Findings: 6 mm RUL nodule, cannot rule out early neoplasm; แนะนำ repeat LDCT chest 3 mo (แพทย์ ER นัดติดตาม).",${nowIso}`,
    `BATCH-${stamp}-2,PT-SYNTH-4022,CXR,OPD,th,"ภาพถ่ายรังสีทรวงอก: พบจุดผิดปกติที่ปอดขวาบน สงสัยวัณโรคปอด แนะนำส่งเสมหะตรวจ AFB และพบแพทย์ภายใน 7 วัน",${nowIso}`,
    `BATCH-${stamp}-3,PT-SYNTH-4033,CXR,Check-up,en,"CXR PA upright: No active pulmonary infiltrate. Calcified granuloma at LLL, stable compared to 2024 film. No follow-up needed.",${nowIso}`,
  ].join("\n");
}

export function ImportReportModal({
  open,
  onClose,
  onImported,
}: ImportReportModalProps) {
  const [mode, setMode] = useState<"single" | "batch">("single");

  const [externalReportId, setExternalReportId] = useState(() => makeSampleId("RPT"));
  const [patientPseudonym, setPatientPseudonym] = useState("PT-SYNTH-1042");
  const [modality, setModality] = useState<ReportModality>("CT_CHEST");
  const [departmentOrigin, setDepartmentOrigin] = useState("ED");
  const [reportLanguage, setReportLanguage] = useState<ReportLanguage>("bilingual");
  const [reportText, setReportText] = useState(SYNTHETIC_PRESETS[0].report_text);

  const [batchText, setBatchText] = useState(() => buildSampleCsvBatch());
  const [syntheticAttestation, setSyntheticAttestation] = useState(false);

  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [singleResult, setSingleResult] = useState<ReportImportResponse | null>(null);
  const [batchResult, setBatchResult] = useState<ReportBatchImportResponse | null>(null);

  if (!open) return null;

  function applyPreset(preset: SyntheticPreset) {
    setExternalReportId(makeSampleId(preset.key.split("-")[0]));
    setPatientPseudonym(preset.patient_pseudonym);
    setModality(preset.modality);
    setDepartmentOrigin(preset.department_origin);
    setReportLanguage(preset.report_language);
    setReportText(preset.report_text);
    setError(null);
    setSingleResult(null);
  }

  async function handleSubmit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setError(null);
    setSingleResult(null);
    setBatchResult(null);

    if (!syntheticAttestation) {
      setError("Please confirm the synthetic / non-PHI attestation before importing.");
      return;
    }

    setSubmitting(true);
    try {
      if (mode === "single") {
        const response = await importSingleReport({
          external_report_id: externalReportId,
          patient_pseudonym: patientPseudonym,
          modality,
          department_origin: departmentOrigin,
          report_language: reportLanguage,
          report_text: reportText,
          signed_at: new Date().toISOString(),
          synthetic_attestation: syntheticAttestation,
          auto_extract: true,
        });
        setSingleResult(response);
      } else {
        const trimmed = batchText.trim();
        if (!trimmed) {
          throw new Error("Paste CSV or JSON array content before importing a batch.");
        }
        if (trimmed.startsWith("[")) {
          const parsed = JSON.parse(trimmed) as ReportImportRequest[];
          const response = await importBatchReports({
            synthetic_attestation: syntheticAttestation,
            auto_extract: true,
            reports: parsed,
          });
          setBatchResult(response);
        } else {
          const response = await importBatchReports({
            synthetic_attestation: syntheticAttestation,
            auto_extract: true,
            csv_text: trimmed,
          });
          setBatchResult(response);
        }
      }
      onImported();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to import synthetic report(s).");
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <div
      role="dialog"
      aria-modal="true"
      aria-labelledby="import-report-title"
      className="fixed inset-0 z-50 flex items-center justify-center bg-slate-900/50 p-4"
    >
      <Card className="flex max-h-[90vh] w-full max-w-2xl flex-col overflow-hidden border-slate-200 bg-white shadow-lg">
        <CardHeader className="flex flex-row items-start justify-between border-b border-slate-200 pb-4">
          <div>
            <CardTitle
              id="import-report-title"
              className="flex items-center gap-2 text-base font-semibold text-slate-900"
            >
              <FileText className="h-4 w-4 text-teal-700" />
              <span>Import Synthetic Radiology Report (Use Case A)</span>
            </CardTitle>
            <p className="mt-1 text-xs text-slate-500">
              Extracts documented follow-up recommendations and checks verbatim character spans before queuing.
            </p>
          </div>
          <Button
            type="button"
            variant="ghost"
            size="icon-sm"
            onClick={onClose}
            aria-label="Close modal"
          >
            <X className="h-4 w-4" />
          </Button>
        </CardHeader>

        <CardContent className="flex-1 space-y-4 overflow-y-auto pt-4">
          {/* MODE TOGGLE */}
          <div className="flex gap-2 border-b border-slate-200 pb-3">
            <Button
              type="button"
              size="sm"
              variant={mode === "single" ? "default" : "outline"}
              className={mode === "single" ? "bg-teal-700 text-white hover:bg-teal-800" : ""}
              onClick={() => {
                setMode("single");
                setError(null);
              }}
            >
              <FileText className="mr-1.5 h-3.5 w-3.5" />
              Single Report
            </Button>
            <Button
              type="button"
              size="sm"
              variant={mode === "batch" ? "default" : "outline"}
              className={mode === "batch" ? "bg-teal-700 text-white hover:bg-teal-800" : ""}
              onClick={() => {
                setMode("batch");
                setError(null);
              }}
            >
              <Layers className="mr-1.5 h-3.5 w-3.5" />
              Batch CSV / JSON
            </Button>
          </div>

          <form onSubmit={(e) => void handleSubmit(e)} className="space-y-4">
            {mode === "single" ? (
              <>
                <div className="space-y-2">
                  <div className="text-xs font-medium text-slate-600">
                    Quick Synthetic Presets
                  </div>
                  <div className="flex flex-wrap gap-2">
                    {SYNTHETIC_PRESETS.map((preset) => (
                      <Button
                        key={preset.key}
                        type="button"
                        variant="outline"
                        size="sm"
                        onClick={() => applyPreset(preset)}
                      >
                        {preset.label}
                      </Button>
                    ))}
                  </div>
                </div>

                <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
                  <label className="space-y-1 text-xs font-medium text-slate-700">
                    <span>External Report ID</span>
                    <input
                      type="text"
                      required
                      value={externalReportId}
                      onChange={(e) => setExternalReportId(e.target.value)}
                      className="w-full rounded-md border border-slate-300 px-2.5 py-1.5 font-mono text-xs text-slate-900 focus:border-teal-600 focus:outline-none"
                    />
                  </label>

                  <label className="space-y-1 text-xs font-medium text-slate-700">
                    <span>Patient Pseudonym</span>
                    <input
                      type="text"
                      required
                      value={patientPseudonym}
                      onChange={(e) => setPatientPseudonym(e.target.value)}
                      className="w-full rounded-md border border-slate-300 px-2.5 py-1.5 font-mono text-xs text-slate-900 focus:border-teal-600 focus:outline-none"
                    />
                  </label>

                  <label className="space-y-1 text-xs font-medium text-slate-700">
                    <span>Modality</span>
                    <select
                      value={modality}
                      onChange={(e) => setModality(e.target.value as ReportModality)}
                      className="w-full rounded-md border border-slate-300 bg-white px-2.5 py-1.5 text-xs text-slate-900 focus:border-teal-600 focus:outline-none"
                    >
                      <option value="CT_CHEST">CT_CHEST</option>
                      <option value="CXR">CXR</option>
                      <option value="CT">CT</option>
                      <option value="MRI">MRI</option>
                      <option value="ULTRASOUND">ULTRASOUND</option>
                      <option value="MAMMOGRAPHY">MAMMOGRAPHY</option>
                      <option value="OTHER">OTHER</option>
                    </select>
                  </label>

                  <div className="grid grid-cols-2 gap-2">
                    <label className="space-y-1 text-xs font-medium text-slate-700">
                      <span>Department</span>
                      <input
                        type="text"
                        required
                        value={departmentOrigin}
                        onChange={(e) => setDepartmentOrigin(e.target.value)}
                        className="w-full rounded-md border border-slate-300 px-2.5 py-1.5 text-xs text-slate-900 focus:border-teal-600 focus:outline-none"
                      />
                    </label>

                    <label className="space-y-1 text-xs font-medium text-slate-700">
                      <span>Language</span>
                      <select
                        value={reportLanguage}
                        onChange={(e) =>
                          setReportLanguage(e.target.value as ReportLanguage)
                        }
                        className="w-full rounded-md border border-slate-300 bg-white px-2.5 py-1.5 text-xs text-slate-900 focus:border-teal-600 focus:outline-none"
                      >
                        <option value="bilingual">Bilingual</option>
                        <option value="en">English</option>
                        <option value="th">Thai</option>
                      </select>
                    </label>
                  </div>
                </div>

                <label className="block space-y-1 text-xs font-medium text-slate-700">
                  <span>Signed Radiology Report Text (Synthetic / Non-PHI)</span>
                  <textarea
                    rows={4}
                    required
                    value={reportText}
                    onChange={(e) => setReportText(e.target.value)}
                    className="w-full rounded-md border border-slate-300 p-2.5 text-xs leading-relaxed text-slate-900 focus:border-teal-600 focus:outline-none"
                  />
                </label>
              </>
            ) : (
              <div className="space-y-3">
                <div className="flex items-center justify-between">
                  <span className="text-xs font-medium text-slate-700">
                    CSV (with header) or JSON Array ([...])
                  </span>
                  <Button
                    type="button"
                    size="sm"
                    variant="outline"
                    onClick={() => {
                      setBatchText(buildSampleCsvBatch());
                      setBatchResult(null);
                      setError(null);
                    }}
                  >
                    Load Sample 3-Report Batch
                  </Button>
                </div>
                <textarea
                  rows={8}
                  value={batchText}
                  onChange={(e) => setBatchText(e.target.value)}
                  className="w-full rounded-md border border-slate-300 p-2.5 font-mono text-[11px] leading-relaxed text-slate-900 focus:border-teal-600 focus:outline-none"
                />
              </div>
            )}

            <label className="flex items-start gap-2 rounded-md border border-amber-200 bg-amber-50/70 p-2.5 text-xs text-amber-950">
              <input
                type="checkbox"
                checked={syntheticAttestation}
                onChange={(e) => setSyntheticAttestation(e.target.checked)}
                className="mt-0.5 h-3.5 w-3.5 accent-teal-700"
              />
              <span>
                I attest this report contains synthetic / non-PHI data only (no real patient names, HN, or citizen IDs).
              </span>
            </label>

            {error && (
              <Alert variant="destructive" className="border-rose-200 bg-rose-50 text-rose-900">
                <AlertCircle className="h-4 w-4 text-rose-700" />
                <AlertTitle>Import Rejected</AlertTitle>
                <AlertDescription className="text-xs text-rose-800">
                  {error}
                </AlertDescription>
              </Alert>
            )}

            {singleResult && (
              <div className="space-y-2 rounded-md border border-teal-200 bg-teal-50/60 p-3 text-xs text-slate-800">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <span className="flex items-center gap-1.5 font-semibold text-teal-900">
                    <CheckCircle2 className="h-4 w-4 text-teal-700" />
                    Report Imported &amp; Processed
                  </span>
                  <div className="flex flex-wrap gap-1.5">
                    <Badge variant="outline" className="bg-white text-[11px]">
                      Report: {singleResult.report.processing_status}
                    </Badge>
                    {singleResult.extraction && (
                      <Badge
                        variant="outline"
                        className={
                          singleResult.extraction.span_grounding_status === "VERIFIED_EXACT"
                            ? "border-teal-300 bg-teal-100 text-teal-900 text-[11px]"
                            : "border-amber-300 bg-amber-100 text-amber-900 text-[11px]"
                        }
                      >
                        Grounding: {singleResult.extraction.span_grounding_status}
                      </Badge>
                    )}
                    {singleResult.initial_case && (
                      <Link
                        href={`/cases/${singleResult.initial_case.id}/review`}
                        onClick={onClose}
                        className="inline-flex items-center gap-1 rounded border border-teal-300 bg-white px-2 py-0.5 font-mono text-[11px] font-medium text-teal-800 hover:bg-teal-50"
                      >
                        Open {singleResult.initial_case.case_number}
                        <ArrowRight className="h-3 w-3" />
                      </Link>
                    )}
                  </div>
                </div>

                {singleResult.extraction?.verbatim_quote && (
                  <div className="rounded border border-slate-200 bg-white p-2 text-xs text-slate-700">
                    <span className="font-medium text-slate-900">
                      Grounded Quote [{singleResult.extraction.quote_start_char}..
                      {singleResult.extraction.quote_end_char}]:
                    </span>{" "}
                    &ldquo;{singleResult.extraction.verbatim_quote}&rdquo;
                  </div>
                )}

                {singleResult.extraction?.abstention_reason && (
                  <div className="flex items-center gap-1.5 text-amber-900">
                    <ShieldAlert className="h-3.5 w-3.5 text-amber-700" />
                    <span>
                      Abstained for manual review ({singleResult.extraction.abstention_reason}).
                    </span>
                  </div>
                )}
              </div>
            )}

            {batchResult && (
              <div className="space-y-2 rounded-md border border-teal-200 bg-teal-50/60 p-3 text-xs text-slate-800">
                <div className="flex items-center justify-between font-semibold text-teal-900">
                  <span className="flex items-center gap-1.5">
                    <CheckCircle2 className="h-4 w-4 text-teal-700" />
                    Batch Processed ({batchResult.import_batch_id})
                  </span>
                </div>
                <div className="flex flex-wrap gap-2">
                  <Badge variant="outline" className="bg-white text-[11px]">
                    Imported: {batchResult.imported_count} / {batchResult.total_rows}
                  </Badge>
                  <Badge variant="outline" className="bg-white text-[11px]">
                    Skipped Duplicates: {batchResult.skipped_duplicates}
                  </Badge>
                  <Badge variant="outline" className="bg-white text-[11px]">
                    Failed Rows: {batchResult.failed_rows.length}
                  </Badge>
                </div>
                {batchResult.created_case_numbers.length > 0 && (
                  <div className="font-mono text-[11px] text-slate-700">
                    Created Cases: {batchResult.created_case_numbers.join(", ")}
                  </div>
                )}
              </div>
            )}

            <div className="flex items-center justify-end gap-2 border-t border-slate-200 pt-3">
              <Button type="button" variant="outline" size="sm" onClick={onClose}>
                Close
              </Button>
              <Button
                type="submit"
                size="sm"
                disabled={submitting}
                className="bg-teal-700 text-white hover:bg-teal-800"
              >
                {submitting
                  ? "Processing..."
                  : mode === "single"
                  ? "Import & Run Safe Extraction"
                  : "Import Batch & Run Extraction"}
              </Button>
            </div>
          </form>
        </CardContent>
      </Card>
    </div>
  );
}
