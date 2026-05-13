import { TextareaHTMLAttributes } from "react";
import { cn } from "@/lib/utils";

export function Textarea({ className, ...props }: TextareaHTMLAttributes<HTMLTextAreaElement>) {
  return (
    <textarea
      className={cn(
        "min-h-28 w-full resize-none rounded-md border border-border bg-white/5 px-3 py-3 text-sm text-foreground placeholder:text-muted transition focus:focus-ring",
        className
      )}
      {...props}
    />
  );
}

