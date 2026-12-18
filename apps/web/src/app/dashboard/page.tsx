"use client";

import Link from "next/link";
import { useCallback, useEffect, useState } from "react";
import {
  AlertCircle,
  CalendarClock,
  CheckCircle2,
  Clock3,
  FilePlus2,
  Inbox,
  RefreshCw,
} from "lucide-react";
import { ImportReportModal } from "@/components/import-report-modal";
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
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import {
  getCases,
  getCaseSummary,
  type CaseSummaryCounts,
  type CaseSummaryItem,
  type DashboardBucket,
} from "@/lib/api";
import { formatRoleLabel, getStoredSession } from "@/lib/auth";

const TAB_DEFINITIONS: Array<{
  id: DashboardBucket;
  label: string;
}> = [
  { id: "pending_review", label: "Pending Review" },
  { id: "active", label: "Active" },
  { id: "overdue", label: "Overdue" },
  { id: "completed", label: "Completed" },
];

function formatPriorityBadge(tier: string | null) {
  if (!tier) {
    return <span className="text-xs text-slate-400">Unassigned</span>;
  }
  const styles: Record<string, string> = {
    URGENT_T1: "border-rose-200 bg-rose-50 text-rose-800",
    SURVEILLANCE_T2: "border-amber-200 bg-amber-50 text-amber-900",
    ROUTINE_T3: "border-sky-200 bg-sky-50 text-sky-900",
  };
  return (
    <Badge variant="outline" className={styles[tier] ?? "border-slate-200 text-slate-700"}>
      {tier}
    </Badge>
  );
}

function formatStatusBadge(status: string) {
  const styles: Record<string, string> = {
    PENDING_VERIFICATION: "border-teal-200 bg-teal-50 text-teal-900",
    ABSTAINED_MANUAL_REVIEW: "border-amber-300 bg-amber-50 text-amber-900",
    VERIFIED_PENDING_ACTION: "border-sky-200 bg-sky-50 text-sky-900",
    SCHEDULED: "border-sky-200 bg-sky-50 text-sky-900",
    OVERDUE: "border-rose-200 bg-rose-50 text-rose-900",
    COMPLETED_CLOSED: "border-emerald-200 bg-emerald-50 text-emerald-900",
  };
  return (
    <Badge variant="outline" className={`text-[11px] ${styles[status] ?? ""}`}>
      {status}
    </Badge>
  );
}

export default function DashboardPage() {
  const [activeTab, setActiveTab] = useState<DashboardBucket>("pending_review");
  const [summary, setSummary] = useState<CaseSummaryCounts | null>(null);
  const [cases, setCases] = useState<CaseSummaryItem[]>([]);
  const [loadingSummary, setLoadingSummary] = useState(true);
  const [loadingCases, setLoadingCases] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [importModalOpen, setImportModalOpen] = useState(false);
  const userRole = getStoredSession()?.user.role ?? null;
  const canImport = userRole !== "reviewer";

  const loadDashboard = useCallback(async (bucket: DashboardBucket) => {
    setError(null);
    setLoadingSummary(true);
    setLoadingCases(true);
    try {
      const [summaryData, casesData] = await Promise.all([
        getCaseSummary(),
        getCases(bucket),
      ]);
      setSummary(summaryData);
      setCases(casesData);
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Unable to communicate with the ClearLoop backend API."
      );
      setSummary(null);
      setCases([]);
    } finally {
      setLoadingSummary(false);
      setLoadingCases(false);
    }
  }, []);

  useEffect(() => {
    void loadDashboard(activeTab);
  }, [activeTab, loadDashboard]);

  const kpiCards: Array<{
    bucket: DashboardBucket;
    title: string;
    value: number;
    hint: string;
    icon: typeof Inbox;
    accent: string;
  }> = [
    {
      bucket: "pending_review",
      title: "Pending Review",
      value: summary?.pending_review ?? 0,
      hint: "AI extracted or abstained awaiting human verification",
      icon: Inbox,
      accent: "text-teal-700",
    },
    {
      bucket: "active",
      title: "Active Follow-up",
      value: summary?.active ?? 0,
      hint: "Verified and scheduled within protocol SLA",
      icon: Clock3,
      accent: "text-sky-700",
    },
    {
      bucket: "overdue",
      title: "Overdue",
      value: summary?.overdue ?? 0,
      hint: "Past deterministic protocol due date",
      icon: CalendarClock,
      accent: "text-rose-700",
    },
    {
      bucket: "completed",
      title: "Completed",
      value: summary?.completed ?? 0,
      hint: "Closed with completion reference or reason code",
      icon: CheckCircle2,
      accent: "text-emerald-700",
    },
  ];

  return (
    <div className="mx-auto max-w-7xl space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 className="text-lg font-semibold text-slate-900">
            Follow-Up Worklist Overview
          </h2>
          <p className="text-sm text-slate-500">
            Live status pulled from the ClearLoop FastAPI database. Zero clinical decisions are generated automatically.
          </p>
        </div>
        <div className="flex items-center gap-2">
          <Button
            variant="outline"
            size="sm"
            onClick={() => void loadDashboard(activeTab)}
            disabled={loadingSummary || loadingCases}
          >
            <RefreshCw className="mr-1.5 h-3.5 w-3.5" />
            Refresh
          </Button>
          <Button
            size="sm"
            onClick={() => setImportModalOpen(true)}
            disabled={!canImport}
            title={
              canImport
                ? "Import synthetic or de-identified signed radiology report"
                : "Read-only Reviewer role cannot import reports"
            }
            className="bg-teal-700 text-white hover:bg-teal-800 disabled:opacity-50"
          >
            <FilePlus2 className="mr-1.5 h-3.5 w-3.5" />
            Import Synthetic Report
          </Button>
        </div>
      </div>

      {error && (
        <Alert variant="destructive" className="border-rose-200 bg-rose-50 text-rose-900">
          <AlertCircle className="h-4 w-4 text-rose-700" />
          <AlertTitle>Backend API Unreachable</AlertTitle>
          <AlertDescription className="text-rose-800">
            Could not load follow-up counts or cases ({error}). Verify the FastAPI server is running on port 8000 and retry.
          </AlertDescription>
        </Alert>
      )}

      <section
        aria-label="Key Follow-Up Metrics"
        className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4"
      >
        {kpiCards.map((card) => {
          const Icon = card.icon;
          const isSelected = activeTab === card.bucket;
          const isOverdueAlert = card.bucket === "overdue" && card.value > 0;
          return (
            <button
              key={card.title}
              type="button"
              onClick={() => setActiveTab(card.bucket)}
              className="text-left focus:outline-none"
            >
              <Card
                className={`h-full shadow-none transition-colors ${
                  isOverdueAlert
                    ? "border-rose-300 bg-rose-50/40 hover:border-rose-400"
                    : isSelected
                    ? "border-teal-400 bg-teal-50/20"
                    : "border-slate-200 bg-white hover:border-slate-300"
                }`}
              >
                <CardHeader className="flex flex-row items-center justify-between pb-2">
                  <CardTitle className="text-xs font-semibold uppercase tracking-wide text-slate-500">
                    {card.title}
                  </CardTitle>
                  <Icon className={`h-4 w-4 ${card.accent}`} />
                </CardHeader>
                <CardContent>
                  {loadingSummary ? (
                    <Skeleton className="h-8 w-14" />
                  ) : (
                    <div
                      className={`text-2xl font-semibold tabular-nums ${
                        isOverdueAlert ? "text-rose-700" : "text-slate-900"
                      }`}
                    >
                      {error ? "--" : card.value}
                    </div>
                  )}
                  <p className="mt-1 text-xs text-slate-500">{card.hint}</p>
                </CardContent>
              </Card>
            </button>
          );
        })}
      </section>

      <Card className="border-slate-200 bg-white shadow-none">
        <CardHeader className="pb-3">
          <CardTitle className="text-sm font-semibold text-slate-900">
            Worklist Queue
          </CardTitle>
        </CardHeader>
        <CardContent>
          <Tabs
            value={activeTab}
            onValueChange={(value) => setActiveTab(value as DashboardBucket)}
          >
            <TabsList className="mb-4">
              {TAB_DEFINITIONS.map((tab) => {
                const count = summary ? summary[tab.id] : null;
                return (
                  <TabsTrigger key={tab.id} value={tab.id}>
                    <span>{tab.label}</span>
                    {count !== null && !error && (
                      <span className="ml-1 rounded bg-slate-200/80 px-1.5 py-0.2 text-[11px] font-medium tabular-nums text-slate-700">
                        {count}
                      </span>
                    )}
                  </TabsTrigger>
                );
              })}
            </TabsList>

            {TAB_DEFINITIONS.map((tab) => (
              <TabsContent key={tab.id} value={tab.id}>
                {loadingCases ? (
                  <div className="space-y-2 py-4">
                    <Skeleton className="h-10 w-full" />
                    <Skeleton className="h-10 w-full" />
                    <Skeleton className="h-10 w-full" />
                  </div>
                ) : cases.length === 0 ? (
                  <div className="flex flex-col items-center justify-center rounded-lg border border-slate-200 bg-slate-50/50 px-6 py-12 text-center">
                    <Inbox className="mb-3 h-8 w-8 text-slate-400" />
                    <p className="max-w-md text-sm font-medium text-slate-800">
                      No follow-up cases yet. Cases will appear here after a signed radiology report is imported and verified.
                    </p>
                    <p className="mt-1 text-xs text-slate-500">
                      Database connection verified; `cases` table currently has 0 records in this bucket.
                    </p>
                    <Button
                      size="sm"
                      variant="outline"
                      onClick={() => setImportModalOpen(true)}
                      className="mt-4"
                    >
                      Import Synthetic Report
                    </Button>
                  </div>
                ) : (
                  <div className="overflow-x-auto rounded-md border border-slate-200">
                    <Table>
                      <TableHeader>
                        <TableRow className="bg-slate-50/80">
                          <TableHead className="px-2.5">Case ID</TableHead>
                          <TableHead className="px-2.5">Patient</TableHead>
                          <TableHead className="px-2.5">Priority</TableHead>
                          <TableHead className="px-2.5">Due Date</TableHead>
                          <TableHead className="px-2.5">Role</TableHead>
                          <TableHead className="px-2.5">Next Action</TableHead>
                          <TableHead className="px-2.5">Status</TableHead>
                        </TableRow>
                      </TableHeader>
                      <TableBody>
                        {cases.map((item) => {
                          const isReviewable =
                            item.status === "PENDING_VERIFICATION" ||
                            item.status === "ABSTAINED_MANUAL_REVIEW";
                          const href = isReviewable
                            ? `/cases/${item.id}/review`
                            : `/cases/${item.id}`;
                          return (
                            <TableRow key={item.id}>
                              <TableCell className="whitespace-nowrap px-2.5 font-mono text-xs font-medium">
                                <div className="flex items-center gap-1.5">
                                  <Link
                                    href={href}
                                    className="text-teal-700 hover:underline"
                                  >
                                    {item.case_number}
                                  </Link>
                                  {item.duplicate_flag && (
                                    <Badge
                                      variant="outline"
                                      className="border-amber-300 bg-amber-50 px-1 py-0 text-[10px] text-amber-900"
                                    >
                                      Dup
                                    </Badge>
                                  )}
                                </div>
                              </TableCell>
                              <TableCell className="whitespace-nowrap px-2.5 font-mono text-xs text-slate-700">
                                {item.patient_pseudonym}
                              </TableCell>
                              <TableCell className="whitespace-nowrap px-2.5">
                                {formatPriorityBadge(item.priority_tier)}
                              </TableCell>
                              <TableCell className="whitespace-nowrap px-2.5 text-xs tabular-nums text-slate-700">
                                {item.due_date ?? "--"}
                              </TableCell>
                              <TableCell className="whitespace-nowrap px-2.5 text-xs text-slate-700">
                                {formatRoleLabel(item.assigned_role)}
                              </TableCell>
                              <TableCell className="max-w-[200px] whitespace-normal px-2.5 text-xs text-slate-600">
                                {item.next_required_action ?? "--"}
                              </TableCell>
                              <TableCell className="whitespace-nowrap px-2.5">
                                {formatStatusBadge(item.status)}
                              </TableCell>
                            </TableRow>
                          );
                        })}
                      </TableBody>
                    </Table>
                  </div>
                )}
              </TabsContent>
            ))}
          </Tabs>
        </CardContent>
      </Card>

      <ImportReportModal
        open={importModalOpen}
        onClose={() => setImportModalOpen(false)}
        onImported={() => {
          setActiveTab("pending_review");
          void loadDashboard("pending_review");
        }}
      />
    </div>
  );
}
