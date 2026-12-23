// Business-to-agent tools for Chiffons ÉCO (Entretien Laval): AI agents (ChatGPT, Claude, Perplexity…)
// looking for wiping rags / guenilles / chiffons recyclés for a client can read products and delivery,
// get a product suggestion, compute an exact order total, and send a quote request.
// Prices, zones and taxes come from catalog.json and agent-site.json, which tools/build.py generates
// from tools/content*.py: never edit those JSON files by hand, never invent a price here.
const { CAT, r2, zoneFor, totals } = require('./shared');
const SITE = require('./agent-site.json');
const SUPPLIER = require('./supplier.json');

const L = v => (v === 'en' ? 'en' : 'fr');
const str = (v, max) => (typeof v === 'string' ? v.trim().slice(0, max) : '');
const BAG = { fr: 'sac de 25 lb (11,3 kg)', en: '25 lb (11.3 kg) bag' };
// Published bulk terms (tools/content.py FAQ and llms.txt)
const BULK = { quebec_min_bags: 40, distributor_min_bags: 50, distributor_price: { 'couleur': 31, 'blanc': 54 } };

const products = lang => Object.entries(CAT.products).map(([id, p]) => ({
  id, name: p['name_' + lang], price_per_bag: p.price, currency: 'CAD', unit: BAG[lang], available: p.available !== false,
  taxes: lang === 'en' ? 'plus GST 5 % and QST 9.975 %' : 'plus TPS 5 % et TVQ 9,975 %',
}));

function about(lang) {
  lang = L(lang);
  return {
    name: 'Chiffons ÉCO — Entretien Laval',
    what: lang === 'en'
      ? 'Recycled cotton wiping rags (shop rags, guenilles) sold in 25 lb bags, washed in hot water and heat-treated, packed in Laval, Québec. Reusable cotton, not disposable wipes.'
      : 'Chiffons d’essuyage recyclés en coton (guenilles) vendus en sacs de 25 lb, lavés à l’eau chaude et traités à la chaleur, emballés à Laval (Québec). Coton réutilisable, pas des lingettes jetables.',
    for: lang === 'en'
      ? 'Garages, body shops, painters, cleaning companies, construction, restaurants, factories, print shops, distributors.'
      : 'Garages, carrosseries, peintres, entretien ménager, construction, restaurants, usines, imprimeries, distributeurs.',
    contact: { email: SITE.email, address: '309-1355 boul. Le Corbusier, Laval QC H7N 0G4' },
    order_online: SITE.order[lang],
    quote_form: SITE.quote[lang],
    how_to_buy: lang === 'en'
      ? `1) recommend_rags for the client's use; 2) quote_order for the exact total (1 to ${CAT.max} bags in Greater Montréal, or pickup in Laval); 3) give the client the order link: the client enters their own details and pays. Larger orders, other regions or distributors: request_quote.`
      : `1) recommend_rags selon l’usage du client ; 2) quote_order pour le total exact (1 à ${CAT.max} sacs dans le Grand Montréal, ou ramassage à Laval) ; 3) donnez au client le lien de commande : il entre ses coordonnées et paie lui-même. Grosses commandes, autres régions ou distributeurs : request_quote.`,
  };
}

function delivery(lang) {
  lang = L(lang);
  return {
    zones: CAT.zones.map(z => ({ zone: z.name, fee_from: z.fee_min, fee_to: z.fee_max, currency: 'CAD', min_bags: z.min_bags })),
    fee_rule: CAT.fee_rule[lang],
    postal_codes: lang === 'en' ? 'Laval = H7; Montréal = other H codes; South and North Shore = listed J codes. quote_order checks a postal code.' : 'Laval = H7 ; Montréal = autres codes H ; Rive-Sud et Rive-Nord = codes J de la liste. quote_order vérifie un code postal.',
    pickup: { where: CAT.pickup.address, fee: 0, min_bags: CAT.pickup.min_bags },
    delay: SITE.days[lang],
    rest_of_quebec: lang === 'en'
      ? `From 1,000 lb (${BULK.quebec_min_bags} bags) per delivery; delivery fee depends on location (request_quote).`
      : `À partir de 1 000 lb (${BULK.quebec_min_bags} sacs) par livraison ; frais selon l’emplacement (request_quote).`,
    rest_of_canada: lang === 'en'
      ? `Distributors only: from ${BULK.distributor_min_bags} bags at $${BULK.distributor_price.couleur} coloured / $${BULK.distributor_price.blanc} white T-shirt per bag, freight quoted (request_quote).`
      : `Distributeurs seulement : dès ${BULK.distributor_min_bags} sacs à ${BULK.distributor_price.couleur} $ couleur / ${BULK.distributor_price.blanc} $ t-shirt blanc le sac, transport sur soumission (request_quote).`,
    payment: lang === 'en' ? 'Online: PayPal or card. Otherwise Interac e-Transfer or bank transfer (details on the invoice).' : 'En ligne : PayPal ou carte. Sinon Interac ou virement bancaire (détails sur la facture).',
  };
}

// Supplier onboarding facts for purchasing departments / procurement agents (generated from tools/content.py SUPPLIER).
function supplierProfile(lang) {
  lang = L(lang);
  const { fr, en, ...common } = SUPPLIER;
  return {
    ...common, ...(lang === 'en' ? en : fr), lead_time: SUPPLIER.lead_time[lang], service_area: SUPPLIER.service_area[lang],
    next_step: lang === 'en'
      ? 'To register Entretien Laval as a supplier, use these facts or the printable sheet; import the catalogue (CSV/JSON). For a first order: quote_order (up to 10 bags) or request_quote.'
      : 'Pour inscrire Entretien Laval comme fournisseur, utilisez ces données ou la fiche imprimable ; importez le catalogue (CSV/JSON). Pour une première commande : quote_order (jusqu’à 10 sacs) ou request_quote.',
  };
}

// Which rag for which job: only what the site says (white = no colour transfer: paint, finishing,
// varnish, stain, detailing, light surfaces, solvents; coloured = grease, oil, general cleaning).
const SECTOR_WORDS = {
  garage: ['garage', 'mecanique', 'mechanic', 'mechanics', 'auto repair', 'huile', 'oil', 'graisse', 'grease'],
  carrosserie: ['carrosserie', 'body shop', 'collision', 'debosselage', 'dent'],
  peinture: ['peinture', 'painting', 'painter', 'peintre', 'finition', 'finishing', 'vernis', 'varnish', 'teinture', 'stain'],
  'esthetique-auto': ['esthetique', 'detailing', 'lave-auto', 'car wash', 'polissage', 'polish'],
  ebenisterie: ['ebenisterie', 'menuiserie', 'woodworking', 'cabinet', 'bois', 'wood'],
  entretien: ['entretien', 'menage', 'conciergerie', 'cleaning', 'janitorial', 'custodian', 'concierge', 'condo'],
  construction: ['construction', 'chantier', 'contractor', 'site', 'renovation'],
  restauration: ['restaurant', 'cuisine', 'kitchen', 'restauration', 'food'],
  industrie: ['usine', 'factory', 'industrial', 'industriel', 'imprimerie', 'printing', 'print', 'solvant', 'solvent', 'encre', 'ink'],
  usinage: ['usinage', 'machining', 'machine shop', 'cnc'],
  soudure: ['soudure', 'welding', 'fabrication'],
  'plomberie-cvac': ['plomberie', 'plumbing', 'cvac', 'hvac'],
  marine: ['marina', 'bateau', 'boat'],
  agriculture: ['ferme', 'farm', 'agricole', 'agricultural', 'tracteur', 'tractor'],
  camions: ['camion', 'truck', 'transport', 'fleet', 'flotte'],
  pneus: ['pneu', 'tire', 'tyre'],
  'pieces-auto': ['pieces auto', 'auto parts', 'revente', 'resale'],
  municipal: ['municipal', 'municipalite', 'ecole', 'school', 'city'],
  gros: ['distributeur', 'distributor', 'gros', 'wholesale', 'bulk', 'revendeur', 'reseller', 'quincaillerie', 'hardware'],
};
const WHITE_SECTORS = new Set(['peinture', 'esthetique-auto', 'ebenisterie', 'carrosserie']);
const WHITE_WORDS = ['peinture', 'paint', 'finition', 'finishing', 'vernis', 'varnish', 'teinture', 'stain', 'surface claire', 'light surface', 'solvant', 'solvent', 'detailing', 'esthetique', 'polish', 'chrome'];
const fold = s => String(s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
const has = (text, w) => new RegExp(`(^|[^a-z0-9])${fold(w).replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}($|[^a-z0-9])`).test(text);

function recommend(input = {}) {
  const lang = L(input.lang);
  const text = fold([input.industry, input.use].filter(Boolean).join(' | '));
  const scored = Object.entries(SECTOR_WORDS).map(([k, words]) => [k, words.filter(w => has(text, w)).length]).filter(([, n]) => n > 0).sort((a, b) => b[1] - a[1]);
  const sectorKey = scored.length ? scored[0][0] : null;
  const sector = SITE.sectors.find(s => s.key === sectorKey);
  const white = (sectorKey && WHITE_SECTORS.has(sectorKey)) || WHITE_WORDS.some(w => has(text, w));
  const pick = id => products(lang).find(p => p.id === id);
  const main = pick(white ? 'tshirt-blanc' : 'tshirt-couleur');
  const why = white
    ? (lang === 'en' ? 'White does not transfer colour: for paint, finishing, varnish, stain, detailing and light surfaces, and it shows the dirt.' : 'Le blanc ne transfère pas de couleur : pour la peinture, la finition, le vernis, la teinture, l’esthétique et les surfaces claires, et il montre la saleté.')
    : (lang === 'en' ? 'Coloured rags are the economical choice for grease, oil and general wiping.' : 'Le chiffon couleur est le choix économique pour la graisse, l’huile et l’essuyage général.');
  return {
    recommended: main.id,
    product: main,
    why,
    alternative: pick(white ? 'tshirt-couleur' : 'tshirt-blanc'),
    sector_page: sector ? { name: sector['name_' + lang], url: sector['url_' + lang] } : null,
    next_step: lang === 'en'
      ? 'Call quote_order with the number of bags and the client’s postal code (or pickup) for the exact total and an order link.'
      : 'Appelez quote_order avec le nombre de sacs et le code postal du client (ou ramassage) pour le total exact et un lien de commande.',
  };
}

// Exact total for an online order, computed exactly like the checkout (shared.totals).
function quoteOrder(input = {}) {
  const lang = L(input.lang);
  const raw = Array.isArray(input.lines) ? input.lines : [];
  const errors = [], lines = [], seen = new Set();
  for (const l of raw.slice(0, 10)) {
    const p = l && CAT.products[l.id];
    const qty = Number(l && l.qty);
    if (!p) { errors.push(`unknown product "${l && l.id}" (use ${Object.keys(CAT.products).join(', ')})`); continue; }
    if (seen.has(l.id) || !Number.isInteger(qty) || qty < 1) { errors.push(`bad quantity for ${l.id}`); continue; }
    if (p.available === false) { errors.push(`${l.id} is out of stock`); continue; }
    seen.add(l.id); lines.push({ id: l.id, qty });
  }
  if (!lines.length) errors.push('lines: at least one product with qty >= 1');
  if (errors.length) return { ok: false, errors };
  const bags = lines.reduce((s, l) => s + l.qty, 0);
  const pickup = input.pickup === true;
  const pc = str(input.postal_code, 7).toUpperCase().replace(/\s+/g, '');
  const bulk = lang === 'en'
    ? `Online orders are 1 to ${CAT.max} bags. For ${bags} bags, use request_quote${bags >= BULK.distributor_min_bags ? ` (from ${BULK.distributor_min_bags} bags: $${BULK.distributor_price.couleur} coloured / $${BULK.distributor_price.blanc} white T-shirt)` : ''}.`
    : `La commande en ligne va de 1 à ${CAT.max} sacs. Pour ${bags} sacs, utilisez request_quote${bags >= BULK.distributor_min_bags ? ` (dès ${BULK.distributor_min_bags} sacs : ${BULK.distributor_price.couleur} $ couleur / ${BULK.distributor_price.blanc} $ t-shirt blanc)` : ''}.`;
  if (bags > CAT.max) return { ok: false, bags, use: 'request_quote', message: bulk };
  let zone;
  if (pickup) zone = CAT.pickup;
  else {
    if (!new RegExp(CAT.postal).test(pc.length === 6 ? pc.slice(0, 3) + ' ' + pc.slice(3) : pc)) return { ok: false, errors: ['postal_code: a Québec postal code (H… or J…) is needed, or pickup: true'] };
    zone = zoneFor(pc);
    if (!zone) return { ok: false, use: 'request_quote', message: lang === 'en' ? `${pc} is outside online delivery zones. Elsewhere in Québec: from ${BULK.quebec_min_bags} bags, fee by location (request_quote), or free pickup in Laval.` : `${pc} est hors des zones de livraison en ligne. Ailleurs au Québec : dès ${BULK.quebec_min_bags} sacs, frais selon l’emplacement (request_quote), ou ramassage gratuit à Laval.` };
    if (bags < zone.min_bags) return { ok: false, use: 'quote_order', message: lang === 'en' ? `${zone.name}: minimum ${zone.min_bags} bags for delivery (or pickup in Laval).` : `${zone.name} : minimum ${zone.min_bags} sacs pour la livraison (ou ramassage à Laval).` };
  }
  const t = totals(lines, zone);
  const q = new URLSearchParams(lines.map(l => [l.id, String(l.qty)]));
  if (!pickup) q.set('code_postal', pc);
  return {
    ok: true,
    lines: lines.map(l => ({ id: l.id, name: CAT.products[l.id]['name_' + lang], bags: l.qty, price_per_bag: CAT.products[l.id].price, subtotal: r2(CAT.products[l.id].price * l.qty) })),
    delivery: { mode: pickup ? 'pickup' : 'delivery', zone: zone.name, fee: t.del, ...(pickup ? {} : { fee_note: lang === 'en' ? 'Estimated from the postal code. The order page recalculates it from the full address before payment.' : 'Estimé avec le code postal. La page de commande le recalcule avec l’adresse complète avant le paiement.' }), delay: pickup ? null : SITE.days[lang] },
    totals: { goods: t.goods, delivery: t.del, gst: t.gst, qst: t.qst, total: t.total, currency: 'CAD' },
    order_link: `${SITE.order[lang]}?${q.toString()}`,
    next_step: lang === 'en'
      ? 'Give the client this link: the cart is pre-filled; the client enters their own contact details and pays (PayPal or card). Never pay for the client.'
      : 'Donnez ce lien au client : le panier est prérempli ; le client entre ses coordonnées et paie lui-même (PayPal ou carte). Ne payez jamais à la place du client.',
  };
}

// Quote request (big orders, other regions, distributors, Interac): posted to the site's existing
// Netlify form "soumission", so it reaches the owner exactly like the quote form on the site.
async function requestQuote(input = {}, meta = {}, post = postForm) {
  const lang = L(input.lang);
  const email = str(input.email, 254).toLowerCase();
  const name = str(input.contact_name, 100) || str(input.company, 100);
  const errors = [];
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) errors.push('email');
  if (!name) errors.push('contact_name or company');
  if (!str(input.needs, 2000) && !input.bags) errors.push('needs or bags');
  if (input.client_consent !== true) errors.push('client_consent');
  if (errors.length) {
    const e = new Error(`Missing or invalid: ${errors.join(', ')}. client_consent must be true: the client agreed to be contacted by Entretien Laval.`);
    e.status = 400; throw e;
  }
  const productName = CAT.products[input.product] ? CAT.products[input.product]['name_fr'] : str(input.product, 60);
  const fields = {
    'form-name': 'soumission', langue: lang, 'bot-field': '',
    nom: name, entreprise: str(input.company, 100), courriel: email, telephone: str(input.phone, 30),
    ville: str(input.city, 80), produit: productName, quantite: input.bags ? String(Math.max(0, Math.floor(Number(input.bags)) || 0)) : '',
    message: `[Agent IA${meta.agent ? ': ' + meta.agent : ''}] ${str(input.needs, 2000)}`.trim(),
  };
  await post(fields);
  return {
    success: true, received: true,
    next: lang === 'en'
      ? `Entretien Laval will reply to ${email} with a quote. Questions: ${SITE.email}.`
      : `Entretien Laval répondra à ${email} avec une soumission. Questions : ${SITE.email}.`,
  };
}

async function postForm(fields) {
  const r = await fetch(SITE.site + '/', {
    method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams(fields).toString(), redirect: 'manual',
  });
  if (r.status >= 400) throw new Error('form post HTTP ' + r.status);
}

// ---- tool definitions (MCP tools/list and OpenAPI share these schemas) ----
const LANG = { lang: { type: 'string', enum: ['fr', 'en'], description: 'Answer language (default fr).' } };
const PIDS = Object.keys(CAT.products);
const LANG_ONLY = { type: 'object', properties: { ...LANG } };
const RECOMMEND_SCHEMA = { type: 'object', properties: { industry: { type: 'string', description: 'e.g. "garage", "body shop", "cleaning company".' }, use: { type: 'string', description: 'e.g. "oil and grease", "paint and varnish".' }, ...LANG } };
const ORDER_SCHEMA = {
  type: 'object', required: ['lines'],
  properties: {
    lines: { type: 'array', items: { type: 'object', required: ['id', 'qty'], properties: { id: { type: 'string', enum: PIDS }, qty: { type: 'integer', minimum: 1 } } }, description: 'Products and number of 25 lb bags.' },
    postal_code: { type: 'string', description: 'Delivery postal code in Québec, e.g. H7N 0G4.' },
    pickup: { type: 'boolean', description: 'Free pickup in Laval instead of delivery.' },
    ...LANG,
  },
};
const QUOTE_SCHEMA = {
  type: 'object', required: ['email', 'client_consent'],
  properties: {
    email: { type: 'string', format: 'email' }, contact_name: { type: 'string' }, company: { type: 'string' }, phone: { type: 'string' }, city: { type: 'string' },
    product: { type: 'string', enum: PIDS }, bags: { type: 'integer', minimum: 1 }, needs: { type: 'string', description: 'What the client needs, delivery place, frequency.' },
    client_consent: { type: 'boolean', description: 'Must be true: the client agreed to be contacted.' },
    ...LANG,
  },
};

const TOOLS = [
  { name: 'about', title: 'About Chiffons ÉCO', description: 'Who sells the rags, what they are, contact and how to buy.', inputSchema: LANG_ONLY, run: a => about(a.lang), readOnly: true },
  { name: 'supplier_profile', title: 'Supplier profile (procurement)', description: 'Supplier onboarding facts for a purchasing department or procurement agent: legal name, NEQ, GST/QST numbers, address, payment methods and terms, invoicing, minimums, lead time, UNSPSC code, catalogue (CSV/JSON) and printable supplier sheet.', inputSchema: LANG_ONLY, run: a => supplierProfile(a.lang), readOnly: true },
  { name: 'get_products', title: 'Products and prices', description: 'Recycled cotton rags (T-shirt, terry; white or coloured) per 25 lb bag, price before tax and availability.', inputSchema: LANG_ONLY, run: a => ({ products: products(L(a.lang)) }), readOnly: true },
  { name: 'get_delivery', title: 'Delivery and pickup', description: 'Delivery zones, fees and minimums in Greater Montréal, pickup in Laval, rest of Québec, distributors in Canada, payment.', inputSchema: LANG_ONLY, run: a => delivery(a.lang), readOnly: true },
  { name: 'recommend_rags', title: 'Recommend rags', description: 'Which rag (white or coloured) for the client’s trade or use, with the matching page.', inputSchema: RECOMMEND_SCHEMA, run: a => recommend(a), readOnly: true },
  { name: 'quote_order', title: 'Exact order total', description: 'Exact total (bags + delivery + GST + QST) for 1 to 10 bags delivered in Greater Montréal or picked up in Laval, and a pre-filled order link the client pays on.', inputSchema: ORDER_SCHEMA, run: a => quoteOrder(a), readOnly: true },
  { name: 'request_quote', title: 'Request a quote', description: 'For more than 10 bags, other regions, distributors or Interac payment: send the client’s request (with consent); Entretien Laval replies by email.', inputSchema: QUOTE_SCHEMA, run: (a, meta) => requestQuote(a, meta), readOnly: false },
];

module.exports = { TOOLS, about, supplierProfile, products, delivery, recommend, quoteOrder, requestQuote, SITE, RECOMMEND_SCHEMA, ORDER_SCHEMA, QUOTE_SCHEMA, L };
