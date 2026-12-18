"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import {
  Activity,
  BarChart3,
  ClipboardCheck,
  FileSearch,
  LayoutDashboard,
  ShieldAlert,
  SlidersHorizontal,
} from "lucide-react";
import { Badge } from "@/components/ui/badge";
import { Separator } from "@/components/ui/separator";
import { getStoredSession } from "@/lib/auth";

interface NavItem {
  label: string;
  href: string;
  icon: React.ComponentType<{ className?: string }>;
}

const PRIMARY_NAV: NavItem[] = [
  { label: "Dashboard", href: "/dashboard", icon: LayoutDashboard },
  { label: "Case Review", href: "/cases/review", icon: FileSearch },
  { label: "Case Tracking", href: "/cases/tracking", icon: ClipboardCheck },
];

const GOVERNANCE_NAV: NavItem[] = [
  { label: "Reports", href: "/reports/reporting", icon: BarChart3 },
  { label: "Protocol Rules", href: "/admin/rules", icon: SlidersHorizontal },
];

function NavList({
  items,
  pathname,
  role,
}: {
  items: NavItem[];
  pathname: string;
  role: string | null;
}) {
  return (
    <ul className="space-y-1">
      {items.map((item) => {
        const isActive =
          pathname === item.href || pathname.startsWith(`${item.href}/`);
        const Icon = item.icon;
        const isReadOnlyRules = item.href === "/admin/rules" && role !== "admin";
        return (
          <li key={item.href}>
            <Link
              href={item.href}
              className={`flex items-center justify-between gap-2 rounded-md px-2.5 py-2 text-sm font-medium transition-colors ${
                isActive
                  ? "bg-teal-50 text-teal-900 border border-teal-200/80"
                  : "text-slate-700 hover:bg-slate-100 hover:text-slate-900 border border-transparent"
              }`}
            >
              <span className="flex items-center gap-2.5">
                <Icon
                  className={`h-4 w-4 ${isActive ? "text-teal-700" : "text-slate-500"}`}
                />
                <span>{item.label}</span>
              </span>
              {isReadOnlyRules && (
                <span className="rounded bg-slate-200/70 px-1.5 py-0.5 text-[10px] font-normal text-slate-600">
                  Read-only
                </span>
              )}
            </Link>
          </li>
        );
      })}
    </ul>
  );
}

export function Sidebar() {
  const pathname = usePathname();
  const [role, setRole] = useState<string | null>(() => getStoredSession()?.user.role ?? null);

  useEffect(() => {
    const refresh = () => setRole(getStoredSession()?.user.role ?? null);
    refresh();
    window.addEventListener("clearloop-auth-changed", refresh);
    return () => window.removeEventListener("clearloop-auth-changed", refresh);
  }, []);

  return (
    <aside className="hidden w-64 shrink-0 flex-col border-r border-slate-200 bg-slate-50/70 md:flex">
      <div className="flex flex-col gap-3 px-4 py-4">
        <Link href="/dashboard" className="flex items-center gap-2.5">
          <div className="flex h-8 w-8 items-center justify-center rounded-md bg-teal-700 text-white">
            <Activity className="h-4 w-4" />
          </div>
          <div>
            <div className="text-sm font-semibold tracking-tight text-slate-900">
              ClearLoop
            </div>
            <div className="text-[11px] text-slate-500">
              Radiology Follow-Up Ops
            </div>
          </div>
        </Link>

        <Badge
          variant="outline"
          className="w-fit border-amber-200 bg-amber-50 px-2 py-0.5 text-[11px] font-medium text-amber-900"
        >
          <ShieldAlert className="mr-1 h-3 w-3 text-amber-700" />
          Synthetic data only — not for clinical use
        </Badge>
      </div>

      <Separator />

      <nav className="flex-1 space-y-6 px-3 py-4" aria-label="Primary Navigation">
        <div>
          <p className="mb-2 px-2 text-[11px] font-semibold uppercase tracking-wider text-slate-400">
            Operations
          </p>
          <NavList items={PRIMARY_NAV} pathname={pathname} role={role} />
        </div>

        <div>
          <p className="mb-2 px-2 text-[11px] font-semibold uppercase tracking-wider text-slate-400">
            Governance
          </p>
          <NavList items={GOVERNANCE_NAV} pathname={pathname} role={role} />
        </div>
      </nav>

      <div className="border-t border-slate-200 px-4 py-3 text-[11px] text-slate-500">
        <div>Use Case A · Post-Sign-Off</div>
        <div className="text-slate-400">Milestone 2 v0.2.0</div>
      </div>
    </aside>
  );
}
