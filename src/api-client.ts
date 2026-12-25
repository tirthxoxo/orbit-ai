// Orbit AI typed API client (TypeScript). Optional backend: every call
// falls back gracefully so the live static site never breaks offline.
export interface KhataEntry { id: number; amount: number; category: string; note: string; created_at: string; }
export interface ScamResult { score: number; risk: "low" | "medium" | "high"; signals: string[]; has_link: boolean; }
export interface RouteResult { tool: string; confidence: number; }
const BASE = (typeof localStorage !== "undefined" && localStorage.getItem("orbit-backend")) || "http://localhost:8000";
async function call<T>(path: string, init?: RequestInit): Promise<T | null> {
  try { const r = await fetch(BASE + path, { ...init, signal: AbortSignal.timeout(2500) }); return r.ok ? await r.json() : null; }
  catch { return null; } // backend offline -> frontend uses on-device logic
}
export const orbitApi = {
  health: () => call<{ status: string }>("/health"),
  route: (text: string) => call<RouteResult>("/api/route", { method: "POST", body: JSON.stringify({ text }) }),
  scamCheck: (text: string) => call<ScamResult>("/api/scam-check", { method: "POST", body: JSON.stringify({ text }) }),
  khata: () => call<{ entries: KhataEntry[]; total: number }>("/api/khata"),
};
