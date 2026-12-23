/* Online order page: live totals + PayPal Buttons.
   Totals shown here are for display only; the server (netlify/lib/shared.js) recomputes them from its own catalog.
   No payment-method fee is ever added (PayPal user agreement + Québec Consumer Protection Act). */
document.addEventListener('DOMContentLoaded', function () {
  var C = window.ORDER_CFG, U = C.ui;
  var $ = function (id) { return document.getElementById(id); };
  var form = $('oform'), err = $('o-err');
  var r2 = function (n) { return Math.round((n + Number.EPSILON) * 100) / 100; };
  var PRICE = {}; C.products.forEach(function (p) { PRICE[p.id] = p; });

  function money(n) {
    var o = { minimumFractionDigits: 2, maximumFractionDigits: 2 };
    return C.lang === 'fr' ? n.toLocaleString('fr-CA', o) + ' $' : '$' + n.toLocaleString('en-CA', o);
  }
  function lines() {
    return [].map.call(document.querySelectorAll('.oqty'), function (i) {
      return { id: i.getAttribute('data-id'), qty: Math.max(0, Math.floor(Number(i.value) || 0)) };
    }).filter(function (l) { return l.qty > 0; });
  }
  function totals(ls, z) {
    var goods = 0, bags = 0;
    ls.forEach(function (l) { goods += PRICE[l.id].price * l.qty; bags += l.qty; });
    var del = (bags === 0 || !z) ? 0 : ((C.free && bags >= C.free) ? 0 : z.fee);
    var sub = goods + del, gst = r2(sub * C.gst), qst = r2(sub * C.qst);
    return { bags: bags, goods: r2(goods), del: r2(del), gst: gst, qst: qst, total: r2(goods + del + gst + qst) };
  }
  function val(name) { var e = form.elements[name]; return e ? String(e.value).trim() : ''; }
  function postal() { var p = val('code_postal').toUpperCase().replace(/\s+/g, ''); return p.length === 6 ? p.slice(0, 3) + ' ' + p.slice(3) : p; }
  function mode() { var m = form.querySelector('input[name=mode]:checked'); return m && m.value === 'pickup' ? 'pickup' : 'delivery'; }
  // Delivery fee from the client's own address (server: delivery-fee). near = last answer, for the address in near.key.
  var near = null, asked = '', timer;
  function addrKey() {
    var p = postal();
    return mode() === 'delivery' && val('adresse') && val('ville') && new RegExp(C.postal).test(p) ? [val('adresse'), val('ville'), p].join('|') : '';
  }
  function setFee(key, d) {
    near = { key: key, fee: d.fee, km: d.km, source: d.source };
    $('o-dist').textContent = (d.source === 'address' ? U.dist_ok : U.dist_pc).replace('{km}', d.km).replace('{fee}', money(d.fee));
  }
  function lookup() {
    var key = addrKey();
    clearTimeout(timer);
    if (!key || !zone()) { $('o-dist').textContent = U.dist_help; return; }
    if (near && near.key === key || asked === key) return;
    $('o-dist').textContent = U.dist_wait;
    timer = setTimeout(function () {
      asked = key;
      post('delivery-fee', { adresse: val('adresse'), ville: val('ville'), code_postal: postal() })
        .then(function (d) { if (typeof d.fee !== 'number') throw new Error('fee'); return d; })
        .catch(function () { var z = zone(); return { fee: z ? z.fee : 0, km: '?', source: 'postal' }; })
        .then(function (d) {
          asked = '';
          if (addrKey() !== key) return lookup();
          setFee(key, d);
          form.dispatchEvent(new Event('input', { bubbles: true }));
        });
    }, 700);
  }
  function zone() {
    if (mode() === 'pickup') return C.pickup;
    var p = postal().replace(/\s+/g, '');
    for (var i = 0; i < C.zones.length; i++)
      for (var j = 0; j < C.zones[i].prefixes.length; j++) if (p.indexOf(C.zones[i].prefixes[j]) === 0) {
        var z = C.zones[i], f = z.fees[p.slice(0, 3)];
        return p.length < 3 ? null : { id: z.id, name: z.name, min_bags: z.min_bags, fee: near && near.key === addrKey() ? near.fee : (f === undefined ? z.fee_max : f) };
      }
    return null;
  }
  function syncMode() {
    var pick = mode() === 'pickup';
    $('o-addr').hidden = pick;
    ['adresse', 'ville', 'code_postal'].forEach(function (k) { form.elements[k].required = !pick; });
  }
  function contact() {
    return { nom: val('nom'), entreprise: val('entreprise'), courriel: val('courriel'), telephone: val('telephone'),
             adresse: val('adresse'), ville: val('ville'), code_postal: postal(), instructions: val('instructions') };
  }
  function problem() {
    var z = zone(), t = totals(lines(), z), c = contact();
    if (t.bags < 1 || t.bags > C.max) return U.e_bags.replace('{max}', C.max);
    var pick = mode() === 'pickup';
    if (!c.nom || !c.courriel || !c.telephone || (!pick && (!c.adresse || !c.ville || !c.code_postal)) || !form.checkValidity()) return U.e_fields;
    if (!pick && (!new RegExp(C.postal).test(c.code_postal) || !z)) return U.e_postal;
    if (t.bags < z.min_bags) return U.e_min.replace('{min}', z.min_bags).replace('{zone}', z.name);
    if (!pick && (!near || near.key !== addrKey())) return U.dist_wait;
    return '';
  }
  function show(msg) { err.textContent = msg; err.hidden = !msg; }
  function render() {
    var z = zone(), t = totals(lines(), z);
    $('o-goods').textContent = money(t.goods);
    $('o-del').textContent = !z ? (postal().length < 3 ? U.fee_hint : '–') : (t.bags && t.del === 0 ? U.free : money(t.del)) + (t.bags ? ' · ' + (mode() === 'pickup' ? U.pickup : z.name) : '');
    $('o-gst').textContent = z ? money(t.gst) : '–';
    $('o-qst').textContent = z ? money(t.qst) : '–';
    $('o-total').textContent = z ? money(t.total) : '–';
  }
  function post(fn, body) {
    return fetch(C.fn + '/' + fn, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) })
      .then(function (r) { return r.json(); });
  }
  function record(d) {
    var z = zone(), t = totals(lines(), z), c = contact();
    var data = { 'form-name': 'commande', langue: C.lang, mode: mode() === 'pickup' ? 'Ramassage' : 'Livraison', commande_paypal: d.id, capture: d.capture_id || '', statut: d.capture_status || d.status,
                 montant: d.amount || String(t.total),
                 details: lines().map(function (l) { return l.qty + ' x ' + PRICE[l.id].name; }).join(' | '),
                 totaux: 'Produits ' + t.goods + ' / Livraison ' + t.del + ' / TPS ' + t.gst + ' / TVQ ' + t.qst + ' / Total ' + t.total };
    Object.keys(c).forEach(function (k) { data[k] = c[k]; });
    return fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(data).toString() })
      .then(function (r) { if (!r.ok) throw new Error('form'); });
  }

  var started = '';
  function recordStart() {
    var c = contact();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(c.courriel) || started === c.courriel) return;
    started = c.courriel;
    var t = totals(lines(), zone());
    var data = { 'form-name': 'commande-debut', langue: C.lang, mode: mode() === 'pickup' ? 'Ramassage' : 'Livraison', nom: c.nom, entreprise: c.entreprise,
                 courriel: c.courriel, telephone: c.telephone, ville: c.ville, montant: String(t.total),
                 details: lines().map(function (l) { return l.qty + ' x ' + PRICE[l.id].name; }).join(' | ') };
    fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(data).toString() }).catch(function () {});
  }
  form.elements.courriel.addEventListener('change', recordStart);

  var qs = new URLSearchParams(location.search);
  [].forEach.call(document.querySelectorAll('.oqty'), function (i) {
    var n = Math.floor(Number(qs.get(i.getAttribute('data-id'))) || 0);
    if (n > 0 && !i.disabled) i.value = Math.min(n, C.max);
  });
  ['ville', 'code_postal'].forEach(function (k) { var v = qs.get(k), e = form.elements[k]; if (v && e) e.value = v.slice(0, 60); });
  if (qs.get('mode') === 'pickup') form.querySelector('input[name=mode][value=pickup]').checked = true;
  syncMode();
  render();
  form.addEventListener('change', function () { syncMode(); render(); lookup(); });
  form.addEventListener('input', function () { render(); lookup(); if (!err.hidden && !problem()) show(''); });
  form.addEventListener('submit', function (e) { e.preventDefault(); });
  render(); lookup();

  if (!window.paypal) { show(U.e_pay); return; }
  window.paypal.Buttons({
    style: { layout: 'vertical', label: 'pay' },
    onInit: function (data, actions) {
      var sync = function () { if (problem()) actions.disable(); else actions.enable(); };
      sync(); form.addEventListener('input', sync);
    },
    onClick: function () { show(problem()); },
    createOrder: function () {
      return post('create-order', { lang: C.lang, mode: mode(), lines: lines(), contact: contact(), fee_shown: mode() === 'pickup' ? undefined : zone().fee }).then(function (d) {
        if (d.error === 'fee') { setFee(addrKey(), d); render(); show(U.e_fee.replace('{fee}', money(d.fee))); throw new Error('fee'); }
        if (!d.id) { show(d.error === 'postal' ? U.e_postal : d.error === 'stock' ? U.e_stock : d.error === 'min' ? problem() : U.e_pay); throw new Error(d.error || 'create'); }
        return d.id;
      });
    },
    onApprove: function (data, actions) {
      return post('capture-order', { orderID: data.orderID }).then(function (d) {
        if (d.issue === 'INSTRUMENT_DECLINED') return actions.restart();
        if (d.status !== 'COMPLETED') { show(U.e_pay); return; }
        return record(d).then(function () { location.href = C.thanks + '?commande=' + encodeURIComponent(d.id); },
                              function () { show(U.e_after + d.id); });
      });
    },
    onError: function () { if (err.hidden) show(U.e_pay); }
  }).render('#paypal-buttons');
});
