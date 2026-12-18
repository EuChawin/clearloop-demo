"use client";

import { useCallback, useEffect, useState } from "react";
import { AlertCircle, BarChart3, RefreshCw, ShieldCheck } from "lucide-react";
import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from "@/components/ui/table";
import { getReportingMetrics, type ReportingMetricsResponse } from "@/lib/api";
import { formatRoleLabel } from "@/lib/auth";

function formatPct(rate: number): string {
  return `${(rate * 100).toFixed(1)}%`;
}

export default function ReportingPage() {
  const [metrics, setMetrics] = useState<ReportingMetricsResponse | null>(null);
  const [days, setDays] = useState(90);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const loadMetrics = useCallback(async (windowDays: number) => {
    setLoading(true);
    setError(null);
    try {
      const data = await getReportingMetrics(windowDays);
      setMetrics(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to load reporting metrics.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void loadMetrics(days);
  }, [days, loadMetrics]);

  return (
    <div className="mx-auto max-w-7xl space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 className="text-lg font-semibold text-slate-900">
            Operational Reporting &amp; AI Quality Telemetry (View D)
          </h2>
          <p className="text-sm text-slate-500">
            Live synthetic-mode operational volume, turnaround time, role workload, and verbatim grounding accuracy metrics.
          </p>
        </div>
        <div className="flex items-center gap-2">
          <select
            value={days}
            onChange={(e) => setDays(Number(e.target.value))}
            className="rounded-md border border-slate-300 bg-white px-2.5 py-1.5 text-xs text-slate-800"
          >
            <option value={30}>Last 30 days</option>
            <option value={90}>Last 90 days</option>
            <option value={365}>Last 365 days</option>
          </select>
          <Button
            variant="outline"
            size="sm"
            onClick={() => void loadMetrics(days)}
            disabled={loading}
          >
            <RefreshCw className="mr-1.5 h-3.5 w-3.5" />
            Refresh
          </Button>
        </div>
      </div>

      {error && (
        <Alert variant="destructive">
          <AlertCircle className="h-4 w-4" />
          <AlertTitle>Unable to load metrics</AlertTitle>
          <AlertDescription>{error}</AlertDescription>
        </Alert>
      )}

      {loading || !metrics ? (
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
          <Skeleton className="h-28" />
          <Skeleton className="h-28" />
          <Skeleton className="h-28" />
          <Skeleton className="h-28" />
        </div>
      ) : (
        <>
          {/* EXECUTIVE VOLUME KPIs */}
          <section className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
            <Card className="border-slate-200 bg-white shadow-none">
              <CardHeader className="pb-2">
                <CardTitle className="text-xs font-semibold uppercase text-slate-500">
                  Total Reports / Cases
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="text-2xl font-semibold tabular-nums text-slate-900">
                  {metrics.total_reports} / {metrics.total_cases}
                </div>
                <p className="mt-1 text-xs text-slate-500">
                  Pending: {metrics.pending_review + metrics.abstained_review} · Active:{" "}
                  {metrics.active_followup}
                </p>
              </CardContent>
            </Card>

            <Card className="border-slate-200 bg-white shadow-none">
              <CardHeader className="pb-2">
                <CardTitle className="text-xs font-semibold uppercase text-slate-500">
                  Closed Loop / Overdue
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="text-2xl font-semibold tabular-nums text-slate-900">
                  <span className="text-emerald-700">{metrics.completed_closed}</span> /{" "}
                  <span className="text-rose-700">{metrics.overdue}</span>
                </div>
                <p className="mt-1 text-xs text-slate-500">
                  Unresolved: {metrics.unresolved_closed} · Dismissed:{" "}
                  {metrics.dismissed_no_action}
                </p>
              </CardContent>
            </Card>

            <Card className="border-slate-200 bg-white shadow-none">
              <CardHeader className="pb-2">
                <CardTitle className="text-xs font-semibold uppercase text-slate-500">
                  Median Days to Completion
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="text-2xl font-semibold tabular-nums text-slate-900">
                  {metrics.median_days_to_completion !== null
                    ? `${metrics.median_days_to_completion}d`
                    : "--"}
                </div>
                <p className="mt-1 text-xs text-slate-500">
                  Signed report to completion (n={metrics.completed_closed})
                </p>
              </CardContent>
            </Card>

            <Card className="border-slate-200 bg-white shadow-none">
              <CardHeader className="pb-2">
                <CardTitle className="text-xs font-semibold uppercase text-slate-500">
                  Span Grounding Pass Rate
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="text-2xl font-semibold tabular-nums text-teal-700">
                  {formatPct(metrics.ai_telemetry.span_grounding_pass_rate)}
                </div>
                <p className="mt-1 text-xs text-slate-500">
                  {metrics.ai_telemetry.verified_exact_count}/
                  {metrics.ai_telemetry.total_extractions} exact verified spans
                </p>
              </CardContent>
            </Card>
          </section>

          {/* AI TELEMETRY STRIP */}
          <Card className="border-slate-200 bg-white shadow-none">
            <CardHeader className="border-b border-slate-100 pb-3">
              <CardTitle className="flex items-center gap-2 text-sm font-semibold text-slate-900">
                <ShieldCheck className="h-4 w-4 text-teal-700" />
                AI Safety &amp; Extraction Quality Telemetry
              </CardTitle>
            </CardHeader>
            <CardContent className="grid grid-cols-2 gap-4 pt-4 sm:grid-cols-4">
              <div>
                <div className="text-xs text-slate-500">Total Extractions</div>
                <div className="mt-1 text-lg font-semibold tabular-nums text-slate-900">
                  {metrics.ai_telemetry.total_extractions}
                </div>
              </div>
              <div>
                <div className="text-xs text-slate-500">Abstention Rate</div>
                <div className="mt-1 text-lg font-semibold tabular-nums text-amber-800">
                  {formatPct(metrics.ai_telemetry.abstention_rate)} (
                  {metrics.ai_telemetry.abstained_count})
                </div>
              </div>
              <div>
                <div className="text-xs text-slate-500">Human Correction Rate</div>
                <div className="mt-1 text-lg font-semibold tabular-nums text-slate-900">
                  {formatPct(metrics.ai_telemetry.human_correction_rate)} (
                  {metrics.ai_telemetry.human_edited_count}/
                  {metrics.ai_telemetry.human_verified_cases})
                </div>
              </div>
              <div>
                <div className="text-xs text-slate-500">Rejected False Positives</div>
                <div className="mt-1 text-lg font-semibold tabular-nums text-slate-900">
                  {metrics.ai_telemetry.rejected_false_positives}
                </div>
              </div>
            </CardContent>
          </Card>

          <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
            {/* MODALITY & DEPARTMENT VOLUME */}
            <Card className="border-slate-200 bg-white shadow-none">
              <CardHeader className="pb-3">
                <CardTitle className="flex items-center gap-2 text-sm font-semibold text-slate-900">
                  <BarChart3 className="h-4 w-4 text-teal-700" />
                  Volume by Modality &amp; Department
                </CardTitle>
              </CardHeader>
              <CardContent>
                {metrics.by_modality_dept.length === 0 ? (
                  <p className="text-xs text-slate-500">No case volume recorded yet.</p>
                ) : (
                  <>
                  <div className="overflow-x-auto rounded-md border border-slate-200">
                    <Table>
                      <TableHeader>
                        <TableRow className="bg-slate-50">
                          <TableHead className="px-2">Modality</TableHead>
                          <TableHead className="px-2">Dept</TableHead>
                          <TableHead className="px-2 text-right">Total</TableHead>
                          <TableHead className="px-2 text-right" title="Includes Overdue cases">
                            Open*
                          </TableHead>
                          <TableHead className="px-2 text-right">Overdue</TableHead>
                          <TableHead className="px-2 text-right">Closed</TableHead>
                        </TableRow>
                      </TableHeader>
                      <TableBody>
                        {metrics.by_modality_dept.map((row) => (
                          <TableRow key={`${row.modality}-${row.department_origin}`}>
                            <TableCell className="whitespace-nowrap px-2 font-mono text-xs">
                              {row.modality}
                            </TableCell>
                            <TableCell className="max-w-[140px] whitespace-normal px-2 text-xs">
                              {row.department_origin}
                            </TableCell>
                            <TableCell className="px-2 text-right text-xs tabular-nums">
                              {row.total_cases}
                            </TableCell>
                            <TableCell className="px-2 text-right text-xs tabular-nums">
                              {row.open_cases}
                            </TableCell>
                            <TableCell className="px-2 text-right text-xs tabular-nums text-rose-700">
                              {row.overdue_cases}
                            </TableCell>
                            <TableCell className="px-2 text-right text-xs tabular-nums text-emerald-700">
                              {row.closed_cases}
                            </TableCell>
                          </TableRow>
                        ))}
                      </TableBody>
                    </Table>
                  </div>
                  <p className="mt-2 text-[11px] text-slate-400">
                    * Open count includes active and overdue follow-up cases.
                  </p>
                  </>
                )}
              </CardContent>
            </Card>

            {/* ROLE WORKLOAD & UNRESOLVED REASONS */}
            <div className="space-y-6">
              <Card className="border-slate-200 bg-white shadow-none">
                <CardHeader className="pb-3">
                  <CardTitle className="text-sm font-semibold text-slate-900">
                    Workload by Assigned Role
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  {metrics.staff_workload.length === 0 ? (
                    <p className="text-xs text-slate-500">No assigned workload yet.</p>
                  ) : (
                    <div className="overflow-x-auto rounded-md border border-slate-200">
                      <Table>
                        <TableHeader>
                          <TableRow className="bg-slate-50">
                            <TableHead className="px-2.5">Role</TableHead>
                            <TableHead className="px-2.5 text-right">Open*</TableHead>
                            <TableHead className="px-2.5 text-right">Overdue</TableHead>
                            <TableHead className="px-2.5 text-right">Closed</TableHead>
                          </TableRow>
                        </TableHeader>
                        <TableBody>
                          {metrics.staff_workload.map((row) => (
                            <TableRow key={row.assigned_role}>
                              <TableCell className="px-2.5 text-xs font-medium text-slate-800">
                                {formatRoleLabel(row.assigned_role)}
                              </TableCell>
                              <TableCell className="text-right text-xs tabular-nums">
                                {row.open_cases}
                              </TableCell>
                              <TableCell className="text-right text-xs tabular-nums text-rose-700">
                                {row.overdue_cases}
                              </TableCell>
                              <TableCell className="text-right text-xs tabular-nums text-emerald-700">
                                {row.closed_cases}
                              </TableCell>
                            </TableRow>
                          ))}
                        </TableBody>
                      </Table>
                    </div>
                  )}
                </CardContent>
              </Card>

              <Card className="border-slate-200 bg-white shadow-none">
                <CardHeader className="pb-3">
                  <CardTitle className="text-sm font-semibold text-slate-900">
                    Unresolved &amp; Dismissed Reason Breakdown
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  {metrics.unresolved_breakdown.length === 0 ? (
                    <p className="text-xs text-slate-500">
                      No unresolved or dismissed closures in this window.
                    </p>
                  ) : (
                    <div className="flex flex-wrap gap-2">
                      {metrics.unresolved_breakdown.map((item) => (
                        <Badge key={item.reason_code} variant="outline" className="text-xs">
                          <span className="font-mono">{item.reason_code}</span>:{" "}
                          <strong className="ml-1">{item.count}</strong>
                        </Badge>
                      ))}
                    </div>
                  )}
                </CardContent>
              </Card>
            </div>
          </div>
        </>
      )}
    </div>
  );
}
