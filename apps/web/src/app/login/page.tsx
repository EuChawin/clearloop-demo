"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { AlertCircle, KeyRound, ShieldCheck } from "lucide-react";
import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { ApiStatus } from "@/components/app-shell/api-status";
import { login } from "@/lib/api";

const DEV_ROLE_SHORTCUTS = [
  {
    username: "admin",
    label: "Admin",
    roleTag: "admin",
    hint: "Full access + Protocol Rules admin CRUD",
  },
  {
    username: "nurse_coord",
    label: "Coordinator Nurse",
    roleTag: "coordinator_nurse",
    hint: "Worklist verification, SLA tracking, audit view",
  },
  {
    username: "clinic_nurse",
    label: "Clinic Nurse",
    roleTag: "clinic_nurse",
    hint: "TB/OPD clinic follow-up tracking & loop closure",
  },
  {
    username: "rad_staff",
    label: "Radiology Staff",
    roleTag: "radiology_staff",
    hint: "Report import & initial review (no closure/rules)",
  },
  {
    username: "physician",
    label: "Physician",
    roleTag: "physician",
    hint: "Verification, clinical overrides, closure",
  },
];

export default function LoginPage() {
  const router = useRouter();
  const [username, setUsername] = useState("admin");
  const [password, setPassword] = useState("clearloop-dev");
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function performLogin(user: string, pass: string) {
    setError(null);
    setSubmitting(true);
    try {
      await login(user, pass);
      router.replace("/dashboard");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Authentication failed.");
    } finally {
      setSubmitting(false);
    }
  }

  async function handleSubmit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    await performLogin(username, password);
  }

  return (
    <div className="mx-auto flex min-h-screen max-w-4xl flex-col justify-center px-6 py-10">
      <div className="mb-6 flex flex-wrap items-center justify-between gap-3">
        <div className="flex items-center gap-2.5">
          <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-teal-700 text-white font-semibold">
            CL
          </div>
          <div>
            <h1 className="text-lg font-semibold text-slate-900">ClearLoop</h1>
            <p className="text-xs text-slate-500">
              Closed-Loop Radiology Follow-Up Coordination · Synthetic Dev Mode
            </p>
          </div>
        </div>
        <ApiStatus />
      </div>

      {error && (
        <Alert variant="destructive" className="mb-5 border-rose-200 bg-rose-50 text-rose-900">
          <AlertCircle className="h-4 w-4 text-rose-700" />
          <AlertTitle>Sign-in failed</AlertTitle>
          <AlertDescription className="text-xs text-rose-800">{error}</AlertDescription>
        </Alert>
      )}

      <div className="grid grid-cols-1 gap-6 md:grid-cols-12">
        <Card className="border-slate-200 bg-white shadow-none md:col-span-6">
          <CardHeader className="border-b border-slate-100 pb-3">
            <CardTitle className="flex items-center gap-2 text-sm font-semibold text-slate-900">
              <KeyRound className="h-4 w-4 text-teal-700" />
              Staff Sign In
            </CardTitle>
          </CardHeader>
          <CardContent className="pt-4">
            <form onSubmit={handleSubmit} className="space-y-4">
              <div>
                <label className="mb-1 block text-xs font-medium text-slate-700">
                  Username
                </label>
                <input
                  type="text"
                  required
                  value={username}
                  onChange={(e) => setUsername(e.target.value)}
                  className="w-full rounded-md border border-slate-300 bg-white px-3 py-2 text-sm text-slate-900 focus:border-teal-600 focus:outline-none"
                />
              </div>
              <div>
                <label className="mb-1 block text-xs font-medium text-slate-700">
                  Password
                </label>
                <input
                  type="password"
                  required
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  className="w-full rounded-md border border-slate-300 bg-white px-3 py-2 text-sm text-slate-900 focus:border-teal-600 focus:outline-none"
                />
              </div>
              <Button
                type="submit"
                disabled={submitting}
                className="w-full bg-teal-700 text-white hover:bg-teal-800"
              >
                {submitting ? "Signing in..." : "Sign In"}
              </Button>
            </form>
          </CardContent>
        </Card>

        <Card className="border-slate-200 bg-white shadow-none md:col-span-6">
          <CardHeader className="border-b border-slate-100 pb-3">
            <CardTitle className="flex items-center gap-2 text-sm font-semibold text-slate-900">
              <ShieldCheck className="h-4 w-4 text-teal-700" />
              Dev Mode Quick Role Switcher
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-2.5 pt-4">
            <p className="text-xs text-slate-500">
              Sign in as any seeded RBAC persona using dev password{" "}
              <code className="rounded bg-slate-100 px-1 py-0.5 font-mono text-slate-800">
                clearloop-dev
              </code>
              .
            </p>
            <div className="space-y-2">
              {DEV_ROLE_SHORTCUTS.map((item) => (
                <button
                  key={item.username}
                  type="button"
                  disabled={submitting}
                  onClick={() => void performLogin(item.username, "clearloop-dev")}
                  className="flex w-full items-center justify-between rounded-md border border-slate-200 bg-slate-50/70 px-3 py-2 text-left transition-colors hover:border-teal-300 hover:bg-teal-50/50 disabled:opacity-50"
                >
                  <div>
                    <div className="text-xs font-semibold text-slate-900">{item.label}</div>
                    <div className="text-[11px] text-slate-500">{item.hint}</div>
                  </div>
                  <Badge variant="outline" className="font-mono text-[10px] text-slate-700">
                    {item.roleTag}
                  </Badge>
                </button>
              ))}
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
