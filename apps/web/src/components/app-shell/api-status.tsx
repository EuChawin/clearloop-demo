"use client";

import { useEffect, useState } from "react";
import { Badge } from "@/components/ui/badge";
import { getHealth, type HealthResponse } from "@/lib/api";

type PollState =
  | { kind: "loading" }
  | { kind: "connected"; health: HealthResponse }
  | { kind: "unreachable" };

function formatRevisionShort(revision: string | null): string {
  if (!revision) return "none";
  const prefix = revision.split("_")[0];
  return prefix || revision;
}

export function ApiStatus() {
  const [state, setState] = useState<PollState>({ kind: "loading" });

  useEffect(() => {
    let active = true;

    async function check() {
      try {
        const health = await getHealth();
        if (!active) return;
        if (health.status === "ok" && health.database.connected) {
          setState({ kind: "connected", health });
        } else {
          setState({ kind: "unreachable" });
        }
      } catch {
        if (active) {
          setState({ kind: "unreachable" });
        }
      }
    }

    void check();
    const timer = setInterval(() => {
      void check();
    }, 15000);

    return () => {
      active = false;
      clearInterval(timer);
    };
  }, []);

  if (state.kind === "loading") {
    return (
      <Badge
        variant="outline"
        className="border-slate-200 bg-slate-50 text-slate-600 font-normal"
      >
        <span className="mr-1.5 inline-block h-2 w-2 rounded-full bg-slate-400" />
        Checking API...
      </Badge>
    );
  }

  if (state.kind === "unreachable") {
    return (
      <Badge
        variant="outline"
        className="border-rose-200 bg-rose-50 text-rose-800 font-medium"
      >
        <span className="mr-1.5 inline-block h-2 w-2 rounded-full bg-rose-600" />
        API unreachable
      </Badge>
    );
  }

  const { dialect, migration_revision } = state.health.database;
  const shortRev = formatRevisionShort(migration_revision);

  return (
    <Badge
      variant="outline"
      title={`Service: ${state.health.service} v${state.health.version} | Migration: ${migration_revision ?? "none"}`}
      className="border-teal-200 bg-teal-50 text-teal-900 font-medium"
    >
      <span className="mr-1.5 inline-block h-2 w-2 rounded-full bg-teal-600" />
      API connected · {dialect} · rev {shortRev}
    </Badge>
  );
}
