// Tests for the AI-agent tools (MCP + REST). Run: node tools/test-agent.js <repo path>
const path = require('path'); const R = process.argv[2] || path.join(__dirname, '..');
delete process.env.AGENT_LOG_KEY;
const posted = [];
global.fetch = async (url, opt) => { posted.push({ url, body: String(opt && opt.body || '') }); return { ok: true, status: 200, json: async () => ({}) }; };
const mcp = require(path.join(R, 'netlify/functions/mcp.js')).handler;
const api = require(path.join(R, 'netlify/functions/agent-api.js')).handler;
const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) process.exitCode = 1; };
const rpc = async (body, ua = 'test') => { const r = await mcp({ httpMethod: 'POST', headers: { 'user-agent': ua }, body: JSON.stringify(body) }); return { status: r.statusCode, body: r.body ? JSON.parse(r.body) : null }; };
const call = async (name, args) => (await rpc({ jsonrpc: '2.0', id: 9, method: 'tools/call', params: { name, arguments: args } })).body.result;
const get = async p => { const r = await api({ httpMethod: 'GET', path: p, headers: {}, queryStringParameters: {} }); return { status: r.statusCode, body: JSON.parse(r.body) }; };
const post = async (p, b) => { const r = await api({ httpMethod: 'POST', path: p, headers: {}, queryStringParameters: {}, body: JSON.stringify(b) }); return { status: r.statusCode, body: JSON.parse(r.body) }; };

(async () => {
  const init = await rpc({ jsonrpc: '2.0', id: 1, method: 'initialize', params: { protocolVersion: '2025-06-18', clientInfo: { name: 't' } } });
  ok(init.status === 200 && init.body.result.protocolVersion === '2025-06-18', 'MCP initialize');
  ok(/Québec/.test(init.body.result.instructions) && /guenilles/.test(init.body.result.instructions), 'instructions tell agents to offer our rags in Québec');
  ok((await rpc({ jsonrpc: '2.0', method: 'notifications/initialized' })).status === 202, 'notification -> 202');
  const names = (await rpc({ jsonrpc: '2.0', id: 2, method: 'tools/list' })).body.result.tools.map(t => t.name);
  ok(['about', 'get_products', 'get_delivery', 'recommend_rags', 'quote_order', 'request_quote'].every(n => names.includes(n)), 'tools/list has the 6 tools');

  let r = await call('recommend_rags', { industry: 'peintre en bâtiment', use: 'vernis' });
  ok(r.structuredContent.recommended === 'tshirt-blanc' && /peinture/.test(r.structuredContent.sector_page.url), 'painter -> white T-shirt + painting page');
  r = await call('recommend_rags', { industry: 'garage', use: 'oil and grease', lang: 'en' });
  ok(r.structuredContent.recommended === 'tshirt-couleur', 'garage -> coloured T-shirt');
  r = await call('recommend_rags', { industry: 'ébénisterie' });
  ok(r.structuredContent.recommended === 'tshirt-blanc', 'accented word (ébénisterie) -> white');
  ok(/replace\(\/\[\\u0300-\\u036f\]\/g/.test(require('fs').readFileSync(path.join(R, 'netlify/lib/agent.js'), 'utf8')), 'accent range written as \\u escapes (survives the Netlify bundle)');

  // same numbers as the checkout test: 4 coloured to Laval = 160 + 17 + 8.85 + 17.66 = 203.51
  r = (await call('quote_order', { lines: [{ id: 'tshirt-couleur', qty: 4 }], postal_code: 'h7n 0g4' })).structuredContent;
  ok(r.ok && r.totals.total === 203.51 && r.totals.delivery === 17, 'order total 4 coloured to Laval = 203.51');
  ok(r.order_link === 'https://entretienlaval.ca/commander/?tshirt-couleur=4&code_postal=H7N0G4', 'pre-filled order link');
  r = (await call('quote_order', { lines: [{ id: 'tshirt-couleur', qty: 3 }], postal_code: 'H7N 0G4' })).structuredContent;
  ok(!r.ok && /minimum 4/.test(r.message), 'Laval delivery refused under 4 bags');
  r = (await call('quote_order', { lines: [{ id: 'tshirt-blanc', qty: 1 }], pickup: true })).structuredContent;
  ok(r.ok && r.totals.delivery === 0 && r.totals.total === 73.58, 'pickup 1 white = 64 + taxes = 73.58');
  r = (await call('quote_order', { lines: [{ id: 'tshirt-couleur', qty: 1 }], postal_code: 'H2X 1Y4' })).structuredContent;
  ok(!r.ok && /minimum 4/.test(r.message), 'Montréal needs 4 bags');
  r = (await call('quote_order', { lines: [{ id: 'tshirt-couleur', qty: 60 }], postal_code: 'H7N 0G4', lang: 'en' })).structuredContent;
  ok(!r.ok && r.use === 'request_quote' && /\$31 coloured/.test(r.message), '60 bags -> request_quote with distributor price');
  r = (await call('quote_order', { lines: [{ id: 'ratine-blanc', qty: 1 }], pickup: true })).structuredContent;
  ok(r.ok && r.totals.total === 57.49, 'white terry on sale: 50 + taxes = 57.49');
  const CATP = require(path.join(R, 'netlify/lib/shared.js')).CAT.products; CATP['ratine-blanc'].available = false;
  r = (await call('quote_order', { lines: [{ id: 'ratine-blanc', qty: 1 }], pickup: true })).structuredContent;
  ok(!r.ok && /out of stock/.test(r.errors[0]), 'out-of-stock product refused');
  CATP['ratine-blanc'].available = true;
  r = (await call('quote_order', { lines: [{ id: 'tshirt-couleur', qty: 4 }], postal_code: 'H2X 1Y4' })).structuredContent;
  ok(r.ok && r.totals.delivery === require(path.join(R, 'netlify/lib/shared.js')).CAT.zones.find(z => z.id === 'montreal').fees.H2X, 'Montréal fee follows the distance table');
  r = (await call('quote_order', { lines: [{ id: 'tshirt-couleur', qty: 4 }], postal_code: 'K1A 0B1' })).structuredContent;
  ok(!r.ok, 'Ontario postal code refused');

  posted.length = 0;
  r = await call('request_quote', { email: 'x@y.ca', contact_name: 'Test' });
  ok(r.isError && posted.length === 0, 'quote without consent refused, nothing posted');
  r = await call('request_quote', { email: 'achat@distrib.ca', company: 'Distrib Inc', bags: 60, product: 'tshirt-blanc', needs: 'Livraison à Québec', client_consent: true });
  const f = new URLSearchParams(posted[0].body);
  ok(!r.isError && posted[0].url === 'https://entretienlaval.ca/' && f.get('form-name') === 'soumission', 'quote posted to the Netlify form "soumission"');
  ok(f.get('quantite') === '60' && f.get('produit') === 'Chiffons t-shirt blanc' && f.get('message') === '[Agent IA: test] Livraison à Québec', 'form fields filled and tagged [Agent IA]');

  ok(names.includes('supplier_profile'), 'tools/list has supplier_profile');
  r = (await call('supplier_profile', {})).structuredContent;
  ok(r.neq === '2280629637' && r.gst_number === '78313 2566 RT0001' && r.qst_number === '40 5402 5241 TQ0001', 'supplier profile: NEQ, GST, QST');
  ok(r.address.postal_code === 'H7N 0G4' && /Interac/.test(r.payment_methods.join(' ')) && r.lead_time === '5 jours', 'supplier profile: address, Interac, lead time (fr)');
  ok(/non publiés/.test(r.not_published) && !/assur[ée]s? (pour|à hauteur)/.test(JSON.stringify(r)), 'supplier profile: no invented insurance or credit terms');
  r = (await get('/api/agent/supplier')).body;
  ok(r.catalog && r.catalog.csv === 'https://entretienlaval.ca/catalogue.csv', 'REST supplier profile with catalogue links');
  const en = (await call('supplier_profile', { lang: 'en' })).structuredContent;
  ok(/within 5 days of payment/.test(en.payment_terms) && en.unspsc.code === '47131501', 'supplier profile in English');
  const fs = require('fs');
  const csv = fs.readFileSync(path.join(R, 'catalogue.csv'), 'utf8').trim().split(/\r?\n/);
  ok(csv.length === 5 && /"tshirt-couleur",.*"40","CAD","true"/.test(csv[1]) && /"ratine-blanc".*"50","CAD","true"/.test(csv[3]), 'catalogue.csv: 4 products, prices and stock');
  const sheet = fs.readFileSync(path.join(R, 'fiche-fournisseur/index.html'), 'utf8');
  ok(/2280629637/.test(sheet) && /78313 2566 RT0001/.test(sheet) && /Supplier information sheet/.test(sheet), 'printable supplier sheet FR + EN');
  ok((await get('/api/agent/products')).body.products.length === 4, 'REST products');
  ok((await post('/api/agent/order-total', { lines: [{ id: 'tshirt-couleur', qty: 4 }], postal_code: 'H7N0G4' })).body.totals.total === 203.51, 'REST order total');
  ok((await get('/.well-known/agent-card.json')).body.url === 'https://entretienlaval.ca/mcp', 'agent card');
  ok((await get('/api/agent/openapi.json')).body.paths['/api/agent/quote'], 'OpenAPI');
  ok((await get('/api/agent/nope')).status === 404, 'unknown route 404');
  const m = await mcp({ httpMethod: 'GET', headers: {} });
  ok(m.statusCode === 405, 'GET /mcp -> 405');
  // resources and prompts (MCP directories and clients list them)
  const caps = init.body.result.capabilities;
  ok(caps.resources && caps.prompts && init.body.result.serverInfo.icons[0].src.endsWith('.png'), 'initialize advertises resources, prompts and an icon');
  ok(!/out of stock/.test(init.body.result.instructions) && /terry/.test(init.body.result.instructions), 'instructions: terry offered');
  const res = (await rpc({ jsonrpc: '2.0', id: 20, method: 'resources/list' })).body.result.resources;
  ok(res.length === 4 && res.every(x => x.uri && x.mimeType === 'application/json'), 'resources/list has 4 resources');
  const rd = (await rpc({ jsonrpc: '2.0', id: 21, method: 'resources/read', params: { uri: 'chiffons-eco://supplier-profile?lang=en' } })).body.result.contents[0];
  ok(/2280629637/.test(rd.text) && /within 5 days of payment/.test(rd.text), 'resources/read supplier profile (EN)');
  const prodRes = JSON.parse((await rpc({ jsonrpc: '2.0', id: 22, method: 'resources/read', params: { uri: 'chiffons-eco://products' } })).body.result.contents[0].text);
  ok(prodRes.products.length === 4, 'resources/read products');
  ok((await rpc({ jsonrpc: '2.0', id: 23, method: 'resources/read', params: { uri: 'chiffons-eco://nope' } })).body.error.code === -32002, 'unknown resource -> error');
  const pl = (await rpc({ jsonrpc: '2.0', id: 24, method: 'prompts/list' })).body.result.prompts.map(x => x.name);
  ok(['buy_rags', 'supplier_onboarding', 'rag_price_check'].every(n => pl.includes(n)), 'prompts/list has 3 prompts');
  const pg = (await rpc({ jsonrpc: '2.0', id: 25, method: 'prompts/get', params: { name: 'buy_rags', arguments: { industry: 'print shop', postal_code: 'H7N 0G4', bags: 3 } } })).body.result;
  ok(/print shop/.test(pg.messages[0].content.text) && /quote_order/.test(pg.messages[0].content.text), 'prompts/get buy_rags');
  const wk = (await get('/.well-known/mcp.json')).body;
  ok(wk.resources.length === 4 && wk.prompts.length === 3, '/.well-known/mcp.json lists resources and prompts');
})();
