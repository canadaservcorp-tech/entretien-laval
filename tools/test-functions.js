// Server tests for the PayPal checkout, PayPal API mocked. Run: node test-functions.js <repo path>
const path = require('path'); const R = process.argv[2];
process.env.PAYPAL_CLIENT_ID='id'; process.env.PAYPAL_CLIENT_SECRET='sec';
let sent=null, calls=[];
let geo = null; // answer of the location service
global.fetch = async (url, opt) => { calls.push(url);
  if (url.includes('geolocator')) { if (geo === 'down') throw new Error('down'); return {ok:true,status:200,json:async()=>geo||[]}; }
  if (url.endsWith('/v1/oauth2/token')) return {ok:true, status:200, json:async()=>({access_token:'T'})};
  if (url.endsWith('/v2/checkout/orders')) { sent = JSON.parse(opt.body); return {ok:true,status:201,json:async()=>({id:'5O190127TN364715T'})}; }
  if (url.includes('/capture')) { if (url.includes('DECLINED1')) return {ok:false,status:422,json:async()=>({details:[{issue:'INSTRUMENT_DECLINED'}]})};
    return {ok:true,status:201,json:async()=>({id:'5O190127TN364715T',status:'COMPLETED',purchase_units:[{payments:{captures:[{id:'CAP1',status:'COMPLETED',amount:{value:'90.84'}}]}}]})}; }
};
const co = require(path.join(R,'netlify/functions/create-order.js')).handler;
const cap = require(path.join(R,'netlify/functions/capture-order.js')).handler;
const S = require(path.join(R,'netlify/lib/shared.js'));
// test values (independent of the real settings in tools/content_order.py)
Object.assign(S.CAT, {enabled: true, free: 10, max: 10, zones: [{id:'laval',name:'Laval',prefixes:['H7'],fees:{H7N:15},fee_min:15,fee_max:43,min_bags:1},{id:'montreal',name:'Montréal',prefixes:['H'],fees:{H2X:40},fee_min:18,fee_max:59,min_bags:2},{id:'rive-sud',name:'Rive-Sud',prefixes:['J4','J3Y'],fees:{J4K:50},fee_min:46,fee_max:70,min_bags:2}],
  pickup: {id:'pickup',name:'Ramassage à Laval',fee:0,min_bags:1}});
S.CAT.products['ratine-blanc'].available = false;
const contact = {nom:'Garage Test',entreprise:'Garage Test inc.',courriel:'a@b.ca',telephone:'4385551234',adresse:'100 boul. Test',ville:'Laval',code_postal:'h7n0g4'};
const ev = b => ({httpMethod:'POST', body:JSON.stringify(b)});
const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m); if(!c) process.exitCode=1;};
(async()=>{
  let r = await co(ev({lang:'fr',lines:[{id:'tshirt-couleur',qty:2}],contact}));
  ok(r.statusCode===200 && JSON.parse(r.body).id==='5O190127TN364715T','create order 2 colour bags -> 200');
  const a = sent.purchase_units[0].amount, b=a.breakdown;
  // 2*40=80 + 15 delivery = 95 ; GST 4.75 ; QST 9.48 ; total 109.23
  console.log('   amount', a.value, 'items', b.item_total.value, 'ship', b.shipping.value, 'tax', b.tax_total.value);
  ok(a.value==='109.23' && b.item_total.value==='80.00' && b.shipping.value==='15.00' && b.tax_total.value==='14.23','totals 80 + 15 + GST 4.75 + QST 9.48 = 109.23');
  ok((+b.item_total.value + +b.shipping.value + +b.tax_total.value).toFixed(2)===a.value,'breakdown sums to total');
  ok(sent.purchase_units[0].shipping.address.postal_code==='H7N 0G4','postal normalised');
  ok(!JSON.stringify(sent).toLowerCase().includes('surcharge') && b.handling===undefined,'no payment-method fee in order');
  r = await co(ev({lang:'fr',lines:[{id:'tshirt-couleur',qty:6},{id:'tshirt-blanc',qty:4}],contact})); const a2=sent.purchase_units[0].amount;
  ok(a2.breakdown.shipping.value==='0.00','10 bags -> free delivery'); console.log('   10 bags total', a2.value);
  for (const [label,b] of [['price tampering ignored (no price field accepted)',{lang:'fr',lines:[{id:'tshirt-couleur',qty:1,price:1}],contact}]]) { r=await co(ev(b)); ok(r.statusCode===200 && sent.purchase_units[0].items[0].unit_amount.value==='40.00',label); }
  const bad = [['qty 11 rejected',{lang:'fr',lines:[{id:'tshirt-couleur',qty:11}],contact}],['0 bags rejected',{lang:'fr',lines:[{id:'tshirt-couleur',qty:0}],contact}],
    ['fake product rejected',{lang:'fr',lines:[{id:'gold',qty:1}],contact}],['decimal qty rejected',{lang:'fr',lines:[{id:'tshirt-couleur',qty:1.5}],contact}],
    ['negative qty rejected',{lang:'fr',lines:[{id:'tshirt-couleur',qty:-3},{id:'tshirt-blanc',qty:2}],contact}],
    ['out-of-stock product rejected',{lang:'fr',lines:[{id:'ratine-blanc',qty:1}],contact}],
    ['Vaudreuil J7V rejected (not in a zone)',{lang:'fr',lines:[{id:'tshirt-couleur',qty:2}],contact:{...contact,ville:'Vaudreuil-Dorion',code_postal:'J7V 1A1'}}],
    ['duplicate line rejected',{lang:'fr',lines:[{id:'tshirt-couleur',qty:9},{id:'tshirt-couleur',qty:9}],contact}],
    ['Ontario postal K1A rejected',{lang:'fr',lines:[{id:'tshirt-couleur',qty:2}],contact:{...contact,code_postal:'K1A 0B1'}}],
    ['delivery without address rejected',{lang:'fr',lines:[{id:'tshirt-couleur',qty:1}],contact:{...contact,adresse:''}}],
    ['bad email rejected',{lang:'fr',lines:[{id:'tshirt-couleur',qty:1}],contact:{...contact,courriel:'x'}}]];
  for (const [label,b] of bad) { r=await co(ev(b)); ok(r.statusCode===400,label+' ('+JSON.parse(r.body).error+')'); }
  const mtl = {...contact, ville:'Montréal', code_postal:'H2X 1Y4'};
  r = await co(ev({lang:'fr',lines:[{id:'tshirt-couleur',qty:2}],contact:mtl})); const a3=sent.purchase_units[0].amount;
  // 80 + 40 = 120 ; GST 6.00 ; QST 11.97 ; total 137.97
  ok(r.statusCode===200 && a3.breakdown.shipping.value==='40.00' && a3.value==='137.97','Montréal H2X 2 bags -> 40 delivery by distance, total 137.97');
  r = await co(ev({lang:'fr',lines:[{id:'tshirt-couleur',qty:1}],contact:mtl})); ok(r.statusCode===400 && JSON.parse(r.body).error==='min','Montréal 1 bag rejected (min 2)');
  r = await co(ev({lang:'fr',lines:[{id:'tshirt-couleur',qty:1}],contact})); ok(r.statusCode===200 && sent.purchase_units[0].amount.breakdown.shipping.value==='15.00','Laval 1 bag -> 15 delivery');
  const rs = {...contact, ville:'Longueuil', code_postal:'J4K 1A1'};
  r = await co(ev({lang:'fr',lines:[{id:'tshirt-couleur',qty:2}],contact:rs})); const a4=sent.purchase_units[0].amount;
  // 80 + 50 = 130 ; GST 6.50 ; QST 12.97 ; total 149.47
  ok(r.statusCode===200 && a4.breakdown.shipping.value==='50.00' && a4.value==='149.47','Rive-Sud J4K 2 bags -> 50 delivery by distance, total 149.47');
  r = await co(ev({lang:'fr',lines:[{id:'tshirt-couleur',qty:2}],contact:{...rs,code_postal:'J4Z 1A1'}})); ok(r.statusCode===200 && sent.purchase_units[0].amount.breakdown.shipping.value==='70.00','postal area missing from the table -> highest fee of the zone');
  r = await co(ev({lang:'fr',lines:[{id:'tshirt-couleur',qty:1}],contact:rs})); ok(r.statusCode===400 && JSON.parse(r.body).error==='min','Rive-Sud 1 bag rejected (min 2)');
  r = await co(ev({lang:'fr',mode:'pickup',lines:[{id:'tshirt-couleur',qty:1}],contact:{nom:'Client',courriel:'a@b.ca',telephone:'4385551234'}}));
  const pu=sent.purchase_units[0];
  // 40 + 0 ; GST 2.00 ; QST 3.99 ; total 45.99
  ok(r.statusCode===200 && pu.amount.breakdown.shipping.value==='0.00' && pu.amount.value==='45.99' && !pu.shipping && sent.application_context.shipping_preference==='NO_SHIPPING','pickup 1 bag, no address -> free, NO_SHIPPING, total 45.99');
  r = await co(ev({lang:'fr',lines:[{id:'tshirt-couleur',qty:1}],contact})); ok(sent.application_context.shipping_preference==='SET_PROVIDED_ADDRESS' && sent.purchase_units[0].shipping,'delivery keeps the provided address');
  // --- fee from the client's address ---
  const df = require(path.join(R,'netlify/functions/delivery-fee.js')).handler;
  const at = (x,y,q='INTERPOLATED_POSITION',t='555 Boulevard Des Laurentides, Laval, Quebec') => [{qualifier:q,title:t,geometry:{coordinates:[x,y]}}];
  const ask = async c => { const q = await df(ev(c)); return {code:q.statusCode, ...JSON.parse(q.body)}; };
  geo = at(-73.6935,45.5717); let d1 = await ask({adresse:'555 boul. des Laurentides, app. 12',ville:'Laval',code_postal:'H7G 2V6'});
  ok(d1.source==='address' && d1.km>=3 && d1.km<=5 && d1.fee>=15 && d1.fee<=17,'address located -> fee from its own distance ('+d1.km+' km, '+d1.fee+' $)');
  ok(!decodeURIComponent(calls[calls.length-1]).includes('app.'),'apartment number not sent');
  geo = at(-71.95,46.06,undefined,'275 Rue Notre-Dame Est, Victoriaville, Quebec'); let d2 = await ask({adresse:'275 rue Notre-Dame Est',ville:'Montréal',code_postal:'H2X 1Y4'});
  ok(d2.source==='postal' && d2.fee===40,'result in another town ignored -> postal-code fee');
  geo = at(-73.57,45.51,'INTERPOLATED_CENTROID','1 Rue Vague, Montréal, Quebec'); ok((await ask({adresse:'1 rue Vague',ville:'Montréal',code_postal:'H2X 1Y4'})).source==='postal','street centre (no house number) ignored');
  geo = at(-73.57,45.51,undefined,'999 Rue Autre, Montréal, Quebec'); ok((await ask({adresse:'999 rue Inexistante',ville:'Montréal',code_postal:'H2X 1Y4'})).source==='postal','another street with the same number ignored');
  geo = 'down'; ok((await ask({adresse:'9 rue Panne',ville:'Montréal',code_postal:'H2X 1Y4'})).fee===40,'location service down -> postal-code fee');
  ok((await ask({adresse:'1 rue X',ville:'Ottawa',code_postal:'K1A 0B1'})).code===400,'fee refused outside zones');
  geo = at(-73.6935,45.5717); const lc = {...contact,adresse:'555 boul. des Laurentides',code_postal:'H7G 2V6'}; const L4=[{id:'tshirt-couleur',qty:4}];
  r = await co(ev({lang:'fr',lines:L4,contact:lc,fee_shown:99})); ok(r.statusCode===409 && JSON.parse(r.body).fee===d1.fee,'fee shown differs -> 409 with the right fee, nothing charged');
  r = await co(ev({lang:'fr',lines:L4,contact:lc,fee_shown:d1.fee})); ok(r.statusCode===200 && +sent.purchase_units[0].amount.breakdown.shipping.value===d1.fee,'fee shown matches -> charged exactly that');
  r = await co({httpMethod:'GET'}); ok(r.statusCode===405,'GET rejected');
  r = await cap(ev({orderID:'5O190127TN364715T'})); const d=JSON.parse(r.body); ok(r.statusCode===200 && d.status==='COMPLETED' && d.capture_id==='CAP1','capture ok');
  r = await cap(ev({orderID:'DECLINED1XYZ'})); ok(r.statusCode===422 && JSON.parse(r.body).issue==='INSTRUMENT_DECLINED','declined card -> restart signal');
  r = await cap(ev({orderID:'../../evil'})); ok(r.statusCode===400,'bad order id rejected');
  delete process.env.PAYPAL_CLIENT_SECRET; r = await co(ev({lang:'fr',lines:[{id:'tshirt-couleur',qty:1}],contact})); ok(r.statusCode===502,'missing secret -> 502, no crash');
})();
