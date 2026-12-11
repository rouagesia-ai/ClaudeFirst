// Fonction Netlify : relais entre le chatbot du site et l'API Claude (Anthropic).
//
// - La clé API reste côté serveur (variable d'environnement Netlify ANTHROPIC_API_KEY).
// - Loi 25 : on ne conserve RIEN. Aucun message n'est écrit dans les journaux,
//   aucune base de données, aucun témoin. La conversation vit seulement dans
//   l'onglet du visiteur et disparaît quand il le ferme.
// - Modèle : CLAUDE_MODEL (variable Netlify, facultative) sinon claude-opus-5-5.

import Anthropic from "@anthropic-ai/sdk";
import { SYSTEM_PROMPT } from "./prompt.mjs";

const MODEL = process.env.CLAUDE_MODEL || "claude-opus-5-5";
// Modèles qui acceptent le repli automatique côté serveur si une réponse est refusée.
const FALLBACK_MODELS = ["claude-opus-5-5", "claude-sonnet-5-5", "claude-fable-5-2", "claude-fable-5-1", "claude-opus-5"];

const MAX_TURNS = 20;          // messages gardés dans l'historique envoyé
const MAX_CHARS = 1000;        // longueur max d'un message
const ALLOWED_ORIGINS = [
  /^https:\/\/(www\.)?rouagesia\.com$/,
  /^https:\/\/[a-z0-9-]+--rouagesia\.netlify\.app$/, // aperçus de PR Netlify
  /^https:\/\/rouagesia\.netlify\.app$/,
  /^http:\/\/localhost(:\d+)?$/,
];

let client; // créé au premier appel (lit ANTHROPIC_API_KEY)

function json(status, body) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" },
  });
}

export default async (req) => {
  if (req.method !== "POST") return json(405, { error: "method" });

  const origin = req.headers.get("origin") || "";
  if (!ALLOWED_ORIGINS.some((re) => re.test(origin))) return json(403, { error: "origin" });

  if (!process.env.ANTHROPIC_API_KEY) {
    console.error("chat: ANTHROPIC_API_KEY manquante dans Netlify");
    return json(503, { error: "not_configured" });
  }

  let payload;
  try {
    payload = await req.json();
  } catch {
    return json(400, { error: "bad_request" });
  }

  const lang = payload?.lang === "en" ? "en" : "fr";
  const incoming = Array.isArray(payload?.messages) ? payload.messages.slice(-MAX_TURNS) : [];
  const messages = incoming
    .map((m) => ({
      role: m?.role === "assistant" ? "assistant" : "user",
      content: String(m?.content ?? "").slice(0, MAX_CHARS).trim(),
    }))
    .filter((m) => m.content);
  // L'API exige que la conversation commence et finisse par le visiteur.
  while (messages.length && messages[0].role !== "user") messages.shift();
  if (!messages.length || messages[messages.length - 1].role !== "user") return json(400, { error: "bad_request" });

  client ??= new Anthropic();
  const params = {
    model: MODEL,
    max_tokens: 1024,
    output_config: { effort: "low" },
    system: [
      { type: "text", text: SYSTEM_PROMPT, cache_control: { type: "ephemeral" } },
      { type: "text", text: `Langue de la page visitée : ${lang === "en" ? "anglais" : "français"}.` },
    ],
    messages,
  };

  try {
    const res = FALLBACK_MODELS.includes(MODEL)
      ? await client.beta.messages.create({ ...params, betas: ["server-side-fallback-2026-07-01"], fallbacks: "default" })
      : await client.messages.create(params);

    if (res.stop_reason === "refusal") return json(200, { reply: null, error: "refusal" });

    const reply = res.content
      .filter((b) => b.type === "text")
      .map((b) => b.text)
      .join("")
      .trim();
    return json(200, { reply: reply || null });
  } catch (err) {
    // On journalise seulement le type d'erreur, jamais le contenu de la conversation.
    console.error("chat: erreur API", err?.status ?? "", err?.name ?? "");
    if (err instanceof Anthropic.RateLimitError) return json(429, { error: "busy" });
    return json(502, { error: "upstream" });
  }
};

export const config = { path: "/api/chat" };
