import {
  clearStoredSession,
  getAccessToken,
  setStoredSession,
  type AuthSession,
  type AuthUserSummary,
} from "@/lib/auth";

export const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_BASE_URL?.replace(/\/$/, "") ||
  "http://localhost:8000/api/v1";

export interface DatabaseHealth {
  connected: boolean;
  dialect: string;
  migration_revision: string | null;
}

export interface HealthResponse {
  status: "ok" | "degraded" | string;
  service: string;
  version: string;
  database: DatabaseHealth;
  environment: string;
  synthetic_dev_only: boolean;
}

export interface CaseSummaryItem {
  id: string;
  case_number: string;
  patient_pseudonym: string;
  status: string;
  priority_tier: string | null;
  due_date: string | null;
  assigned_role: string;
  next_required_action: string | null;
  duplicate_flag: boolean;
}

export interface CaseSummaryCounts {
  pending_review: number;
  active: number;
  overdue: number;
  completed: number;
}

export type DashboardBucket =
  | "pending_review"
  | "active"
  | "overdue"
  | "completed";

export type ReportModality =
  | "CXR"
  | "CT"
  | "CT_CHEST"
  | "MRI"
  | "ULTRASOUND"
  | "MAMMOGRAPHY"
  | "OTHER";

export type ReportLanguage = "en" | "th" | "bilingual";

export interface ReportImportRequest {
  external_report_id: string;
  patient_pseudonym: string;
  modality: ReportModality;
  study_description?: string | null;
  department_origin: string;
  ordering_clinician_ref?: string | null;
  report_language: ReportLanguage;
  report_text: string;
  signed_at: string;
  synthetic_attestation: boolean;
  auto_extract?: boolean;
}

export interface ReportData {
  id: string;
  external_report_id: string;
  patient_pseudonym: string;
  modality: string;
  department_origin: string;
  report_language: string;
  report_text: string;
  report_text_sha256: string;
  signed_at: string;
  import_source: string;
  processing_status: string;
  created_at: string;
}

export interface ExtractionData {
  id: string;
  report_id: string;
  model_provider: string;
  model_name: string;
  finding_summary: string | null;
  finding_category: string | null;
  anatomical_site: string | null;
  recommended_action: string | null;
  quoted_timeframe_text: string | null;
  parsed_interval_days: number | null;
  certainty: string;
  prior_comparison: string;
  verbatim_quote: string | null;
  quote_start_char: number | null;
  quote_end_char: number | null;
  span_grounding_status: string;
  ai_confidence: string | number | null;
  abstention_status: string;
  abstention_reason: string | null;
}

export interface ReportImportResponse {
  report: ReportData;
  extraction: ExtractionData | null;
  initial_case: CaseSummaryItem | null;
}

export interface ProtocolRule {
  id: string;
  rule_code: string;
  rule_name: string;
  finding_category: string;
  modality_filter: string | null;
  min_interval_days: number | null;
  max_interval_days: number | null;
  priority_tier: string;
  sla_due_days: number;
  anchor_basis: string;
  reminder_lead_days: number;
  escalation_grace_days: number;
  default_assigned_role: string;
  clinical_guideline_ref: string;
  version: number;
  is_active: boolean;
}

export interface ProtocolPreviewRequest {
  finding_category: string;
  modality: string;
  interval_days: number | null;
  signed_at: string;
}

export interface ProtocolPreviewResponse {
  matched_rule: ProtocolRule | null;
  priority_tier: string | null;
  calculated_due_date: string | null;
  default_assigned_role: string | null;
  anchor_date: string | null;
  fallback_required: boolean;
  reason: string;
}

export interface CaseStatusHistoryItem {
  id: string;
  case_id: string;
  from_status: string | null;
  to_status: string;
  actor_type: string;
  reason_code: string | null;
  note: string | null;
  created_at: string;
}

export interface AuditLogEntry {
  id: string;
  sequence_num: number;
  entity_type: string;
  entity_id: string;
  action: string;
  actor_type: string;
  actor_role: string | null;
  reason: string | null;
  entry_sha256: string;
  created_at: string;
}

export interface CaseDetailData {
  id: string;
  case_number: string;
  report_id: string;
  extraction_id: string | null;
  patient_pseudonym: string;
  status: string;
  verification_outcome: string | null;
  verified_finding: string | null;
  verified_category: string | null;
  verified_anatomical_site: string | null;
  verified_recommendation: string | null;
  verified_timeframe_text: string | null;
  verified_interval_days: number | null;
  supporting_quote: string | null;
  supporting_quote_start: number | null;
  supporting_quote_end: number | null;
  human_edited_flag: boolean;
  protocol_rule_id: string | null;
  priority_tier: string | null;
  due_date: string | null;
  due_date_overridden: boolean;
  due_date_override_reason: string | null;
  assigned_role: string;
  appointment_status: string;
  appointment_date: string | null;
  referral_reference: string | null;
  completion_reference: string | null;
  completion_evidence_note: string | null;
  completed_at: string | null;
  unresolved_reason_code: string | null;
  unresolved_reason_note: string | null;
  duplicate_flag?: boolean;
  next_required_action: string | null;
  verified_at: string | null;
  created_at: string;
  updated_at: string;
}

export interface CaseDetailResponse {
  case: CaseDetailData;
  report: ReportData;
  extraction: ExtractionData | null;
  protocol_rule: ProtocolRule | null;
  status_history: CaseStatusHistoryItem[];
  audit_logs: AuditLogEntry[];
}

export interface CaseVerifyRequest {
  verification_outcome:
    | "VERIFIED_AS_EXTRACTED"
    | "VERIFIED_WITH_EDITS"
    | "MANUALLY_ENTERED";
  verified_finding: string;
  verified_category: string;
  verified_anatomical_site?: string | null;
  verified_recommendation: string;
  verified_timeframe_text?: string | null;
  verified_interval_days?: number | null;
  supporting_quote: string;
  supporting_quote_start: number;
  supporting_quote_end: number;
  assigned_role?: string | null;
  override_due_date?: string | null;
  override_reason?: string | null;
}

export interface CaseDismissRequest {
  reason_code:
    | "NOT_CLINICALLY_INDICATED"
    | "ALREADY_COMPLETED_EXTERNALLY"
    | "DUPLICATE_CASE";
  note: string;
}

export interface CaseAbstainRequest {
  target_role?: string | null;
  note: string;
}

export interface CaseAssignmentRequest {
  assigned_role: string;
}

export type AppointmentStatus =
  | "NOT_SCHEDULED"
  | "ORDER_PLACED"
  | "APPOINTMENT_BOOKED"
  | "REFERRAL_SENT"
  | "COMPLETED"
  | "CANCELLED";

export interface CaseAppointmentRequest {
  appointment_status: AppointmentStatus;
  appointment_date?: string | null;
  referral_reference?: string | null;
  next_required_action?: string | null;
}

export interface CaseOverrideDueDateRequest {
  new_due_date: string;
  reason: string;
}

export interface CaseCompleteRequest {
  completion_reference: string;
  completion_evidence_note?: string | null;
}

export type UnresolvedReasonCode =
  | "PATIENT_DECLINED"
  | "TRANSFERRED_ELSEWHERE"
  | "CLINICIAN_CANCELLED"
  | "UNREACHABLE_AFTER_ATTEMPTS"
  | "APPOINTMENT_RESCHEDULED"
  | "ALREADY_COMPLETED_EXTERNALLY"
  | "DUPLICATE_CASE"
  | "NOT_CLINICALLY_INDICATED";

export interface CaseCloseUnresolvedRequest {
  unresolved_reason_code: UnresolvedReasonCode;
  unresolved_reason_note: string;
}

export interface SlaSweepResponse {
  transitioned_to_overdue_count: number;
  case_ids: string[];
  case_numbers: string[];
}

export interface DuplicateCandidateItem {
  case_id: string;
  case_number: string;
  status: string;
  verified_category: string | null;
  verified_anatomical_site: string | null;
  verified_finding: string | null;
  due_date: string | null;
  created_at: string;
  similarity_score: number;
}

export interface CaseDuplicatesResponse {
  current_case: CaseDetailData;
  candidate_matches: DuplicateCandidateItem[];
}

export interface CaseResolveDuplicateRequest {
  resolution: "LINK_AS_DUPLICATE" | "MARK_DISTINCT";
  target_case_id?: string | null;
  note: string;
}

export interface BatchRowError {
  row_index: number;
  external_report_id: string | null;
  reason: string;
}

export interface ReportBatchImportRequest {
  synthetic_attestation: boolean;
  import_batch_id?: string | null;
  auto_extract?: boolean;
  reports?: ReportImportRequest[] | null;
  csv_text?: string | null;
}

export interface ReportBatchImportResponse {
  import_batch_id: string;
  total_rows: number;
  imported_count: number;
  skipped_duplicates: number;
  failed_rows: BatchRowError[];
  created_case_numbers: string[];
}

export interface ModalityDeptVolumeItem {
  modality: string;
  department_origin: string;
  total_cases: number;
  open_cases: number;
  overdue_cases: number;
  closed_cases: number;
}

export interface RoleWorkloadItem {
  assigned_role: string;
  open_cases: number;
  overdue_cases: number;
  closed_cases: number;
}

export interface AiTelemetrySummary {
  total_extractions: number;
  verified_exact_count: number;
  span_grounding_pass_rate: number;
  abstained_count: number;
  abstention_rate: number;
  human_verified_cases: number;
  human_edited_count: number;
  human_correction_rate: number;
  rejected_false_positives: number;
}

export interface UnresolvedReasonItem {
  reason_code: string;
  count: number;
}

export interface ReportingMetricsResponse {
  window_days: number;
  total_reports: number;
  total_cases: number;
  pending_review: number;
  abstained_review: number;
  active_followup: number;
  overdue: number;
  completed_closed: number;
  unresolved_closed: number;
  dismissed_no_action: number;
  median_days_to_completion: number | null;
  by_modality_dept: ModalityDeptVolumeItem[];
  staff_workload: RoleWorkloadItem[];
  ai_telemetry: AiTelemetrySummary;
  unresolved_breakdown: UnresolvedReasonItem[];
}

export interface ProtocolRuleCreateRequest {
  rule_code: string;
  rule_name: string;
  finding_category: string;
  modality_filter?: ReportModality | null;
  min_interval_days?: number | null;
  max_interval_days?: number | null;
  priority_tier: "URGENT_T1" | "SURVEILLANCE_T2" | "ROUTINE_T3";
  sla_due_days: number;
  anchor_basis?: "report_signed_at" | "case_verified_at";
  default_assigned_role?: string;
  clinical_guideline_ref: string;
}

export interface ProtocolRuleUpdateRequest {
  rule_name?: string;
  priority_tier?: "URGENT_T1" | "SURVEILLANCE_T2" | "ROUTINE_T3";
  sla_due_days?: number;
  is_active?: boolean;
}

async function apiFetch<T>(path: string, init?: RequestInit): Promise<T> {
  const token = getAccessToken();
  const authHeader: Record<string, string> =
    token && !path.startsWith("/auth/login")
      ? { Authorization: `Bearer ${token}` }
      : {};

  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...init,
    cache: "no-store",
    headers: {
      Accept: "application/json",
      ...authHeader,
      ...init?.headers,
    },
  });

  if (response.status === 401 && !path.startsWith("/auth/login") && path !== "/health") {
    clearStoredSession();
    if (typeof window !== "undefined" && window.location.pathname !== "/login") {
      window.location.href = "/login";
    }
  }

  if (!response.ok) {
    let message = `API error (${response.status})`;
    try {
      const errBody = (await response.json()) as {
        error?: { message?: string };
        detail?: string;
      };
      if (errBody?.error?.message) {
        message = errBody.error.message;
      } else if (typeof errBody?.detail === "string") {
        message = errBody.detail;
      }
    } catch {
      // keep default HTTP status message
    }
    throw new Error(message);
  }

  return response.json() as Promise<T>;
}

export async function login(username: string, password: string): Promise<AuthSession> {
  const session = await apiFetch<AuthSession>("/auth/login", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, password }),
  });
  setStoredSession(session);
  return session;
}

export function getMe(): Promise<AuthUserSummary> {
  return apiFetch<AuthUserSummary>("/auth/me");
}

export function listUsers(): Promise<AuthUserSummary[]> {
  return apiFetch<AuthUserSummary[]>("/users");
}

export function getHealth(): Promise<HealthResponse> {
  return apiFetch<HealthResponse>("/health");
}

export function getCaseSummary(): Promise<CaseSummaryCounts> {
  return apiFetch<CaseSummaryCounts>("/cases/summary");
}

export function getCases(status?: DashboardBucket | string): Promise<CaseSummaryItem[]> {
  const query = status ? `?status=${encodeURIComponent(status)}` : "";
  return apiFetch<CaseSummaryItem[]>(`/cases${query}`);
}

export function importSingleReport(
  payload: ReportImportRequest
): Promise<ReportImportResponse> {
  return apiFetch<ReportImportResponse>("/reports/import/single", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export function getCaseDetail(caseId: string): Promise<CaseDetailResponse> {
  return apiFetch<CaseDetailResponse>(`/cases/${encodeURIComponent(caseId)}`);
}

export function previewProtocolRule(
  payload: ProtocolPreviewRequest
): Promise<ProtocolPreviewResponse> {
  return apiFetch<ProtocolPreviewResponse>("/protocol-rules/preview", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export function verifyCase(
  caseId: string,
  payload: CaseVerifyRequest
): Promise<CaseDetailResponse> {
  return apiFetch<CaseDetailResponse>(`/cases/${encodeURIComponent(caseId)}/verify`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export function dismissCase(
  caseId: string,
  payload: CaseDismissRequest
): Promise<CaseDetailResponse> {
  return apiFetch<CaseDetailResponse>(`/cases/${encodeURIComponent(caseId)}/dismiss`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export function abstainCase(
  caseId: string,
  payload: CaseAbstainRequest
): Promise<CaseDetailResponse> {
  return apiFetch<CaseDetailResponse>(`/cases/${encodeURIComponent(caseId)}/abstain`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export function updateCaseAssignment(
  caseId: string,
  payload: CaseAssignmentRequest
): Promise<CaseDetailResponse> {
  return apiFetch<CaseDetailResponse>(`/cases/${encodeURIComponent(caseId)}/assignment`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export function updateCaseAppointment(
  caseId: string,
  payload: CaseAppointmentRequest
): Promise<CaseDetailResponse> {
  return apiFetch<CaseDetailResponse>(`/cases/${encodeURIComponent(caseId)}/appointment`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export function overrideCaseDueDate(
  caseId: string,
  payload: CaseOverrideDueDateRequest
): Promise<CaseDetailResponse> {
  return apiFetch<CaseDetailResponse>(
    `/cases/${encodeURIComponent(caseId)}/override-due-date`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    }
  );
}

export function completeCase(
  caseId: string,
  payload: CaseCompleteRequest
): Promise<CaseDetailResponse> {
  return apiFetch<CaseDetailResponse>(`/cases/${encodeURIComponent(caseId)}/complete`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export function closeCaseUnresolved(
  caseId: string,
  payload: CaseCloseUnresolvedRequest
): Promise<CaseDetailResponse> {
  return apiFetch<CaseDetailResponse>(
    `/cases/${encodeURIComponent(caseId)}/close-unresolved`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    }
  );
}

export function runSlaSweep(referenceDate?: string): Promise<SlaSweepResponse> {
  return apiFetch<SlaSweepResponse>("/admin/sla-sweep", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(referenceDate ? { reference_date: referenceDate } : {}),
  });
}

export function getCaseDuplicates(caseId: string): Promise<CaseDuplicatesResponse> {
  return apiFetch<CaseDuplicatesResponse>(`/cases/${encodeURIComponent(caseId)}/duplicates`);
}

export function resolveCaseDuplicate(
  caseId: string,
  payload: CaseResolveDuplicateRequest
): Promise<CaseDetailResponse> {
  return apiFetch<CaseDetailResponse>(
    `/cases/${encodeURIComponent(caseId)}/resolve-duplicate`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    }
  );
}

export function importBatchReports(
  payload: ReportBatchImportRequest
): Promise<ReportBatchImportResponse> {
  return apiFetch<ReportBatchImportResponse>("/reports/import/batch", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export function getReportingMetrics(days = 90): Promise<ReportingMetricsResponse> {
  return apiFetch<ReportingMetricsResponse>(`/metrics/reporting?days=${days}`);
}

export function listProtocolRules(): Promise<ProtocolRule[]> {
  return apiFetch<ProtocolRule[]>("/protocol-rules");
}

export function createProtocolRule(
  payload: ProtocolRuleCreateRequest
): Promise<ProtocolRule> {
  return apiFetch<ProtocolRule>("/protocol-rules", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export function updateProtocolRule(
  ruleId: string,
  payload: ProtocolRuleUpdateRequest
): Promise<ProtocolRule> {
  return apiFetch<ProtocolRule>(`/protocol-rules/${encodeURIComponent(ruleId)}`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}
