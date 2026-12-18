"use client";

import Link from "next/link";
import { useCallback, useEffect, useState } from "react";
import { ArrowRight, CalendarClock, ClipboardCheck, Inbox, RefreshCw } from "lucide-react";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";
import { getCases, runSlaSweep, type CaseSummaryItem } from "@/lib/api";
import { formatRoleLabel, getStoredSession } from "@/lib/auth";

const SLA_SWEEP_ROLES = new Set(["admin", "coordinator_nurse"]);

export default function CaseTrackingQueuePage() {
  const [cases, setCases] = useState<CaseSummaryItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [sweepMsg, setSweepMsg] = useState<string | null>(null);
  const userRole = getStoredSession()?.user.role ?? null;
  const canRunSlaSweep = userRole !== null && SLA_SWEEP_ROLES.has(userRole);

  const loadTracking = useCallback(async () => {
    setLoading(true);
    try {
      const [overdueRows, activeRows] = await Promise.all([
        getCases("overdue"),
        getCases("active"),
      ]);
      setCases([...overdueRows, ...activeRows]);
    } catch {
      setCases([]);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void loadTracking();
  }, [loadTracking]);

  async function handleSlaSweep() {
    setSweepMsg(null);
    try {
      const res = await runSlaSweep();
      setSweepMsg(
        `SLA sweep complete: ${res.transitioned_to_overdue_count} case(s) transitioned to OVERDUE.`
      );
      await loadTracking();
    } catch (err) {
      setSweepMsg(err instanceof Error ? err.message : "SLA sweep failed.");
    }
  }

  return (
    <div className="mx-auto max-w-5xl space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 className="text-lg font-semibold text-slate-900">
            Case Tracking Queue (View C)
          </h2>
          <p className="text-sm text-slate-500">
            Active and overdue verified follow-up obligations awaiting completion or closure.
          </p>
        </div>
        <div className="flex items-center gap-2">
          <Button variant="outline" size="sm" onClick={() => void loadTracking()}>
            <RefreshCw className="mr-1.5 h-3.5 w-3.5" />
            Refresh
          </Button>
          <Button
            variant="outline"
            size="sm"
            disabled={!canRunSlaSweep}
            title={
              canRunSlaSweep
                ? "Transition past-due active cases to OVERDUE"
                : "Requires Admin or Coordinator Nurse role"
            }
            onClick={() => void handleSlaSweep()}
          >
            <CalendarClock className="mr-1.5 h-3.5 w-3.5" />
            Run SLA Overdue Sweep
          </Button>
        </div>
      </div>

      {sweepMsg && (
        <div className="rounded-md border border-slate-200 bg-white px-3 py-2 text-xs text-slate-700">
          {sweepMsg}
        </div>
      )}

      <Card className="border-slate-200 bg-white shadow-none">
        <CardHeader className="pb-3">
          <CardTitle className="flex items-center gap-2 text-sm font-semibold text-slate-900">
            <ClipboardCheck className="h-4 w-4 text-teal-700" />
            Active &amp; Overdue Cases ({cases.length})
          </CardTitle>
        </CardHeader>
        <CardContent>
          {loading ? (
            <div className="space-y-2">
              <Skeleton className="h-12 w-full" />
              <Skeleton className="h-12 w-full" />
            </div>
          ) : cases.length === 0 ? (
            <div className="flex flex-col items-center justify-center rounded-lg border border-slate-200 bg-slate-50/60 py-10 text-center">
              <Inbox className="mb-2 h-7 w-7 text-slate-400" />
              <p className="text-sm font-medium text-slate-700">
                No active or overdue tracking cases.
              </p>
              <Link
                href="/dashboard"
                className="mt-2 text-xs font-medium text-teal-700 hover:underline"
              >
                Return to Dashboard
              </Link>
            </div>
          ) : (
            <div className="divide-y divide-slate-200 rounded-md border border-slate-200">
              {cases.map((item) => (
                <Link
                  key={item.id}
                  href={`/cases/${item.id}`}
                  className="flex items-center justify-between gap-4 px-4 py-3 transition-colors hover:bg-slate-50"
                >
                  <div className="space-y-0.5">
                    <div className="flex items-center gap-2">
                      <span className="font-mono text-xs font-semibold text-slate-900">
                        {item.case_number}
                      </span>
                      <span className="font-mono text-xs text-slate-500">
                        {item.patient_pseudonym}
                      </span>
                      <Badge
                        variant="outline"
                        className={
                          item.status === "OVERDUE"
                            ? "border-rose-200 bg-rose-50 text-[11px] text-rose-800"
                            : "border-sky-200 bg-sky-50 text-[11px] text-sky-900"
                        }
                      >
                        {item.status}
                      </Badge>
                    </div>
                    <div className="text-xs text-slate-500">
                      Due: {item.due_date ?? "--"} · Role: {formatRoleLabel(item.assigned_role)} ·{" "}
                      {item.next_required_action ?? "Track follow-up"}
                    </div>
                  </div>
                  <span className="inline-flex items-center gap-1 text-xs font-medium text-teal-700">
                    Open Tracking
                    <ArrowRight className="h-3.5 w-3.5" />
                  </span>
                </Link>
              ))}
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
