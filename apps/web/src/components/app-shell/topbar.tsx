"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { usePathname, useRouter } from "next/navigation";
import { LogOut } from "lucide-react";
import { ApiStatus } from "@/components/app-shell/api-status";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import {
  clearStoredSession,
  formatRoleLabel,
  getStoredSession,
  type AuthUserSummary,
} from "@/lib/auth";

const PAGE_TITLES: Record<string, { title: string; subtitle: string }> = {
  "/dashboard": {
    title: "Follow-Up Dashboard",
    subtitle: "Closed-loop queue for clinician-documented radiology follow-ups",
  },
  "/cases/review": {
    title: "Case Review",
    subtitle: "Side-by-side verbatim quote verification and abstention handling",
  },
  "/cases/tracking": {
    title: "Case Tracking",
    subtitle: "Follow-up status updates, completion verification, and closure reason codes",
  },
  "/reports/reporting": {
    title: "Reporting & Quality Monitoring",
    subtitle: "Operational backlog, turnaround metrics, and AI grounding telemetry",
  },
  "/admin/rules": {
    title: "Protocol Rules Admin",
    subtitle: "Deterministic hospital-configured priority tiers and SLA due-date rules",
  },
};

export function Topbar() {
  const pathname = usePathname();
  const router = useRouter();
  const [user, setUser] = useState<AuthUserSummary | null>(() => getStoredSession()?.user ?? null);

  useEffect(() => {
    const refresh = () => setUser(getStoredSession()?.user ?? null);
    refresh();
    window.addEventListener("clearloop-auth-changed", refresh);
    return () => window.removeEventListener("clearloop-auth-changed", refresh);
  }, []);

  const meta =
    PAGE_TITLES[pathname] ?? {
      title: "ClearLoop Workspace",
      subtitle: "Closed-loop radiology follow-up coordination",
    };

  function handleSignOut() {
    clearStoredSession();
    router.replace("/login");
  }

  return (
    <header className="shrink-0 border-b border-slate-200 bg-white">
      <div className="flex min-h-16 flex-wrap items-center justify-between gap-2 px-4 py-2 sm:px-6">
        <div>
          <h1 className="text-base font-semibold text-slate-900">{meta.title}</h1>
          <p className="text-xs text-slate-500">{meta.subtitle}</p>
        </div>
        <div className="flex flex-wrap items-center gap-3">
          <ApiStatus />
          {user && (
            <div className="flex items-center gap-2 border-l border-slate-200 pl-3">
              <div className="text-right">
                <div className="text-xs font-medium text-slate-900">{user.display_name}</div>
                <Badge variant="outline" className="border-teal-200 bg-teal-50 font-mono text-[10px] text-teal-800">
                  {formatRoleLabel(user.role)}
                </Badge>
              </div>
              <Button
                type="button"
                variant="outline"
                size="sm"
                onClick={handleSignOut}
                className="h-7 gap-1 px-2 text-xs text-slate-700"
                title="Sign out or switch RBAC role"
              >
                <LogOut className="h-3.5 w-3.5" />
                Switch Role
              </Button>
            </div>
          )}
        </div>
      </div>
      <nav className="flex gap-1 overflow-x-auto border-t border-slate-100 px-4 py-1.5 text-xs md:hidden" aria-label="Mobile Navigation">
        {[
          { label: "Dashboard", href: "/dashboard" },
          { label: "Review", href: "/cases/review" },
          { label: "Tracking", href: "/cases/tracking" },
          { label: "Reports", href: "/reports/reporting" },
          { label: "Rules", href: "/admin/rules" },
        ].map((item) => (
          <Link
            key={item.href}
            href={item.href}
            className={`shrink-0 rounded px-2.5 py-1 font-medium ${
              pathname === item.href || pathname.startsWith(`${item.href}/`)
                ? "bg-teal-50 text-teal-900"
                : "text-slate-600 hover:bg-slate-100"
            }`}
          >
            {item.label}
          </Link>
        ))}
      </nav>
    </header>
  );
}
