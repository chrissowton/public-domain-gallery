// Supabase Edge Function: writes the text for a room's information board from the facts about its works.
// Member feature: the caller must be signed in. Fair-use limits live in the ai_limits table (supabase/ai_boards.sql).
// Secrets (supabase secrets set ...): ANTHROPIC_API_KEY. Optional: AI_BOARD_MODEL (default claude-haiku-5-5).
import { createClient } from "npm:@supabase/supabase-js@2";
import { SYSTEM, cleanFacts, buildUserMessage, cleanText, MESSAGES } from "./lib.mjs";

const env = (k: string, d = "") => Deno.env.get(k) || d;
const sb = createClient(env("SUPABASE_URL"), env("SUPABASE_SERVICE_ROLE_KEY"), { auth: { persistSession: false } });
const MODEL = env("AI_BOARD_MODEL", "claude-haiku-5-5");
const CORS = { "Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type", "Access-Control-Allow-Methods": "POST, OPTIONS" };
const reply = (o: unknown, status = 200) => new Response(JSON.stringify(o), { status, headers: { ...CORS, "Content-Type": "application/json" } });

async function write(userMessage: string): Promise<string> {
  const r = await fetch("https://api.anthropic.com/v1/messages", {
    method: "POST",
    headers: { "x-api-key": env("ANTHROPIC_API_KEY"), "anthropic-version": "2023-06-01", "content-type": "application/json" },
    body: JSON.stringify({ model: MODEL, max_tokens: 500, system: SYSTEM, messages: [{ role: "user", content: userMessage }] }),
  });
  if (!r.ok) throw new Error("Anthropic " + r.status + " " + (await r.text()).slice(0, 200));
  const j = await r.json();
  if (j.stop_reason === "refusal") throw new Error("refused");
  return (j.content || []).filter((c: { type: string }) => c.type === "text").map((c: { text: string }) => c.text).join("\n");
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  if (req.method !== "POST") return reply({ error: "POST only" }, 405);
  let reservation = 0;
  try {
    const jwt = (req.headers.get("Authorization") || "").replace(/^Bearer /i, "");
    const { data: u } = await sb.auth.getUser(jwt);
    if (!u?.user) return reply({ ok: false, code: "auth", error: "Please sign in to use Write for me." }, 401);

    const raw = await req.json().catch(() => null);
    const facts = cleanFacts(raw);
    const gid = raw && typeof raw.gid === "string" ? raw.gid.slice(0, 40) : "";
    if (!facts) return reply({ ok: false, code: "empty", error: "Add some works to the room first." }, 400);

    let { data: res, error } = await sb.rpc("ai_board_reserve", { p_user: u.user.id });
    if (error || !res) { console.error("reserve", error); return reply({ ok: false, code: "fail", error: MESSAGES.fail }); }
    // Not a member with allowance left: a Share pass on THIS gallery can pay for the write (supabase/sharepass.sql). If that is not installed, nothing changes.
    if (!res.ok && gid && ["month", "nopass"].includes(res.code)) {
      const p = await sb.rpc("ai_board_reserve_pass", { p_user: u.user.id, p_gid: gid });
      if (!p.error && p.data && (p.data.ok || p.data.code !== "nopass")) res = p.data;
    }
    if (!res.ok) return reply({ ok: false, code: res.code, plan: res.plan, limit: res.limit, error: (MESSAGES as Record<string, string>)[res.code] || MESSAGES.fail });
    reservation = res.id;

    let text = "";
    try { text = cleanText(await write(buildUserMessage(facts))); } catch (e) { console.warn("write failed", e); }
    if (!text) {
      await sb.rpc("ai_board_refund", { p_id: reservation });   // a failed write is never charged to the member
      return reply({ ok: false, code: "fail", error: MESSAGES.fail });
    }
    return reply({ ok: true, text, plan: res.plan, used: res.used, limit: res.limit, left: Math.max(0, res.limit - res.used), pass: res.plan === "pass" });
  } catch (e) {
    console.error(e);
    if (reservation) await sb.rpc("ai_board_refund", { p_id: reservation });
    return reply({ ok: false, code: "fail", error: MESSAGES.fail }, 500);
  }
});
