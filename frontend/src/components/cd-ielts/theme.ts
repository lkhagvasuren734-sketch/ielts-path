import type { CSSProperties } from "react";

export type Theme = "standard" | "inverse" | "yellow";

// Colour schemes offered by the computer test's settings menu.
export const THEMES: Record<Theme, Record<string, string>> = {
  standard: { bg: "#ffffff", fg: "#1d1f21", panel: "#f1f2f4", line: "#d5d9de", "line-strong": "#8d96a0", muted: "#7a838d", accent: "#2f6bb7", "accent-soft": "rgba(47,107,183,.25)", hover: "#f1f5fa", selected: "#e2ecf8", current: "#f3f8fe", bar: "#ffffff", foot: "#eceef1" },
  inverse: { bg: "#000000", fg: "#ffffff", panel: "#161616", line: "#4a4a4a", "line-strong": "#b5b5b5", muted: "#a8a8a8", accent: "#79b0ff", "accent-soft": "rgba(121,176,255,.35)", hover: "#1b1b1b", selected: "#102440", current: "#0c1420", bar: "#0d0d0d", foot: "#141414" },
  yellow: { bg: "#000000", fg: "#ffeb3b", panel: "#161616", line: "#5a5220", "line-strong": "#d9c94a", muted: "#bfb14a", accent: "#ffeb3b", "accent-soft": "rgba(255,235,59,.35)", hover: "#1b1b10", selected: "#2a2700", current: "#14130a", bar: "#0d0d0d", foot: "#141414" },
};

export const cdVars = (t: Theme = "standard") => Object.fromEntries(Object.entries(THEMES[t]).map(([k, v]) => [`--cd-${k}`, v])) as CSSProperties;
