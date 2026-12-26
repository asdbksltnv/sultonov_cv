// Answers "send me only part of this video" requests (HTTP Range).
// Cloudflare's static hosting always sends the whole file, and Safari on iPhone
// refuses to play video that way. Only .mp4 addresses reach this code; every
// other page and file is served directly (see run_worker_first in wrangler.jsonc).
export default {
  async fetch(request, env) {
    const range = request.headers.get("Range");
    if (request.method !== "GET" || !range) return withRanges(await env.ASSETS.fetch(request));

    const headers = new Headers(request.headers);
    for (const h of ["Range", "If-Range", "If-None-Match", "If-Modified-Since"]) headers.delete(h);
    const res = await env.ASSETS.fetch(new Request(request.url, { headers }));
    const m = /^bytes=(\d*)-(\d*)$/.exec(range.trim());
    // Several ranges at once, or anything malformed: sending the whole file is allowed.
    if (res.status !== 200 || !m || (!m[1] && !m[2])) return withRanges(res);

    const file = await res.arrayBuffer();
    const size = file.byteLength;
    const start = m[1] ? Number(m[1]) : Math.max(0, size - Number(m[2]));
    const end = m[1] && m[2] ? Math.min(Number(m[2]), size - 1) : size - 1;
    if (m[1] && m[2] && Number(m[2]) < start) return withRanges(new Response(file, res));

    const out = new Headers(res.headers);
    out.set("Accept-Ranges", "bytes");
    if (start >= size) {
      out.set("Content-Range", `bytes */${size}`);
      out.delete("Content-Length");
      return new Response(null, { status: 416, headers: out });
    }
    out.set("Content-Range", `bytes ${start}-${end}/${size}`);
    out.set("Content-Length", String(end - start + 1));
    return new Response(file.slice(start, end + 1), { status: 206, headers: out });
  },
};

function withRanges(res) {
  const out = new Response(res.body, res);
  if (res.status === 200) out.headers.set("Accept-Ranges", "bytes");
  return out;
}
