"use client";

import { useEffect, useState } from "react";
import { usePathname, useRouter } from "next/navigation";
import { Sidebar } from "@/components/app-shell/sidebar";
import { Topbar } from "@/components/app-shell/topbar";
import { getStoredSession } from "@/lib/auth";

export function AppShell({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();
  const router = useRouter();
  const isLoginRoute = pathname === "/login";

  const [ready, setReady] = useState(false);
  const [hasSession, setHasSession] = useState(false);

  useEffect(() => {
    const syncAuth = () => {
      const session = getStoredSession();
      const authenticated = Boolean(session?.access_token);
      setHasSession(authenticated);
      setReady(true);
      if (!authenticated && !isLoginRoute) {
        router.replace("/login");
      }
    };

    syncAuth();
    window.addEventListener("clearloop-auth-changed", syncAuth);
    window.addEventListener("storage", syncAuth);
    return () => {
      window.removeEventListener("clearloop-auth-changed", syncAuth);
      window.removeEventListener("storage", syncAuth);
    };
  }, [isLoginRoute, router]);

  if (isLoginRoute) {
    return <main className="min-h-screen bg-slate-50">{children}</main>;
  }

  if (!ready || !hasSession) {
    return (
      <div className="flex min-h-screen items-center justify-center bg-slate-50 text-sm text-slate-500">
        Verifying ClearLoop session...
      </div>
    );
  }

  return (
    <div className="flex min-h-screen">
      <Sidebar />
      <div className="flex min-w-0 flex-1 flex-col">
        <Topbar />
        <main className="flex-1 p-6">{children}</main>
      </div>
    </div>
  );
}
