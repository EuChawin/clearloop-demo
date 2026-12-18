"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { ArrowRight, FileSearch, Inbox } from "lucide-react";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";
import { getCases, type CaseSummaryItem } from "@/lib/api";

export default function CaseReviewQueuePage() {
  const [cases, setCases] = useState<CaseSummaryItem[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let active = true;
    async function load() {
      try {
        const rows = await getCases("pending_review");
        if (active) setCases(rows);
      } catch {
        if (active) setCases([]);
      } finally {
        if (active) setLoading(false);
      }
    }
    void load();
    return () => {
      active = false;
    };
  }, []);

  return (
    <div className="mx-auto max-w-5xl space-y-6">
      <div>
        <h2 className="text-lg font-semibold text-slate-900">
          Case Review Queue (View B)
        </h2>
        <p className="text-sm text-slate-500">
          Select a pending or abstained case to verify extracted findings side-by-side against the signed radiology report.
        </p>
      </div>

      <Card className="border-slate-200 bg-white shadow-none">
        <CardHeader className="pb-3">
          <CardTitle className="flex items-center gap-2 text-sm font-semibold text-slate-900">
            <FileSearch className="h-4 w-4 text-teal-700" />
            Pending Verification &amp; Abstained Cases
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
                No cases awaiting verification.
              </p>
              <Link
                href="/dashboard"
                className="mt-2 text-xs font-medium text-teal-700 hover:underline"
              >
                Go to Dashboard to import a synthetic report
              </Link>
            </div>
          ) : (
            <div className="divide-y divide-slate-200 rounded-md border border-slate-200">
              {cases.map((item) => (
                <Link
                  key={item.id}
                  href={`/cases/${item.id}/review`}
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
                          item.status === "ABSTAINED_MANUAL_REVIEW"
                            ? "border-amber-300 bg-amber-50 text-[11px] text-amber-900"
                            : "border-teal-200 bg-teal-50 text-[11px] text-teal-900"
                        }
                      >
                        {item.status}
                      </Badge>
                    </div>
                    <div className="text-xs text-slate-500">
                      {item.next_required_action ?? "Pending verification"} · Role:{" "}
                      {item.assigned_role}
                    </div>
                  </div>
                  <span className="inline-flex items-center gap-1 text-xs font-medium text-teal-700">
                    Open Split-View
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
