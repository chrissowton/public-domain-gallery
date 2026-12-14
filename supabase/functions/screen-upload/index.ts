// Supabase Edge Function: screens one uploaded image and records a recommendation. Advisory only: a person approves.
// Called by the page right after an upload ({ id }), and by the review page for "Re-screen".
// Secrets (supabase secrets set ...): ANTHROPIC_API_KEY, SITE_URL, ADMIN_EMAIL; optional RESEND_API_KEY, MAIL_FROM, SCREEN_MODEL.
import { createClient } from "npm:@supabase/supabase-js@2";
import jpeg from "npm:jpeg-js@0.4.4";
import { dhash, nearest, parseAi, decide, PROMPT } from "./lib.mjs";

const env = (k: string, d = "") => Deno.env.get(k) || d;
const sb = createClient(env("SUPABASE_URL"), env("SUPABASE_SERVICE_ROLE_KEY"), { auth: { persistSession: false } });
const MODEL = env("SCREEN_MODEL", "claude-sonnet-5-5");
const CORS = { "Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type", "Access-Control-Allow-Methods": "POST, OPTIONS" };
const reply = (o: unknown, status = 200) => new Response(JSON.stringify(o), { status, headers: { ...CORS, "Content-Type": "application/json" } });

let libCache: { id: string; h: string }[] | null = null;
async function libraryHashes() {
  if (libCache) return libCache;
  try {
    const r = await fetch(env("SITE_URL").replace(/\/$/, "") + "/library-hashes.json");
    if (r.ok) { const j = await r.json(); libCache = Object.entries(j).map(([id, h]) => ({ id, h: String(h) })); }
  } catch (_e) { /* no library index yet: skip that check */ }
  return libCache || [];
}

function b64(buf: Uint8Array) { let s = ""; for (let i = 0; i < buf.length; i += 0x8000) s += String.fromCharCode(...buf.subarray(i, i + 0x8000)); return btoa(s); }

async function askClaude(bytes: Uint8Array) {
  const r = await fetch("https://api.anthropic.com/v1/messages", {
    method: "POST",
    headers: { "x-api-key": env("ANTHROPIC_API_KEY"), "anthropic-version": "2023-06-01", "content-type": "application/json" },
    body: JSON.stringify({
      model: MODEL, max_tokens: 1200, output_config: { effort: "low" },
      messages: [{ role: "user", content: [
        { type: "image", source: { type: "base64", media_type: "image/jpeg", data: b64(bytes) } },
        { type: "text", text: PROMPT },
      ] }],
    }),
  });
  if (!r.ok) throw new Error("Anthropic " + r.status + " " + (await r.text()).slice(0, 200));
  const j = await r.json();
  if (j.stop_reason === "refusal") return { text: "", refused: true };
  return { text: (j.content || []).filter((c: { type: string }) => c.type === "text").map((c: { text: string }) => c.text).join("\n"), refused: false };
}

async function email(subject: string, html: string) {
  if (!env("RESEND_API_KEY") || !env("ADMIN_EMAIL")) return;
  await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: "Bearer " + env("RESEND_API_KEY"), "content-type": "application/json" },
    body: JSON.stringify({ from: env("MAIL_FROM", "uploads@makeyourown.gallery"), to: [env("ADMIN_EMAIL")], subject, html }),
  }).catch((e) => console.warn("email failed", e));
}
const esc = (s: string) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c] as string));

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  try {
    const jwt = (req.headers.get("Authorization") || "").replace(/^Bearer /i, "");
    const { data: u } = await sb.auth.getUser(jwt);
    if (!u?.user) return reply({ error: "Not signed in" }, 401);
    const { id } = await req.json();
    if (typeof id !== "string") return reply({ error: "Missing id" }, 400);
    const { data: row } = await sb.from("uploads").select("*").eq("id", id).maybeSingle();
    if (!row) return reply({ error: "Not found" }, 404);
    const { data: adm } = await sb.from("admins").select("user_id").eq("user_id", u.user.id).maybeSingle();
    if (row.user_id !== u.user.id && !adm) return reply({ error: "Not allowed" }, 403);
    if (row.status !== "screening" && !adm) return reply({ ok: true, already: true });

    const file = await sb.storage.from("uploads").download(row.user_id + "/" + row.id + ".jpg");
    if (file.error || !file.data) return reply({ error: "Image not found" }, 404);
    const bytes = new Uint8Array(await file.data.arrayBuffer());

    // fingerprint
    const img = jpeg.decode(bytes, { useTArray: true, maxMemoryUsageInMB: 256 });
    const gray = new Uint8Array(img.width * img.height);
    for (let i = 0, p = 0; i < gray.length; i++, p += 4) gray[i] = (img.data[p] * 299 + img.data[p + 1] * 587 + img.data[p + 2] * 114) / 1000;
    const hash = dhash(gray, img.width, img.height);
    const lib = nearest(hash, await libraryHashes(), 6);
    const { data: others } = await sb.from("uploads").select("id,phash").neq("id", row.id).not("phash", "is", null).limit(5000);
    const dup = nearest(hash, (others || []).map((o) => ({ id: o.id, h: o.phash })), 4);

    // the AI opinion (failure or refusal => "needs a look")
    let ai = parseAi("");
    try {
      const a = await askClaude(bytes);
      ai = a.refused ? { ...parseAi(""), reasons: ["The AI declined to review this image, so please check it yourself."] } : parseAi(a.text);
    } catch (e) {
      console.warn("claude failed", e);
      ai = { ...parseAi(""), reasons: ["The AI check failed, so please check this image yourself."] };
    }
    const d = decide(ai, lib, dup);

    await sb.from("upload_screening").upsert({ upload_id: row.id, label: d.label, reasons: d.reasons, flags: ai.flags, description: ai.description, model: MODEL });
    await sb.from("uploads").update({ phash: hash, status: "pending" }).eq("id", row.id);

    if (d.label !== "approve") {
      const word = d.label === "reject" ? "Reject" : "Needs a look";
      await email(`[Gallery uploads] ${word}: new image to review`,
        `<p><b>${word}</b> (advisory)</p><ul>${d.reasons.map((r) => "<li>" + esc(r) + "</li>").join("")}</ul><p><a href="${esc(env("SITE_URL"))}/review.html">Open the review page</a></p>`);
    }
    return reply({ ok: true });
  } catch (e) {
    console.error(e);
    return reply({ error: "Screening failed" }, 500);
  }
});
