// POST /.netlify/functions/delivery-fee  { adresse, ville, code_postal }  ->  { fee, km, source }
const { json, CAT, zoneFor } = require('../lib/shared');
const { deliveryFee } = require('../lib/distance');

exports.handler = async (event) => {
  if (event.httpMethod !== 'POST') return json(405, { error: 'method' });
  let b;
  try { b = JSON.parse(event.body || '{}'); } catch { return json(400, { error: 'json' }); }
  const s = (v, n) => (typeof v === 'string' ? v.trim().slice(0, n) : '');
  const pc = s(b && b.code_postal, 7).toUpperCase().replace(/\s+/g, '');
  const c = { adresse: s(b && b.adresse, 200), ville: s(b && b.ville, 80), code_postal: pc.slice(0, 3) + ' ' + pc.slice(3) };
  const zone = new RegExp(CAT.postal).test(c.code_postal) ? zoneFor(pc) : null;
  if (!zone) return json(400, { error: 'postal' });
  if (!c.adresse || !c.ville) return json(400, { error: 'fields' });
  return json(200, await deliveryFee(c, zone));
};
