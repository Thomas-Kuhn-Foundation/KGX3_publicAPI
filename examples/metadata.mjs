// Node.js 18+; use a META0 key in KGX3_API_KEY. Never put keys in browser JS.
const [title, abstract] = process.argv.slice(2);
const key = process.env.KGX3_API_KEY;
if (!key || !title?.trim() || !abstract?.trim()) {
  console.error("Usage: node examples/metadata.mjs TITLE ABSTRACT (set KGX3_API_KEY)");
  process.exit(2);
}
try {
  const response = await fetch("https://preprintwatch.com/wp-json/pw-kgx3/v1/submit", {
    method: "POST", redirect: "error", signal: AbortSignal.timeout(180000),
    headers: {"X-API-Key": key, "Content-Type": "application/json"},
    body: JSON.stringify({title, abstract, pdf_url: "https://doi.org/no-doi.pdf"})
  });
  if (!response.ok) throw new Error("HTTP " + response.status);
  const data = await response.json();
  if (data.success !== true || !data.kgx3_analysis?.stage_display)
    throw new Error("Unexpected response");
  console.log(JSON.stringify(data, null, 2));
} catch {
  console.error("Submission failed; outcome may be unknown. No automatic retry.");
  process.exitCode = 1;
}
