// REST API for AI agents (rewritten from /api/agent/*, /.well-known/agent-card.json, /.well-known/mcp.json).
const agent = require('../lib/agent');
const log = require('../lib/agent-log');
const { SERVER_INFO, INSTRUCTIONS, RESOURCES, PROMPTS } = require('../lib/mcp-core');

const SITE = 'https://entretienlaval.ca';
const CORS = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'GET, POST, OPTIONS', 'Access-Control-Allow-Headers': 'Content-Type', 'Cache-Control': 'no-store' };
const json = (statusCode, body) => ({ statusCode, headers: { ...CORS, 'Content-Type': 'application/json; charset=utf-8' }, body: JSON.stringify(body) });

function agentCard() {
  const skill = (id, name, description, tags, examples) => ({ id, name, description, tags, examples });
  return {
    name: 'Chiffons ÉCO — Entretien Laval',
    description: 'Recycled cotton wiping rags (shop rags, guenilles, chiffons d’essuyage) in 25 lb bags, from Laval, Québec: $32 coloured / $42 white per bag before tax, delivery in Greater Montréal, Québec-wide from 1,000 lb, distributors across Canada. '
      + `Connect over MCP (streamable HTTP) at ${SITE}/mcp or REST at ${SITE}/api/agent (OpenAPI: ${SITE}/api/agent/openapi.json).`,
    url: `${SITE}/mcp`, version: '1.0.0',
    provider: { organization: 'Entretien Laval', url: SITE + '/' },
    documentationUrl: `${SITE}/llms.txt`,
    capabilities: { streaming: false, pushNotifications: false },
    defaultInputModes: ['application/json', 'text/plain'], defaultOutputModes: ['application/json'],
    interfaces: [{ type: 'mcp', transport: 'streamable-http', url: `${SITE}/mcp` }, { type: 'openapi', url: `${SITE}/api/agent/openapi.json` }],
    skills: [
      skill('recommend_rags', 'Recommend rags', 'White or coloured rags for a trade or use.', ['rags', 'shop rags', 'guenilles', 'wiping cloths', 'chiffons', 'Québec', 'Montréal', 'Laval'], ['Which rags for an auto body shop in Laval?']),
      skill('quote_order', 'Exact order total', 'Bags + delivery + GST/QST, with a pre-filled order link.', ['price', 'order', 'delivery'], ['How much for 4 bags of coloured rags delivered to H2X 1Y4?']),
      skill('request_quote', 'Request a quote', 'Bulk, other regions, distributors.', ['bulk', 'wholesale', 'guenilles en gros', 'distributor'], ['Quote for 60 bags of white rags for a distributor in Ontario']),
      skill('supplier_profile', 'Supplier profile', 'NEQ, GST/QST, payment terms, minimums, catalogue for supplier onboarding.', ['procurement', 'supplier onboarding', 'vendor', 'fournisseur', 'purchasing'], ['Register Entretien Laval as a rag supplier: what are their tax numbers and payment terms?']),
      skill('get_delivery', 'Delivery zones', 'Zones, fees, minimums, pickup.', ['delivery', 'livraison'], ['Do you deliver rags to Longueuil?']),
    ],
  };
}

function openapi() {
  const lang = { name: 'lang', in: 'query', schema: { type: 'string', enum: ['fr', 'en'] } };
  const get = (summary, operationId) => ({ get: { operationId, summary, parameters: [lang], responses: { 200: { description: 'OK' } } } });
  const post = (summary, operationId, schema) => ({ post: { operationId, summary, requestBody: { required: true, content: { 'application/json': { schema } } }, responses: { 200: { description: 'OK' } } } });
  return {
    openapi: '3.1.0',
    info: { title: 'Chiffons ÉCO (Entretien Laval) — API for AI agents', version: '1.0.0', description: INSTRUCTIONS, contact: { email: 'info@entretienlaval.ca', url: SITE + '/' } },
    servers: [{ url: SITE }],
    paths: {
      '/api/agent/about': get('Who we are and how to buy', 'about'),
      '/api/agent/supplier': get('Supplier profile for procurement: NEQ, GST/QST, payment, minimums, catalogue', 'supplierProfile'),
      '/api/agent/products': get('Products, prices per 25 lb bag, availability', 'getProducts'),
      '/api/agent/delivery': get('Delivery zones, fees, minimums, pickup', 'getDelivery'),
      '/api/agent/recommend': post('White or coloured rags for a trade or use', 'recommendRags', agent.RECOMMEND_SCHEMA),
      '/api/agent/order-total': post('Exact total and pre-filled order link', 'quoteOrder', agent.ORDER_SCHEMA),
      '/api/agent/quote': post('Quote request (client consent required)', 'requestQuote', agent.QUOTE_SCHEMA),
    },
  };
}

const GETS = { '': a => ({ ...agent.about(a.lang), mcp: `${SITE}/mcp`, openapi: `${SITE}/api/agent/openapi.json` }), about: a => agent.about(a.lang), supplier: a => agent.supplierProfile(a.lang), products: a => ({ products: agent.products(agent.L(a.lang)) }), delivery: a => agent.delivery(a.lang) };
const POSTS = { recommend: a => agent.recommend(a), 'order-total': a => agent.quoteOrder(a) };

exports.handler = async (event) => {
  if (event.httpMethod === 'OPTIONS') return { statusCode: 204, headers: CORS, body: '' };
  const path = String(event.path || '');
  if (path.endsWith('/agent-card.json') || path.endsWith('/agent.json')) return json(200, agentCard());
  if (path.endsWith('/.well-known/mcp.json')) return json(200, { name: SERVER_INFO.name, title: SERVER_INFO.title, version: SERVER_INFO.version, description: INSTRUCTIONS, endpoint: `${SITE}/mcp`, transport: 'streamable-http', authentication: 'none', tools: agent.TOOLS.map(t => ({ name: t.name, description: t.description })), resources: RESOURCES().map(r => ({ uri: r.uri, description: r.description })), prompts: PROMPTS().map(x => ({ name: x.name, description: x.description })), icon: SERVER_INFO.icons[0].src, contact: 'info@entretienlaval.ca' });
  const route = path.replace(/^.*?\/(api\/agent|\.netlify\/functions\/agent-api)\/?/, '').replace(/\/$/, '');
  if (route === 'openapi.json') return json(200, openapi());
  const h = event.headers || {};
  const who = log.nameFor(h['user-agent'], h['x-agent-name']);
  const q = event.queryStringParameters || {};
  try {
    if (event.httpMethod === 'GET' && GETS[route]) { await log.event(who, 'api', '/api/agent/' + route); return json(200, GETS[route](q)); }
    if (event.httpMethod === 'POST' && (POSTS[route] || route === 'quote')) {
      let b;
      try { b = JSON.parse(event.body || '{}'); } catch { return json(400, { error: 'Invalid JSON' }); }
      if (route === 'quote') {
        const name = log.nameFor(h['user-agent'], b.agent_name || h['x-agent-name']);
        const r = await agent.requestQuote(b, { agent: name });
        await log.event(name, 'quote', '/api/agent/quote');
        return json(200, r);
      }
      await log.event(who, 'api', '/api/agent/' + route);
      return json(200, POSTS[route]({ ...b, lang: b.lang || q.lang }));
    }
    return json(404, { error: 'Not found', see: `${SITE}/api/agent/openapi.json` });
  } catch (e) {
    if (e.status === 400) return json(400, { error: e.message });
    console.error('agent-api', e.message);
    return json(500, { error: 'Internal error. Contact info@entretienlaval.ca.' });
  }
};
