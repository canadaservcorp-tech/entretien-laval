"""Keyword pages, batch 3: printing companies, hardware / building-supply stores, and a page for
purchasing departments and procurement agents (prices, supplier sheet, catalogue, AI agent).
Same structure as content_sectors2. Prices and fees come from content_order so they match checkout."""
import content_order as O

BAG, BAGS, SHOP, WARE, WHITE = ("sac-chiffons-t-shirt-couleur-25-lb.webp", "sacs-chiffons-couleur-25-lb.webp",
    "sac-de-chiffons-d-atelier-conditionnes-prets-a-l-u.webp", "entrepot-sacs-chiffons-blancs-et-couleur.webp", "sacs-chiffons-blancs-25-lb.webp")
_Z = {z["id"]: z for z in O.CHECKOUT["zones"]}
_FEES_FR = f"Laval {O.fee('laval', 'fr')} (dès {_Z['laval']['min_bags']} sacs), Montréal {O.fee('montreal', 'fr')} (dès {_Z['montreal']['min_bags']} sacs), Rive-Nord {O.fee('rive-nord', 'fr')} et Rive-Sud {O.fee('rive-sud', 'fr')} (dès {_Z['rive-sud']['min_bags']} sacs)"
_FEES_EN = f"Laval {O.fee('laval', 'en')} (from {_Z['laval']['min_bags']} bags), Montréal {O.fee('montreal', 'en')} (from {_Z['montreal']['min_bags']} bags), North Shore {O.fee('rive-nord', 'en')} and South Shore {O.fee('rive-sud', 'en')} (from {_Z['rive-sud']['min_bags']} bags)"
SITE = "https://entretienlaval.ca"

P = {}

def S(key, img, rel, fr, en):
    P[key] = {"kind": "sector", "img": img, "rel": rel, "fr": fr, "en": en}

S("imprimerie", WHITE, ["blancs", "guide-solvants", "industrie"],
 {"path": "/chiffons-imprimerie-presse/", "short": "Imprimeries",
  "title": "Chiffons pour imprimeries : presses, encre, sérigraphie",
  "desc": "Chiffons d'essuyage pour imprimeries : nettoyer presses, rouleaux, blanchets et écrans de sérigraphie. T-shirt blanc qui ne déteint pas, 64 $ le sac de 25 lb.",
  "eyebrow": "Imprimeries · presses offset · sérigraphie · grand format", "h1": "Chiffons pour imprimeries et ateliers d'impression",
  "lede": "Pour nettoyer les presses, les rouleaux, les blanchets et les écrans, et essuyer l'encre, en [packs]. Le t-shirt blanc ne laisse pas de couleur sur vos pièces.",
  "card": "Presses, rouleaux, blanchets, écrans : le t-shirt blanc, sans transfert de couleur.",
  "alt": "Sacs de chiffons blancs recyclés pour imprimerie",
  "body": """<h2>Les usages en imprimerie</h2>
<ul><li><b>Presses offset</b> : nettoyage des rouleaux, des blanchets et des bâtis avec votre solvant habituel.</li>
<li><b>Sérigraphie</b> : écrans, raclettes, tables et encre renversée.</li>
<li><b>Numérique et grand format</b> : entretien des machines, plateaux et zones de finition.</li>
<li><b>Atelier</b> : mains, outils, planchers et déversements d'encre ou d'huile.</li></ul>
<h2>Blanc ou couleur?</h2>
<p>Sur la presse et les pièces en contact avec le papier, prenez le <a href="{{blancs}}">t-shirt blanc</a> (64 $ le [pack]) : il ne déteint pas avec les solvants de nettoyage et on voit tout de suite l'encre qui reste. Pour les planchers et le gros nettoyage, le <a href="{{couleur}}">chiffon couleur</a> à 40 $ suffit.</p>
<p>Nos chiffons sont coupés en morceaux prêts à utiliser, sans boutons, fermetures éclair ni métal : rien qui raye un rouleau ou un cylindre.</p>
<h2>Solvants et chiffons souillés</h2>
<p>Les chiffons imbibés de solvant ou d'encre à l'huile vont dans un contenant métallique fermé. Voir les guides <a href="{{guide-solvants}}">chiffons et solvants</a> et <a href="{{guide-souilles}}">chiffons souillés en entreprise</a>.</p>
<h2>Commandes régulières</h2>
<p>Livraison à Laval, Montréal, Rive-Nord et Rive-Sud en 5 jours; ailleurs au Québec dès 1 000 lb. Les imprimeries qui en passent beaucoup peuvent demander une soumission pour des livraisons planifiées. Voir aussi <a href="{{industrie}}">chiffons industriels</a>.</p>""",
  "faq": [("Quel chiffon pour nettoyer une presse offset?", "Le t-shirt blanc : coton doux, peu pelucheux, qui ne déteint pas avec les solvants de nettoyage."),
          ("Les chiffons conviennent-ils à la sérigraphie?", "Oui, pour essuyer les écrans, les raclettes et l'encre. Utilisez le produit de nettoyage recommandé par le fabricant de l'encre."),
          ("Combien coûte un sac de chiffons pour imprimerie?", "64 $ le sac de 25 lb de t-shirt blanc, avant taxes. Dès 50 sacs, 54 $ avec ramassage à Laval.")]},
 {"path": "/en/print-shop-rags/", "short": "Print shops",
  "title": "Print shop rags: presses, ink and screen printing",
  "desc": "Wiping rags for printing companies: clean presses, rollers, blankets and screens. White T-shirt rags that won't bleed, $64 per 25 lb bag, Laval and Montréal.",
  "eyebrow": "Print shops · offset presses · screen printing · wide format", "h1": "Rags for printing companies and print shops",
  "lede": "For cleaning presses, rollers, blankets and screens and wiping ink, in [packs]. White T-shirt rags leave no colour on your parts.",
  "card": "Presses, rollers, blankets, screens: white T-shirt rags with no colour transfer.",
  "alt": "Bags of white recycled rags for print shops",
  "body": """<h2>What print shops use our rags for</h2>
<ul><li><b>Offset presses</b>: cleaning rollers, blankets and frames with your usual solvent.</li>
<li><b>Screen printing</b>: screens, squeegees, tables and ink spills.</li>
<li><b>Digital and wide format</b>: machine upkeep, beds and finishing areas.</li>
<li><b>Shop</b>: hands, tools, floors and ink or oil spills.</li></ul>
<h2>White or coloured?</h2>
<p>On the press and on parts that touch the paper, use <a href="{{blancs}}">white T-shirt rags</a> ($64 per [pack]): they won't bleed with cleaning solvents and you can see the ink that's left. For floors and heavy cleanup, <a href="{{couleur}}">coloured rags</a> at $40 are enough.</p>
<p>Our rags are cut into ready-to-use pieces with no buttons, zippers or metal: nothing to scratch a roller or cylinder.</p>
<h2>Solvents and soiled rags</h2>
<p>Rags soaked with solvent or oil-based ink go in a closed metal container. See the guides <a href="{{guide-solvants}}">rags and solvents</a> and <a href="{{guide-souilles}}">soiled rags at work</a>.</p>
<h2>Regular orders</h2>
<p>Delivery in Laval, Montréal, the North Shore and the South Shore in 5 days; elsewhere in Québec from 1,000 lb. Print shops that use a lot can request a quote for scheduled deliveries. See also <a href="{{industrie}}">industrial rags</a>.</p>""",
  "faq": [("Which rag should I use to clean an offset press?", "White T-shirt rags: soft, low-lint cotton that won't bleed with cleaning solvents."),
          ("Are the rags good for screen printing?", "Yes, for wiping screens, squeegees and ink. Use the cleaner recommended by the ink manufacturer."),
          ("How much is a bag of print shop rags?", "$64 per 25 lb bag of white T-shirt rags, before tax. From 50 bags, $54 with pickup in Laval.")]})

S("quincaillerie", BAGS, ["gros", "pieces-auto", "construction"],
 {"path": "/chiffons-quincailleries-materiaux-construction/", "short": "Quincailleries et matériaux",
  "title": "Chiffons à revendre pour quincailleries et matériaux",
  "desc": "Guenilles recyclées en sacs de 25 lb pour quincailleries et fournisseurs de matériaux : à revendre aux entrepreneurs. Prix distributeur dès 50 sacs.",
  "eyebrow": "Quincailleries · matériaux de construction · centres de rénovation", "h1": "Chiffons pour quincailleries et fournisseurs de matériaux de construction",
  "lede": "Des sacs de 25 lb scellés à revendre aux entrepreneurs, peintres et plombiers, ou à utiliser dans votre cour et votre atelier.",
  "card": "Sacs scellés à revendre aux entrepreneurs, prix distributeur dès 50 sacs.",
  "alt": "Sacs de chiffons recyclés à revendre en quincaillerie",
  "body": """<h2>Un produit que vos clients entrepreneurs achètent souvent</h2>
<p>Peintres, plombiers, menuisiers, entrepreneurs généraux et propriétaires qui rénovent achètent des guenilles avec leur peinture, leur teinture, leurs scellants et leurs outils. Nos sacs de 25 lb scellés se placent au comptoir, près de la peinture ou en entrepôt.</p>
<ul><li><b>Chiffon couleur</b> : usage général, chantiers, huile, mains et outils.</li>
<li><b>Chiffon blanc</b> : teinture, vernis, peinture et finition, sans transfert de couleur.</li></ul>
<h2>Prix distributeur</h2>
<ul><li>Au détail : 40 $ couleur, 64 $ t-shirt blanc le [pack].</li>
<li>Dès 50 [packs] : 31 $ couleur, 54 $ t-shirt blanc, ramassage à Laval.</li></ul>
<p>Prix avant taxes. Produits mélangés acceptés. Voir les conditions des <a href="{{gros}}">guenilles en gros</a>.</p>
<h2>Pour votre propre cour et votre atelier</h2>
<p>Cour à bois, centre de coupe, comptoir de peinture, location d'outils : le <a href="{{couleur}}">chiffon couleur</a> sert aussi à l'interne. Livraison à Laval, Montréal, Rive-Nord et Rive-Sud; ailleurs au Québec dès 1 000 lb.</p>""",
  "faq": [("Offrez-vous un prix pour la revente en quincaillerie?", "Oui : dès 50 sacs de 25 lb, 31 $ couleur et 54 $ t-shirt blanc avant taxes, avec ramassage à Laval."),
          ("Les sacs sont-ils prêts à vendre?", "Oui. Ce sont des sacs de 25 lb scellés, faciles à entreposer et à placer au comptoir."),
          ("Livrez-vous les fournisseurs de matériaux en région?", "Oui, ailleurs au Québec à partir de 1 000 lb (40 sacs) par livraison, avec des frais selon la distance.")]},
 {"path": "/en/hardware-building-supply-rags/", "short": "Hardware and building supply",
  "title": "Rags for resale at hardware and building supply stores",
  "desc": "Recycled shop rags in 25 lb bags for hardware stores and building material suppliers: resell to contractors or use in your yard. Distributor price from 50 bags.",
  "eyebrow": "Hardware stores · building materials · home centres", "h1": "Rags for hardware stores and building material suppliers",
  "lede": "Sealed 25 lb bags to resell to contractors, painters and plumbers, or to use in your yard and shop.",
  "card": "Sealed bags to resell to contractors, distributor price from 50 bags.",
  "alt": "Bags of recycled rags for resale in hardware stores",
  "body": """<h2>A product your contractor customers buy often</h2>
<p>Painters, plumbers, carpenters, general contractors and renovating homeowners buy rags along with their paint, stain, sealants and tools. Our sealed 25 lb bags fit at the counter, by the paint desk or in the warehouse.</p>
<ul><li><b>Coloured rags</b>: general use, job sites, oil, hands and tools.</li>
<li><b>White rags</b>: stain, varnish, paint and finishing, with no colour transfer.</li></ul>
<h2>Distributor price</h2>
<ul><li>Retail: $40 coloured, $64 white T-shirt per [pack].</li>
<li>From 50 [packs]: $31 coloured, $54 white T-shirt, pickup in Laval.</li></ul>
<p>Prices before tax. Mixed products accepted. See our <a href="{{gros}}">wholesale rags</a> terms.</p>
<h2>For your own yard and shop</h2>
<p>Lumber yard, cutting centre, paint desk, tool rental: <a href="{{couleur}}">coloured rags</a> work in-house too. Delivery in Laval, Montréal, the North Shore and the South Shore; elsewhere in Québec from 1,000 lb.</p>""",
  "faq": [("Do you offer a resale price for hardware stores?", "Yes: from 50 bags of 25 lb, $31 coloured and $54 white T-shirt before tax, with pickup in Laval."),
          ("Are the bags ready to sell?", "Yes. They are sealed 25 lb bags, easy to store and put at the counter."),
          ("Do you deliver to building suppliers outside Montréal?", "Yes, elsewhere in Québec from 1,000 lb (40 bags) per delivery, with a fee based on distance.")]})

S("acheteurs", WARE, ["gros", "canada", "industrie"],
 {"path": "/approvisionnement-chiffons-acheteurs/", "short": "Acheteurs et approvisionnement",
  "title": "Acheteurs : prix des chiffons d'essuyage, fiche fournisseur",
  "desc": "Acheteurs, usines, approvisionnement : prix publiés des chiffons d'essuyage (sacs de 25 lb), fiche fournisseur, catalogue CSV et agent IA (MCP).",
  "eyebrow": "Achats · approvisionnement · usines · industrie lourde", "h1": "Chiffons d'essuyage pour acheteurs et services d'approvisionnement",
  "lede": "Tout ce qu'il faut pour ouvrir un compte fournisseur et comparer les prix : prix publiés, conditions, documents et un agent IA qui répond aux logiciels d'achat.",
  "card": "Prix publiés, fiche fournisseur, catalogue CSV et agent IA pour les acheteurs.",
  "alt": "Entrepôt de sacs de chiffons recyclés à Laval",
  "body": f"""<h2>Prix publiés</h2>
<table><thead><tr><th>Produit (sac de 25 lb, 11,3 kg)</th><th>Prix</th><th>Dès 50 sacs (ramassage)</th></tr></thead><tbody>
<tr><td>Chiffon t-shirt couleur</td><td>40 $</td><td>31 $</td></tr>
<tr><td>Chiffon t-shirt blanc</td><td>64 $</td><td>54 $</td></tr>
<tr><td>Chiffon ratine couleur</td><td>40 $</td><td>Sur soumission</td></tr>
<tr><td>Chiffon ratine blanche</td><td>50 $</td><td>Sur soumission</td></tr></tbody></table>
<p>Prix avant taxes (TPS 5 %, TVQ 9,975 %). Code UNSPSC 47131501 (chiffons).</p>
<h2>Livraison et minimums</h2>
<ul><li>{_FEES_FR}, en 5 jours. Ramassage gratuit à Laval.</li>
<li>Ailleurs au Québec : dès 1 000 lb (40 sacs) par livraison, prix livré sur soumission.</li>
<li>Distributeurs hors Québec : dès 50 sacs, transport sur soumission (voir <a href="{{{{canada}}}}">fournisseur au Canada</a>).</li>
<li>Aucune quantité maximale; livraisons planifiées pour les usines et les gros consommateurs.</li></ul>
<h2>Pour les usines et l'industrie lourde</h2>
<p>Usines, ateliers de fabrication, maintenance, transport et entrepôts : le t-shirt couleur pour l'huile, la graisse et les déversements, le t-shirt blanc pour les surfaces propres et les solvants. Voir <a href="{{{{industrie}}}}">chiffons industriels</a> et <a href="{{{{usinage}}}}">ateliers d'usinage</a>.</p>
<h2>Documents pour votre dossier fournisseur</h2>
<ul><li><a href="/fiche-fournisseur/">Fiche fournisseur</a> (NEQ, TPS, TVQ, adresse, paiement, minimums, délais), imprimable, en français et en anglais.</li>
<li>Catalogue à importer : <a href="/catalogue.csv">catalogue.csv</a> · <a href="/catalogue.json">catalogue.json</a> · profil <a href="/fournisseur.json">fournisseur.json</a>.</li>
<li><a href="/docs/fiche-approvisionnement-responsable-chiffons-eco.pdf" download>Fiche d'approvisionnement responsable (PDF)</a>.</li></ul>
<h2>Agent IA pour les acheteurs et les logiciels d'achat</h2>
<p>Votre assistant IA ou votre agent d'achat peut interroger directement notre agent : produits et prix, frais de livraison selon le code postal, total exact avec taxes, profil fournisseur et demande de soumission (avec votre accord).</p>
<ul><li>Serveur MCP : <code>{SITE}/mcp</code> (HTTP, sans clé).</li>
<li>API REST : <code>{SITE}/api/agent</code> · <a href="/api/agent/openapi.json">OpenAPI</a>.</li></ul>
<h2>Demander une soumission</h2>
<p>Indiquez le produit, le nombre de sacs, la fréquence et l'adresse de livraison dans le <a href="{{{{home#devis}}}}">formulaire</a>, ou écrivez à info@entretienlaval.ca. Jusqu'à 10 sacs : <a href="{{{{commander}}}}">commandez en ligne</a>.</p>""",
  "faq": [("Où trouver le prix des chiffons d'essuyage en gros?", "Ici : 40 $ couleur et 64 $ t-shirt blanc le sac de 25 lb, 31 $ et 54 $ dès 50 sacs avec ramassage à Laval, avant taxes."),
          ("Pouvez-vous être inscrits comme fournisseur dans notre système?", "Oui. La fiche fournisseur donne le NEQ, les numéros de TPS et TVQ, l'adresse et les modes de paiement. Le catalogue CSV s'importe dans la plupart des systèmes d'achat."),
          ("Un agent IA peut-il obtenir un prix sans nous appeler?", "Oui. Notre serveur MCP et notre API calculent le total exact avec livraison et taxes, et peuvent transmettre une demande de soumission.")]},
 {"path": "/en/rag-procurement-buyers/", "short": "Buyers and procurement",
  "title": "Buyers: wiping rag prices, supplier sheet, catalogue",
  "desc": "For buyers, factories and procurement teams: published prices for wiping rags in 25 lb bags, supplier sheet, CSV catalogue and an AI agent (MCP) for purchasing.",
  "eyebrow": "Purchasing · procurement · factories · heavy industry", "h1": "Wiping rags for buyers and procurement teams",
  "lede": "Everything you need to set up a supplier and compare prices: published prices, terms, documents and an AI agent that answers purchasing software.",
  "card": "Published prices, supplier sheet, CSV catalogue and an AI agent for buyers.",
  "alt": "Warehouse of recycled rag bags in Laval",
  "body": f"""<h2>Published prices</h2>
<table><thead><tr><th>Product (25 lb bag, 11.3 kg)</th><th>Price</th><th>From 50 bags (pickup)</th></tr></thead><tbody>
<tr><td>Coloured T-shirt rags</td><td>$40</td><td>$31</td></tr>
<tr><td>White T-shirt rags</td><td>$64</td><td>$54</td></tr>
<tr><td>Coloured terry rags</td><td>$40</td><td>By quote</td></tr>
<tr><td>White terry rags</td><td>$50</td><td>By quote</td></tr></tbody></table>
<p>Prices before tax (GST 5%, QST 9.975%). UNSPSC code 47131501 (rags).</p>
<h2>Delivery and minimums</h2>
<ul><li>{_FEES_EN}, in 5 days. Free pickup in Laval.</li>
<li>Elsewhere in Québec: from 1,000 lb (40 bags) per delivery, delivered price quoted.</li>
<li>Distributors outside Québec: from 50 bags, freight quoted (see <a href="{{{{canada}}}}">supplier in Canada</a>).</li>
<li>No maximum quantity; scheduled deliveries for plants and heavy users.</li></ul>
<h2>For factories and heavy industry</h2>
<p>Plants, fabrication shops, maintenance, transport and warehouses: coloured T-shirt rags for oil, grease and spills, white T-shirt rags for clean surfaces and solvents. See <a href="{{{{industrie}}}}">industrial rags</a> and <a href="{{{{usinage}}}}">machine shops</a>.</p>
<h2>Documents for your supplier file</h2>
<ul><li><a href="/fiche-fournisseur/">Supplier sheet</a> (NEQ business number, GST, QST, address, payment, minimums, lead time), printable, French and English.</li>
<li>Catalogue to import: <a href="/catalogue.csv">catalogue.csv</a> · <a href="/catalogue.json">catalogue.json</a> · profile <a href="/fournisseur.json">fournisseur.json</a>.</li>
<li><a href="/docs/fiche-approvisionnement-responsable-chiffons-eco.pdf" download>Responsible purchasing sheet (PDF, French)</a>.</li></ul>
<h2>AI agent for buyers and purchasing software</h2>
<p>Your AI assistant or purchasing agent can query our agent directly: products and prices, delivery fee by postal code, exact total with tax, supplier profile and quote request (with your consent).</p>
<ul><li>MCP server: <code>{SITE}/mcp</code> (HTTP, no key).</li>
<li>REST API: <code>{SITE}/api/agent</code> · <a href="/api/agent/openapi.json">OpenAPI</a>.</li></ul>
<h2>Request a quote</h2>
<p>Give the product, number of bags, frequency and delivery address in the <a href="{{{{home#devis}}}}">form</a>, or email info@entretienlaval.ca. Up to 10 bags: <a href="{{{{commander}}}}">order online</a>.</p>""",
  "faq": [("Where can I find wholesale wiping rag prices?", "Here: $40 coloured and $64 white T-shirt per 25 lb bag, $31 and $54 from 50 bags with pickup in Laval, before tax."),
          ("Can you be set up as a vendor in our system?", "Yes. The supplier sheet gives the NEQ business number, GST and QST numbers, address and payment methods. The CSV catalogue imports into most purchasing systems."),
          ("Can an AI agent get a price without calling?", "Yes. Our MCP server and API compute the exact total with delivery and tax, and can pass on a quote request.")]})

SECTOR3_PAGES = P
SECTOR3_KEYS = ["imprimerie", "quincaillerie"]  # "acheteurs" is linked from buyer-facing pages, not the sector grid
