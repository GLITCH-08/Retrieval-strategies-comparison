import { InputHTMLAttributes } from "react";
import { cn } from "@/lib/utils";

export function Input({ className, ...props }: InputHTMLAttributes<HTMLInputElement>) {
  return (
    <input
      className={cn(
        "h-11 w-full rounded-md border border-border bg-white/5 px-3 text-sm text-foreground placeholder:text-muted transition focus:focus-ring",
        className
      )}
      {...props}
    />
  );
}

