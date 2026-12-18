"use client";

import { useCallback, useEffect, useState } from "react";
import { AlertCircle, Plus, ShieldAlert, SlidersHorizontal } from "lucide-react";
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
import {
  createProtocolRule,
  listProtocolRules,
  updateProtocolRule,
  type ProtocolRule,
} from "@/lib/api";
import { formatRoleLabel, getStoredSession } from "@/lib/auth";

export default function ProtocolRulesAdminPage() {
  const [rules, setRules] = useState<ProtocolRule[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [saving, setSaving] = useState(false);
  const userRole = getStoredSession()?.user.role ?? null;
  const isAdmin = userRole === "admin";

  const [ruleCode, setRuleCode] = useState("");
  const [ruleName, setRuleName] = useState("");
  const [findingCategory, setFindingCategory] = useState("pleural_effusion");
  const [priorityTier, setPriorityTier] = useState<
    "URGENT_T1" | "SURVEILLANCE_T2" | "ROUTINE_T3"
  >("URGENT_T1");
  const [slaDueDays, setSlaDueDays] = useState("14");
  const [minDays, setMinDays] = useState("");
  const [maxDays, setMaxDays] = useState("");
  const [defaultRole, setDefaultRole] = useState("coordinator_nurse");
  const [guidelineRef, setGuidelineRef] = useState(
    "DEV SAMPLE — hospital protocol placeholder"
  );

  const loadRules = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await listProtocolRules();
      setRules(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to load protocol rules.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void loadRules();
  }, [loadRules]);

  async function handleCreate(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setError(null);
    setSaving(true);
    try {
      await createProtocolRule({
        rule_code: ruleCode,
        rule_name: ruleName,
        finding_category: findingCategory,
        priority_tier: priorityTier,
        sla_due_days: Number(slaDueDays),
        min_interval_days: minDays.trim() === "" ? null : Number(minDays),
        max_interval_days: maxDays.trim() === "" ? null : Number(maxDays),
        default_assigned_role: defaultRole,
        clinical_guideline_ref: guidelineRef,
      });
      setRuleCode("");
      setRuleName("");
      await loadRules();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to create rule.");
    } finally {
      setSaving(false);
    }
  }

  async function handleToggleActive(rule: ProtocolRule) {
    setError(null);
    setSaving(true);
    try {
      await updateProtocolRule(rule.id, { is_active: !rule.is_active });
      await loadRules();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to update rule.");
    } finally {
      setSaving(false);
    }
  }

  return (
    <div className="mx-auto max-w-7xl space-y-6">
      <div>
        <h2 className="text-lg font-semibold text-slate-900">
          Deterministic Protocol Rules {isAdmin ? "Admin" : "(Read-Only)"}
        </h2>
        <p className="text-sm text-slate-500">
          Versioned hospital-approved rules controlling priority tier, SLA due dates, and default operational role assignment.
        </p>
      </div>

      {!isAdmin && (
        <Alert className="border-amber-200 bg-amber-50 text-amber-950">
          <ShieldAlert className="h-4 w-4 text-amber-700" />
          <AlertTitle>Read-Only View</AlertTitle>
          <AlertDescription className="text-xs text-amber-900">
            Signed in as <strong>{formatRoleLabel(userRole ?? "staff")}</strong>. You can inspect active protocol rules, while Admin privileges are required to create or toggle rules.
          </AlertDescription>
        </Alert>
      )}

      {error && (
        <Alert variant="destructive">
          <AlertCircle className="h-4 w-4" />
          <AlertTitle>Protocol Rule Error</AlertTitle>
          <AlertDescription>{error}</AlertDescription>
        </Alert>
      )}

      <Card className="border-slate-200 bg-white shadow-none">
        <CardHeader className="border-b border-slate-100 pb-3">
          <CardTitle className="flex items-center gap-2 text-sm font-semibold text-slate-900">
            <Plus className="h-4 w-4 text-teal-700" />
            Add Protocol Rule
          </CardTitle>
        </CardHeader>
        <CardContent className="pt-4">
          <fieldset disabled={!isAdmin || saving} className={!isAdmin ? "opacity-60" : undefined}>
          <form onSubmit={(e) => void handleCreate(e)} className="grid grid-cols-1 gap-3 sm:grid-cols-3">
            <label className="space-y-1 text-xs font-medium text-slate-700">
              <span>Rule Code</span>
              <input
                type="text"
                required
                value={ruleCode}
                onChange={(e) => setRuleCode(e.target.value)}
                placeholder="PLEURAL_EFFUSION_14D"
                className="w-full rounded-md border border-slate-300 px-2.5 py-1.5 font-mono text-xs text-slate-900"
              />
            </label>
            <label className="space-y-1 text-xs font-medium text-slate-700 sm:col-span-2">
              <span>Rule Name</span>
              <input
                type="text"
                required
                value={ruleName}
                onChange={(e) => setRuleName(e.target.value)}
                placeholder="Pleural Effusion Urgent Follow-Up"
                className="w-full rounded-md border border-slate-300 px-2.5 py-1.5 text-xs text-slate-900"
              />
            </label>
            <label className="space-y-1 text-xs font-medium text-slate-700">
              <span>Finding Category</span>
              <select
                value={findingCategory}
                onChange={(e) => setFindingCategory(e.target.value)}
                className="w-full rounded-md border border-slate-300 bg-white px-2.5 py-1.5 text-xs text-slate-900"
              >
                <option value="pulmonary_nodule">pulmonary_nodule</option>
                <option value="lung_mass">lung_mass</option>
                <option value="suspicious_mass">suspicious_mass</option>
                <option value="presumptive_tb">presumptive_tb</option>
                <option value="pleural_effusion">pleural_effusion</option>
                <option value="incidental_abdominal">incidental_abdominal</option>
                <option value="vascular_aneurysm">vascular_aneurysm</option>
                <option value="other_actionable">other_actionable</option>
                <option value="incidental_other">incidental_other</option>
              </select>
            </label>
            <label className="space-y-1 text-xs font-medium text-slate-700">
              <span>Priority Tier</span>
              <select
                value={priorityTier}
                onChange={(e) =>
                  setPriorityTier(
                    e.target.value as "URGENT_T1" | "SURVEILLANCE_T2" | "ROUTINE_T3"
                  )
                }
                className="w-full rounded-md border border-slate-300 bg-white px-2.5 py-1.5 text-xs text-slate-900"
              >
                <option value="URGENT_T1">URGENT_T1</option>
                <option value="SURVEILLANCE_T2">SURVEILLANCE_T2</option>
                <option value="ROUTINE_T3">ROUTINE_T3</option>
              </select>
            </label>
            <div className="grid grid-cols-3 gap-2">
              <label className="space-y-1 text-xs font-medium text-slate-700">
                <span>SLA Days</span>
                <input
                  type="number"
                  min={0}
                  required
                  value={slaDueDays}
                  onChange={(e) => setSlaDueDays(e.target.value)}
                  className="w-full rounded-md border border-slate-300 px-2 py-1.5 text-xs text-slate-900"
                />
              </label>
              <label className="space-y-1 text-xs font-medium text-slate-700">
                <span>Min d</span>
                <input
                  type="number"
                  min={0}
                  value={minDays}
                  onChange={(e) => setMinDays(e.target.value)}
                  placeholder="any"
                  className="w-full rounded-md border border-slate-300 px-2 py-1.5 text-xs text-slate-900"
                />
              </label>
              <label className="space-y-1 text-xs font-medium text-slate-700">
                <span>Max d</span>
                <input
                  type="number"
                  min={0}
                  value={maxDays}
                  onChange={(e) => setMaxDays(e.target.value)}
                  placeholder="any"
                  className="w-full rounded-md border border-slate-300 px-2 py-1.5 text-xs text-slate-900"
                />
              </label>
            </div>
            <label className="space-y-1 text-xs font-medium text-slate-700">
              <span>Default Role</span>
              <select
                value={defaultRole}
                onChange={(e) => setDefaultRole(e.target.value)}
                className="w-full rounded-md border border-slate-300 bg-white px-2.5 py-1.5 text-xs text-slate-900"
              >
                <option value="coordinator_nurse">coordinator_nurse</option>
                <option value="clinic_nurse">clinic_nurse</option>
                <option value="radiology_staff">radiology_staff</option>
                <option value="physician">physician</option>
              </select>
            </label>
            <label className="space-y-1 text-xs font-medium text-slate-700 sm:col-span-2">
              <span>Clinical Guideline Reference</span>
              <div className="flex gap-2">
                <input
                  type="text"
                  required
                  value={guidelineRef}
                  onChange={(e) => setGuidelineRef(e.target.value)}
                  className="flex-1 rounded-md border border-slate-300 px-2.5 py-1.5 text-xs text-slate-900"
                />
                <Button
                  type="submit"
                  size="sm"
                  disabled={!isAdmin || saving}
                  className="bg-teal-700 text-white hover:bg-teal-800"
                >
                  Create Rule
                </Button>
              </div>
            </label>
          </form>
          </fieldset>
        </CardContent>
      </Card>

      <Card className="border-slate-200 bg-white shadow-none">
        <CardHeader className="pb-3">
          <CardTitle className="flex items-center gap-2 text-sm font-semibold text-slate-900">
            <SlidersHorizontal className="h-4 w-4 text-teal-700" />
            Configured Rules ({rules.length})
          </CardTitle>
        </CardHeader>
        <CardContent>
          {loading ? (
            <Skeleton className="h-48 w-full" />
          ) : (
            <div className="overflow-x-auto rounded-md border border-slate-200">
              <Table>
                <TableHeader>
                  <TableRow className="bg-slate-50">
                    <TableHead className="px-2.5">Rule Code</TableHead>
                    <TableHead className="px-2.5">Category</TableHead>
                    <TableHead className="px-2.5">Interval</TableHead>
                    <TableHead className="px-2.5">Priority</TableHead>
                    <TableHead className="px-2.5">SLA</TableHead>
                    <TableHead className="px-2.5">Default Role</TableHead>
                    <TableHead className="px-2.5">Ver</TableHead>
                    <TableHead className="px-2.5">State</TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {rules.map((rule) => (
                    <TableRow key={rule.id}>
                      <TableCell className="px-2.5 font-mono text-xs font-medium text-slate-900">
                        <div>{rule.rule_code}</div>
                        <div className="max-w-[230px] whitespace-normal font-sans text-[11px] font-normal text-slate-500">
                          {rule.rule_name}
                        </div>
                      </TableCell>
                      <TableCell className="whitespace-nowrap px-2.5 font-mono text-xs">
                        {rule.finding_category}
                      </TableCell>
                      <TableCell className="whitespace-nowrap px-2.5 text-xs">
                        {rule.max_interval_days !== null
                          ? `${rule.min_interval_days ?? 0}–${rule.max_interval_days}d`
                          : `${rule.min_interval_days ?? 0}+ days`}
                      </TableCell>
                      <TableCell className="whitespace-nowrap px-2.5">
                        <Badge variant="outline" className="text-[11px]">
                          {rule.priority_tier}
                        </Badge>
                      </TableCell>
                      <TableCell className="whitespace-nowrap px-2.5 text-xs tabular-nums">
                        {rule.sla_due_days}d
                      </TableCell>
                      <TableCell className="whitespace-nowrap px-2.5 text-xs">
                        {formatRoleLabel(rule.default_assigned_role)}
                      </TableCell>
                      <TableCell className="whitespace-nowrap px-2.5 font-mono text-xs">
                        v{rule.version}
                      </TableCell>
                      <TableCell className="whitespace-nowrap px-2.5">
                        <Button
                          type="button"
                          size="xs"
                          variant="outline"
                          disabled={!isAdmin || saving}
                          title={isAdmin ? "Toggle rule active state" : "Admin role required"}
                          onClick={() => void handleToggleActive(rule)}
                        >
                          {rule.is_active ? "Active" : "Inactive"}
                        </Button>
                      </TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
