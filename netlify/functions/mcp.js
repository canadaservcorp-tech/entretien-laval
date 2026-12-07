// POST /mcp (rewritten to /.netlify/functions/mcp): MCP server for AI agents. See netlify/lib/mcp-core.js.
const { respond } = require('../lib/mcp-core');

const CORS = {
  'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'GET, POST, DELETE, OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type, Accept, Mcp-Session-Id, Mcp-Protocol-Version, Authorization',
  'Cache-Control': 'no-store',
};
const out = (statusCode, body, extra = {}) => ({ statusCode, headers: { ...CORS, ...(body ? { 'Content-Type': 'application/json' } : {}), ...extra }, body: body ? JSON.stringify(body) : '' });

exports.handler = async (event) => {
  if (event.httpMethod === 'OPTIONS') return out(204, null);
  if (event.httpMethod !== 'POST') return out(405, { jsonrpc: '2.0', id: null, error: { code: -32000, message: 'Use POST' } }, { Allow: 'POST' });
  if ((event.body || '').length > 64 * 1024) return out(413, { jsonrpc: '2.0', id: null, error: { code: -32600, message: 'Request too large' } });
  let body;
  try { body = JSON.parse(event.isBase64Encoded ? Buffer.from(event.body, 'base64').toString() : event.body || ''); }
  catch { return out(400, { jsonrpc: '2.0', id: null, error: { code: -32700, message: 'Parse error' } }); }
  const h = event.headers || {};
  const r = await respond(body, { ua: h['user-agent'], ip: h['x-nf-client-connection-ip'] || h['x-forwarded-for'] || '' });
  return out(r.status, r.body);
};
