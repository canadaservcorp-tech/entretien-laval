// Delivery fee from the client's own address.
// 1) The address (street, town: never the name, email or phone) is located with the Government of Canada geolocation service (free, no key).
// 2) Road km = straight line from the shop x the road/straight ratio of that postal area (measured once, see tools/fsa_km.json).
// 3) Fee = base + per_km x km, rounded up, kept inside the zone's published range.
// If the house cannot be located, or lands far from its postal code, the postal-area fee is used.
const { CAT } = require('./shared');
const API = 'https://www.geolocator.api.geo.ca/geolocation/en/locate?q=';
const cache = new Map();

function km(a, b) {
  const p = Math.PI / 180;
  const x = Math.sin((b[1] - a[1]) * p / 2) ** 2 + Math.cos(a[1] * p) * Math.cos(b[1] * p) * Math.sin((b[0] - a[0]) * p / 2) ** 2;
  return 2 * 6371 * Math.asin(Math.sqrt(x));
}

// "555 boul. des Laurentides, app. 12" -> "555 boul. des Laurentides"
const street = (s) => s.replace(/[,\s]+(?:app(?:t|artement)?|apt|suite|local|bureau|unit(?:é|e)?|porte|#)\.?\s*[\w-]*\s*$/i, '').replace(/\s+/g, ' ').trim();

// The service answers with its best guess: keep it only if it is the same house number and street name.
const words = (s) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().split(/[^a-z0-9]+/).filter(Boolean);
const GENERIC = new Set('rue r street st boulevard boul blvd bd avenue av ave chemin ch road rd rang place pl route rte autoroute aut montee mtee cote terrasse croissant drive dr saint sainte ste est ouest nord sud east west north south e o n s w du des de d la le les l'.split(' '));
function sameStreet(asked, title) {
  const a = words(asked), t = new Set(words(String(title || '').split(',')[0]));
  const names = a.slice(1).filter((x) => !GENERIC.has(x));
  return t.has(a[0]) && names.length > 0 && names.filter((x) => t.has(x)).length * 2 >= names.length;
}

async function locate(adresse, ville, area) {
  if (!/\d/.test(adresse) || !area) return null;
  const ctl = new AbortController(), timer = setTimeout(() => ctl.abort(), 4000);
  try {
    const r = await fetch(API + encodeURIComponent(`${street(adresse)}, ${ville}, QC`), { signal: ctl.signal });
    if (!r.ok) return null;
    const list = await r.json();
    // Only a real house position (not a street centre), and close to the postal code the client gave.
    const max = area.far;
    const hit = (Array.isArray(list) ? list : []).slice(0, 10).find((x) => x && x.qualifier === 'INTERPOLATED_POSITION' && sameStreet(street(adresse), x.title)
      && x.geometry && Array.isArray(x.geometry.coordinates) && km(x.geometry.coordinates, area.at) <= max);
    return hit ? hit.geometry.coordinates : null;
  } catch { return null; } finally { clearTimeout(timer); }
}

// zone: result of zoneFor(postal code). Returns { fee, km, source: 'address' | 'postal' }.
async function deliveryFee(contact, zone) {
  const fsa = contact.code_postal.slice(0, 3), area = CAT.areas[fsa];
  const byPostal = { fee: zone.fee, km: area ? Math.round(area.km) : null, source: 'postal' };
  const key = [street(contact.adresse), contact.ville, contact.code_postal].join('|').toLowerCase();
  if (cache.has(key)) return cache.get(key);
  const at = await locate(contact.adresse, contact.ville, area);
  if (!at) return byPostal;
  const ratio = Math.min(2, Math.max(1.2, area.km / Math.max(km(CAT.origin, area.at), 0.5)));
  const road = km(CAT.origin, at) * ratio;
  const fee = Math.min(zone.fee_max, Math.max(zone.fee_min, Math.ceil(CAT.base_fee + CAT.per_km * road)));
  const out = { fee, km: Math.max(1, Math.round(road)), source: 'address' };
  if (cache.size > 500) cache.clear();
  cache.set(key, out);
  return out;
}

module.exports = { deliveryFee, street };
