// POST /.netlify/functions/create-order  { lang, lines:[{id,qty}], contact:{...}, fee_shown }  ->  { id }
const { json, validate, apiBase, accessToken, orderBody } = require('../lib/shared');
const { deliveryFee } = require('../lib/distance');

exports.handler = async (event) => {
  if (event.httpMethod !== 'POST') return json(405, { error: 'method' });
  let b;
  try { b = JSON.parse(event.body || '{}'); } catch { return json(400, { error: 'json' }); }
  const v = validate(b);
  if (v.error) return json(400, { error: v.error });
  if (v.mode === 'delivery' && b.fee_shown !== undefined) {
    // Same calculation as the page. The client never pays a delivery fee different from the one shown.
    const d = await deliveryFee(v.contact, v.zone);
    if (Number(b.fee_shown) !== d.fee) return json(409, { error: 'fee', ...d });
    v.zone = { ...v.zone, fee: d.fee };
  }
  try {
    const r = await fetch(apiBase() + '/v2/checkout/orders', {
      method: 'POST',
      headers: { Authorization: 'Bearer ' + (await accessToken()), 'Content-Type': 'application/json', Prefer: 'return=minimal' },
      body: JSON.stringify(orderBody(v)),
    });
    const d = await r.json();
    if (!r.ok || !d.id) { console.error('create-order', r.status, JSON.stringify(d).slice(0, 800)); return json(502, { error: 'paypal' }); }
    return json(200, { id: d.id });
  } catch (e) {
    console.error('create-order', e.message);
    return json(502, { error: 'paypal' });
  }
};
