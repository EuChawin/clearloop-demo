import { Construction } from "lucide-react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";

interface PlaceholderNoticeProps {
  title: string;
  milestoneLabel?: string;
  description: string;
  plannedItems: string[];
}

export function PlaceholderNotice({
  title,
  milestoneLabel = "Placeholder — not yet implemented",
  description,
  plannedItems,
}: PlaceholderNoticeProps) {
  return (
    <Card className="border-2 border-dashed border-slate-300 bg-slate-50/70 shadow-none">
      <CardHeader className="pb-3">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <CardTitle className="flex items-center gap-2 text-base font-semibold text-slate-800">
            <Construction className="h-4 w-4 text-slate-500" />
            <span>{title}</span>
          </CardTitle>
          <span className="rounded-md border border-slate-300 bg-white px-2.5 py-0.5 text-xs font-medium text-slate-600">
            {milestoneLabel}
          </span>
        </div>
      </CardHeader>
      <CardContent className="space-y-3 text-sm text-slate-600">
        <p>{description}</p>
        <ul className="list-disc space-y-1 pl-5 text-xs text-slate-600">
          {plannedItems.map((item) => (
            <li key={item}>{item}</li>
          ))}
        </ul>
      </CardContent>
    </Card>
  );
}
