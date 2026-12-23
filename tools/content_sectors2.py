"""Additional industry pages (same structure as the sector pages in content.py)."""
BAG, BAGS, BALE, SHOP, TEXT = ("sac-chiffons-t-shirt-couleur-25-lb.webp", "sacs-chiffons-couleur-25-lb.webp",
    "balle-compressee-de-chiffons-eco-en-textiles-recyc.webp", "sac-de-chiffons-d-atelier-conditionnes-prets-a-l-u.webp", "textiles-de-coton-recuperes.webp")
P = {}
import content_order as O
_RS = next(z for z in O.CHECKOUT["zones"] if z["id"] == "rive-sud")
_RIVES_FR = f"la Rive-Nord et la Rive-Sud ({O.fee('rive-nord', 'fr')} et {O.fee('rive-sud', 'fr')} par commande, dès {_RS['min_bags']} sacs)"
_RIVES_EN = f"the North Shore and South Shore ({O.fee('rive-nord', 'en')} and {O.fee('rive-sud', 'en')} per order, from {_RS['min_bags']} bags)"

def S(key, img, rel, fr, en):
    P[key] = {"kind": "sector", "img": img, "rel": rel, "fr": fr, "en": en}

S("carrosserie", SHOP, ["peinture", "blancs", "garage"],
 {"path": "/chiffons-carrosserie-debosselage/", "short": "Carrosserie",
  "title": "Chiffons pour carrosserie et débosselage – sacs de 25 lb",
  "desc": "Chiffons recyclés pour ateliers de carrosserie : dégraissage, ponçage, nettoyage de pistolets et d'outils. Blanc ou couleur, dès 40 $ le sac de 25 lb.",
  "eyebrow": "Carrosserie · débosselage · peinture auto", "h1": "Chiffons pour ateliers de carrosserie",
  "lede": "Pour dégraisser, essuyer la poussière de ponçage et nettoyer pistolets et outils, en [packs].",
  "card": "Dégraissage, ponçage, pistolets : le blanc pour les surfaces, la couleur pour le reste.",
  "alt": "Chiffons d'atelier pour carrosserie",
  "body": """<h2>À quoi servent nos chiffons en carrosserie</h2>
<ul><li><b>Dégraissage</b> des panneaux avant l'apprêt, avec votre solvant habituel.</li>
<li><b>Poussière de ponçage</b> et nettoyage des surfaces entre les étapes.</li>
<li><b>Pistolets, godets et outils</b> : nettoyage après chaque couleur.</li>
<li><b>Mains, établis et planchers</b> de l'atelier.</li></ul>
<h2>Blanc ou couleur?</h2>
<p>Sur une surface prête à peindre, prenez le <a href="{{blancs}}">t-shirt blanc</a> (64 $ le [pack]) : il ne laisse pas de teinture sur le panneau. Pour les outils, les pistolets et le plancher, le <a href="{{couleur}}">chiffon couleur</a> à 40 $ suffit.</p>
<p>Juste avant la couche de peinture, la plupart des carrossiers utilisent un chiffon collant (tack cloth) spécialisé. Nos chiffons servent à toutes les autres étapes.</p>
<h2>Solvants et sécurité</h2>
<p>Les chiffons imbibés de diluant ou de solvant doivent aller dans un contenant métallique fermé. Voir le guide <a href="{{guide-huileux}}">chiffons huileux et risque d'incendie</a>.</p>""",
  "faq": [("Vos chiffons laissent-ils des peluches sur la peinture?", "Le t-shirt blanc trié est peu pelucheux et convient au dégraissage. Pour la dernière étape avant la peinture, un chiffon collant spécialisé reste préférable."),
          ("Quel format pour un atelier de carrosserie?", "Beaucoup d'ateliers gardent un mélange : quelques [packs] de blanc pour les surfaces et de la couleur pour les outils et le nettoyage.")]},
 {"path": "/en/auto-body-shop-rags/", "short": "Auto body",
  "title": "Rags for auto body and collision shops – 25 lb bags",
  "desc": "Recycled rags for auto body shops: degreasing, sanding dust, spray gun and tool cleaning. White or coloured, from $40 per 25 lb bag.",
  "eyebrow": "Auto body · collision · refinishing", "h1": "Rags for auto body shops",
  "lede": "For degreasing panels, wiping sanding dust and cleaning spray guns and tools, in [packs].",
  "card": "Degreasing, sanding, spray guns: white for surfaces, coloured for everything else.",
  "alt": "Shop rags for auto body work",
  "body": """<h2>What body shops use our rags for</h2>
<ul><li><b>Degreasing</b> panels before primer, with your usual solvent.</li>
<li><b>Sanding dust</b> and surface cleanup between steps.</li>
<li><b>Spray guns, cups and tools</b>: cleanup after each colour.</li>
<li><b>Hands, benches and floors</b> in the shop.</li></ul>
<h2>White or coloured?</h2>
<p>On a surface that's ready for paint, use <a href="{{blancs}}">white T-shirt rags</a> ($64 per [pack]): they leave no dye on the panel. For tools, guns and floors, <a href="{{couleur}}">coloured rags</a> at $40 are enough.</p>
<p>Right before the paint coat, most painters use a dedicated tack cloth. Our rags cover every other step.</p>
<h2>Solvents and safety</h2>
<p>Rags soaked with thinner or solvent belong in a closed metal container. See the guide <a href="{{guide-huileux}}">oily rags and fire risk</a>.</p>""",
  "faq": [("Do your rags leave lint on paint?", "Sorted white T-shirt rags are low-lint and work well for degreasing. For the last wipe before paint, a dedicated tack cloth is still best."),
          ("What should a body shop order?", "Many shops keep a mix: a few [packs] of white for surfaces and coloured rags for tools and cleanup.")]})

S("esthetique-auto", BAG, ["carrosserie", "blancs", "garage"],
 {"path": "/chiffons-esthetique-automobile-lave-auto/", "short": "Esthétique auto et lave-auto",
  "title": "Chiffons pour esthétique automobile et lave-auto",
  "desc": "Guenilles recyclées pour esthéticiens auto et lave-autos : jantes, pneus, moteur, cadres de portes. Dès 40 $ le sac de 25 lb, livrées au Québec.",
  "eyebrow": "Esthétique automobile · lave-auto", "h1": "Chiffons pour l'esthétique automobile et les lave-autos",
  "lede": "Pour les jantes, les pneus, le compartiment moteur et les cadres de portes, en [packs]. Vos microfibres restent pour la peinture.",
  "card": "Jantes, pneus, moteur, cadres de portes : gardez vos microfibres pour la peinture.",
  "alt": "Sac de chiffons recyclés pour esthétique automobile",
  "body": """<h2>Où un chiffon recyclé fait mieux qu'une microfibre</h2>
<p>Les microfibres coûtent cher et s'abîment vite sur les surfaces sales. Pour les tâches salissantes, un chiffon recyclé fait le travail et se jette sans regret :</p>
<ul><li>Jantes, pneus et passages de roues.</li>
<li>Compartiment moteur, graisse et huile.</li>
<li>Cadres de portes, seuils et coffre.</li>
<li>Nettoyage des seaux, des outils et de l'aire de lavage.</li></ul>
<h2>Et sur la peinture?</h2>
<p>Pour le séchage et le polissage de la peinture, la plupart des esthéticiens préfèrent la microfibre. Si vous utilisez du coton, prenez le <a href="{{blancs}}">t-shirt blanc</a>, sans transfert de couleur.</p>
<h2>Quel produit choisir</h2>
<p>Le <a href="{{couleur}}">t-shirt couleur</a> (40 $ le [pack]) convient aux jantes, au moteur, aux intérieurs et aux plastiques. Ratine : 40 $ en couleur, 50 $ en blanc.</p>""",
  "faq": [("Les chiffons recyclés peuvent-ils rayer la peinture?", "Tout chiffon peut rayer s'il traîne de la saleté. Sur la peinture, utilisez un chiffon propre et doux comme le t-shirt blanc, ou une microfibre."),
          ("Peut-on laver les chiffons d'un lave-auto?", "Oui, s'ils ne sont pas imbibés de solvant. Lavez-les à part, sans assouplissant, qui réduit l'absorption.")]},
 {"path": "/en/car-detailing-car-wash-rags/", "short": "Car detailing and car wash",
  "title": "Rags for car detailing and car washes – 25 lb bags",
  "desc": "Recycled rags for detailers and car washes: wheels, tires, engine bays, door jambs. From $40 per 25 lb bag, delivered in Québec.",
  "eyebrow": "Car detailing · car wash", "h1": "Rags for car detailing and car washes",
  "lede": "For wheels, tires, engine bays and door jambs, in [packs]. Save your microfibers for the paint.",
  "card": "Wheels, tires, engine bays, door jambs: save your microfibers for the paint.",
  "alt": "Bag of recycled rags for car detailing",
  "body": """<h2>Where a recycled rag beats a microfiber</h2>
<p>Microfibers are expensive and get ruined quickly on dirty surfaces. For the messy jobs, a recycled rag does the work and you can toss it without regret:</p>
<ul><li>Wheels, tires and wheel wells.</li>
<li>Engine bays, grease and oil.</li>
<li>Door jambs, sills and trunks.</li>
<li>Cleaning buckets, tools and the wash bay.</li></ul>
<h2>What about the paint?</h2>
<p>For drying and polishing paint, most detailers prefer microfiber. If you use cotton, choose <a href="{{blancs}}">white T-shirt rags</a>, with no colour transfer.</p>
<h2>Which product to choose</h2>
<p><a href="{{couleur}}">Coloured T-shirt rags</a> ($40 per [pack]) suit wheels, engines, interiors and plastics. Terry: $40 coloured, $50 white.</p>""",
  "faq": [("Can recycled rags scratch paint?", "Any cloth can scratch if it drags dirt. On paint, use a clean, soft rag like white T-shirt, or a microfiber."),
          ("Can car wash rags be laundered?", "Yes, if they aren't soaked with solvent. Wash them separately and skip fabric softener, which reduces absorbency.")]})

S("ebenisterie", SHOP, ["guide-huileux", "peinture", "blancs"],
 {"path": "/chiffons-ebenisterie-menuiserie/", "short": "Ébénisterie et menuiserie",
  "title": "Chiffons pour ébénisterie, teinture et huile de finition",
  "desc": "Chiffons de coton recyclé pour ébénistes et menuisiers : teinture, huile de lin, vernis, essuyage. T-shirt blanc sans transfert, dès 40 $ le sac de 25 lb.",
  "eyebrow": "Ébénisterie · menuiserie · finition du bois", "h1": "Chiffons pour l'ébénisterie et la finition du bois",
  "lede": "Pour appliquer et essuyer teintures, huiles et vernis, en [packs]. Le t-shirt blanc ne laisse pas de couleur sur le bois.",
  "card": "Teinture, huile de lin, vernis : le t-shirt blanc, sans transfert de couleur.",
  "alt": "Chiffons d'atelier pour la finition du bois",
  "body": """<h2>Le bon chiffon pour la finition</h2>
<p>Pour appliquer une teinture ou une huile, et pour essuyer l'excédent, il faut un coton doux qui ne déteint pas. Le <a href="{{blancs}}">t-shirt blanc</a> (64 $ le [pack]) est fait pour ça. Pour le nettoyage de l'atelier et des outils, le <a href="{{couleur}}">chiffon couleur</a> à 40 $ suffit.</p>
<h2>Attention : huile de lin et combustion spontanée</h2>
<p>Les chiffons imbibés d'huile de lin, d'huile de tung ou de teinture à l'huile peuvent <b>s'enflammer tout seuls</b> en séchant en tas. Étalez-les à plat pour sécher, à l'extérieur, ou mettez-les dans un contenant métallique fermé rempli d'eau. Tout est expliqué dans le guide <a href="{{guide-huileux}}">chiffons huileux et risque d'incendie</a>.</p>
<h2>Pour quels ateliers</h2>
<p>Ébénistes, fabricants d'armoires et de meubles, menuisiers, restaurateurs de meubles et entrepreneurs en planchers de bois.</p>""",
  "faq": [("Quel chiffon pour appliquer une teinture?", "Le t-shirt blanc : doux, absorbant, et sans transfert de couleur sur le bois."),
          ("Peut-on jeter un chiffon taché d'huile de lin à la poubelle?", "Pas tel quel : il peut s'enflammer. Faites-le sécher à plat à l'extérieur ou mettez-le dans un contenant métallique fermé avec de l'eau, puis suivez les consignes de votre municipalité.")]},
 {"path": "/en/woodworking-cabinetmaking-rags/", "short": "Woodworking and cabinetmaking",
  "title": "Rags for woodworking, staining and oil finishes",
  "desc": "Recycled cotton rags for woodworkers and cabinetmakers: stain, linseed oil, varnish, wiping. White T-shirt with no colour transfer, from $40 per 25 lb bag.",
  "eyebrow": "Woodworking · cabinetmaking · wood finishing", "h1": "Rags for woodworking and wood finishing",
  "lede": "For applying and wiping stains, oils and varnishes, in [packs]. White T-shirt rags leave no colour on the wood.",
  "card": "Stain, linseed oil, varnish: white T-shirt rags with no colour transfer.",
  "alt": "Shop rags for wood finishing",
  "body": """<h2>The right rag for finishing</h2>
<p>To apply stain or oil and wipe off the excess, you need soft cotton that won't bleed. <a href="{{blancs}}">White T-shirt rags</a> ($64 per [pack]) are made for it. For shop and tool cleanup, <a href="{{couleur}}">coloured rags</a> at $40 are enough.</p>
<h2>Warning: linseed oil and spontaneous combustion</h2>
<p>Rags soaked with linseed oil, tung oil or oil-based stain can <b>catch fire on their own</b> when they dry in a pile. Lay them flat to dry outdoors, or put them in a closed metal container filled with water. The full explanation is in the guide <a href="{{guide-huileux}}">oily rags and fire risk</a>.</p>
<h2>Which shops</h2>
<p>Cabinetmakers, furniture and kitchen cabinet makers, carpenters, furniture restorers and hardwood floor contractors.</p>""",
  "faq": [("Which rag should I use to apply stain?", "White T-shirt rags: soft, absorbent and no colour transfer onto the wood."),
          ("Can I throw a linseed-oil rag in the trash?", "Not as is: it can ignite. Dry it flat outdoors or put it in a closed metal container with water, then follow your municipality's rules.")]})

S("plomberie-cvac", BALE, ["construction", "couleur", "usinage"],
 {"path": "/chiffons-plomberie-cvac/", "short": "Plomberie et CVAC",
  "title": "Chiffons pour plombiers et techniciens CVAC – 25 lb",
  "desc": "Guenilles recyclées pour plomberie, chauffage, ventilation et climatisation : joints, huile de filetage, purges, fuites. Dès 40 $ le sac de 25 lb.",
  "eyebrow": "Plomberie · chauffage · ventilation · climatisation", "h1": "Chiffons pour la plomberie et le CVAC",
  "lede": "Pour essuyer les joints, l'huile de filetage, les purges et les fuites, en [packs]. Un sac par camion, et on n'en manque plus.",
  "card": "Joints, huile de filetage, purges et fuites : un sac par camion.",
  "alt": "Chiffons recyclés compressés pour plombiers",
  "body": """<h2>Les usages au quotidien</h2>
<ul><li>Essuyer les tuyaux et raccords avant le collage ou la soudure.</li>
<li>Huile de coupe et de filetage.</li>
<li>Purges de radiateurs, de chauffe-eau et de systèmes de chauffage.</li>
<li>Petites fuites, condensat et protection des planchers chez le client.</li></ul>
<h2>Quel chiffon choisir</h2>
<p>Le <a href="{{couleur}}">t-shirt couleur</a> (40 $ le [pack]) absorbe bien l'eau des purges et des fuites, et sert pour les mains et les raccords. Ratine : 40 $ en couleur, 50 $ en blanc.</p>
<h2>Pour les flottes de camions</h2>
<p>Une entreprise avec plusieurs camions peut commander en volume et répartir les sacs. Voir les <a href="{{gros}}">prix en gros</a> et la <a href="{{livraison}}">livraison</a>.</p>""",
  "faq": [("Quel chiffon pour absorber l'eau d'une purge?", "Le t-shirt couleur : prenez-en quelques morceaux de plus pour une grosse purge. Ratine : 40 $ en couleur, 50 $ en blanc."),
          ("Livrez-vous à notre entrepôt pour toute la flotte?", "Oui, nous livrons à l'adresse de votre entreprise. Les frais dépendent de l'emplacement et de la quantité.")]},
 {"path": "/en/plumbing-hvac-rags/", "short": "Plumbing and HVAC",
  "title": "Rags for plumbers and HVAC technicians – 25 lb bags",
  "desc": "Recycled rags for plumbing, heating, ventilation and air conditioning: joints, threading oil, bleeding, leaks. From $40 per 25 lb bag.",
  "eyebrow": "Plumbing · heating · ventilation · A/C", "h1": "Rags for plumbing and HVAC",
  "lede": "For wiping joints, threading oil, bleeding systems and leaks, in [packs]. One bag per truck and you never run out.",
  "card": "Joints, threading oil, bleeding and leaks: one bag per truck.",
  "alt": "Compressed recycled rags for plumbers",
  "body": """<h2>Everyday uses</h2>
<ul><li>Wiping pipes and fittings before gluing or soldering.</li>
<li>Cutting and threading oil.</li>
<li>Bleeding radiators, water heaters and heating systems.</li>
<li>Small leaks, condensate and protecting customers' floors.</li></ul>
<h2>Which rag to choose</h2>
<p><a href="{{couleur}}">Coloured T-shirt rags</a> ($40 per [pack]) soak up water from bleeding and leaks, and work for hands and fittings. Terry: $40 coloured, $50 white.</p>
<h2>For truck fleets</h2>
<p>A company with several trucks can order in volume and split the bags. See <a href="{{gros}}">wholesale pricing</a> and <a href="{{livraison}}">delivery</a>.</p>""",
  "faq": [("Which rag soaks up water from bleeding a system?", "Coloured T-shirt rags: use a few extra pieces for a big bleed. Terry: $40 coloured, $50 white."),
          ("Do you deliver to our shop for the whole fleet?", "Yes, we deliver to your business address. Fees depend on location and quantity.")]})

S("marine", BAGS, ["garage", "couleur", "guide-ranger"],
 {"path": "/chiffons-marinas-bateaux/", "short": "Marinas et bateaux",
  "title": "Chiffons pour marinas, bateaux et mécanique marine",
  "desc": "Chiffons recyclés pour marinas et mécanique marine : moteurs hors-bord, huile, carburant, entretien de coques et de ponts. Dès 40 $ le sac de 25 lb.",
  "eyebrow": "Marinas · mécanique marine · plaisance", "h1": "Chiffons pour marinas et bateaux",
  "lede": "Pour l'entretien des moteurs, l'huile, le carburant et le nettoyage des coques et des ponts, en [packs].",
  "card": "Moteurs, huile, carburant, coques : pour la saison et l'hivernage.",
  "alt": "Sacs de chiffons recyclés pour marinas",
  "body": """<h2>De la mise à l'eau à l'hivernage</h2>
<p>Une marina utilise beaucoup de chiffons au printemps et à l'automne : vidanges d'huile, entretien des moteurs hors-bord et intérieurs, carburant renversé, nettoyage des coques, des ponts et des cales.</p>
<h2>Quel chiffon choisir</h2>
<p>Le <a href="{{couleur}}">t-shirt couleur</a> (40 $ le [pack]) pour l'huile, le carburant et l'eau (ratine : 40 $ en couleur, 50 $ en blanc). Le <a href="{{blancs}}">t-shirt blanc</a> (64 $) pour le gelcoat, le vernis et les surfaces de finition.</p>
<h2>Protéger l'eau</h2>
<p>Ne jetez jamais un chiffon souillé à l'eau ni dans une poubelle ouverte au quai. Gardez les chiffons imbibés de carburant ou d'huile dans un contenant métallique fermé, puis apportez-les à un point de collecte approprié. Voir le guide <a href="{{guide-ranger}}">ranger, laver et jeter ses chiffons</a>.</p>""",
  "faq": [("Pouvez-vous livrer avant la saison?", "Oui. Commandez au moins une semaine d'avance : la commande est payée d'avance et livrée dans les 5 jours suivant le paiement."),
          ("Quel chiffon pour le gelcoat?", "Le t-shirt blanc, doux et sans transfert de couleur.")]},
 {"path": "/en/marina-boat-rags/", "short": "Marinas and boats",
  "title": "Rags for marinas, boats and marine mechanics",
  "desc": "Recycled rags for marinas and marine mechanics: outboard motors, oil, fuel, hull and deck cleaning. From $40 per 25 lb bag.",
  "eyebrow": "Marinas · marine mechanics · boating", "h1": "Rags for marinas and boats",
  "lede": "For engine maintenance, oil, fuel and hull and deck cleaning, in [packs].",
  "card": "Engines, oil, fuel, hulls: for launch season and winterizing.",
  "alt": "Bags of recycled rags for marinas",
  "body": """<h2>From launch to winterizing</h2>
<p>A marina goes through a lot of rags in spring and fall: oil changes, outboard and inboard motor maintenance, fuel spills, and cleaning hulls, decks and bilges.</p>
<h2>Which rag to choose</h2>
<p><a href="{{couleur}}">Coloured T-shirt rags</a> ($40 per [pack]) for oil, fuel and water (terry: $40 coloured, $50 white). <a href="{{blancs}}">White T-shirt rags</a> ($64) for gelcoat, varnish and finish surfaces.</p>
<h2>Protect the water</h2>
<p>Never throw a dirty rag in the water or in an open bin on the dock. Keep fuel- or oil-soaked rags in a closed metal container, then take them to a proper collection point. See the guide <a href="{{guide-ranger}}">storing, washing and disposing of rags</a>.</p>""",
  "faq": [("Can you deliver before the season starts?", "Yes. Order at least a week ahead: orders are paid upfront and delivered within 5 days of payment."),
          ("Which rag for gelcoat?", "White T-shirt rags: soft, with no colour transfer.")]})

S("agriculture", BALE, ["garage", "gros", "ville-rive-nord"],
 {"path": "/chiffons-fermes-machinerie-agricole/", "short": "Fermes et machinerie agricole",
  "title": "Chiffons pour fermes et machinerie agricole – en gros",
  "desc": "Guenilles recyclées pour fermes et concessionnaires de machinerie agricole : graissage, huile hydraulique, entretien des tracteurs. Dès 40 $ le sac de 25 lb.",
  "eyebrow": "Fermes · machinerie agricole", "h1": "Chiffons pour les fermes et la machinerie agricole",
  "lede": "Pour le graissage, l'huile hydraulique et l'entretien des tracteurs et de l'équipement, en [packs].",
  "card": "Graissage, huile hydraulique, tracteurs : en volume pour la saison.",
  "alt": "Chiffons compressés pour fermes",
  "body": """<h2>L'entretien de l'équipement</h2>
<p>Graissage des points de pivot, vidanges, huile hydraulique, nettoyage des filtres et des moteurs : la machinerie agricole demande beaucoup de chiffons, surtout avant les semences et les récoltes.</p>
<h2>Quel chiffon choisir</h2>
<p>Le <a href="{{couleur}}">t-shirt couleur</a> (40 $ le [pack]) est le plus économique pour l'huile et la graisse (ratine : 40 $ en couleur, 50 $ en blanc). Commandez en volume avant la saison : voir les <a href="{{gros}}">prix en gros</a>.</p>
<h2>Livraison en région</h2>
<p>Nous livrons Laval, Montréal, """ + _RIVES_FR + """, et ailleurs au Québec à partir de 1 000 lb (40 sacs). Les fermes voisines peuvent regrouper une commande à une même adresse. Voir les <a href="{{livraison}}">conditions de livraison</a>.</p>""",
  "faq": [("Livrez-vous à la ferme?", "Oui, à partir de 1 000 lb par livraison hors Laval, Montréal, Rive-Sud et Rive-Nord. Les frais dépendent de la distance."),
          ("Peut-on utiliser ces chiffons pour les animaux ou les aliments?", "Non. Nos chiffons sont faits pour l'essuyage de la machinerie, des outils et des surfaces.")]},
 {"path": "/en/farm-machinery-rags/", "short": "Farms and farm machinery",
  "title": "Rags for farms and farm machinery – bulk 25 lb bags",
  "desc": "Recycled rags for farms and farm equipment dealers: greasing, hydraulic oil, tractor maintenance. From $40 per 25 lb bag.",
  "eyebrow": "Farms · farm machinery", "h1": "Rags for farms and farm machinery",
  "lede": "For greasing, hydraulic oil and tractor and equipment maintenance, in [packs].",
  "card": "Greasing, hydraulic oil, tractors: in volume for the season.",
  "alt": "Compressed rags for farms",
  "body": """<h2>Equipment maintenance</h2>
<p>Greasing pivot points, oil changes, hydraulic oil, cleaning filters and engines: farm machinery uses a lot of rags, especially before planting and harvest.</p>
<h2>Which rag to choose</h2>
<p><a href="{{couleur}}">Coloured T-shirt rags</a> ($40 per [pack]) are the most economical for oil and grease (terry: $40 coloured, $50 white). Order in volume before the season: see <a href="{{gros}}">wholesale pricing</a>.</p>
<h2>Delivery to rural areas</h2>
<p>We deliver to Laval, Montréal, """ + _RIVES_EN + """, and elsewhere in Québec from 1,000 lb (40 bags). Neighbouring farms can combine an order to a single address. See the <a href="{{livraison}}">delivery terms</a>.</p>""",
  "faq": [("Do you deliver to farms?", "Yes, from 1,000 lb per delivery outside Laval, Montréal, the South Shore and the North Shore. Fees depend on distance."),
          ("Can these rags be used for animals or food?", "No. Our rags are made for wiping machinery, tools and surfaces.")]})

S("usinage", BAG, ["soudure", "guide-metal", "industrie"],
 {"path": "/chiffons-usinage-atelier-machinerie/", "short": "Usinage et ateliers",
  "title": "Chiffons pour ateliers d'usinage et de fabrication",
  "desc": "Chiffons recyclés pour ateliers d'usinage, soudure et fabrication métallique : huile de coupe, refroidissement, entretien des machines. Dès 40 $ le sac.",
  "eyebrow": "Usinage · soudure · fabrication métallique", "h1": "Chiffons pour l'usinage et la fabrication",
  "lede": "Pour l'huile de coupe, le liquide de refroidissement et l'entretien des machines-outils, en [packs].",
  "card": "Huile de coupe, liquide de refroidissement, machines-outils.",
  "alt": "Sac de chiffons pour atelier d'usinage",
  "body": """<h2>Dans un atelier d'usinage</h2>
<ul><li>Essuyer les pièces après l'usinage, avant la mesure ou l'inspection.</li>
<li>Huile de coupe et liquide de refroidissement autour des tours et des centres d'usinage.</li>
<li>Entretien des glissières, des étaux et des outils.</li>
<li>Mains, établis et planchers.</li></ul>
<h2>Quel chiffon choisir</h2>
<p>Le <a href="{{couleur}}">t-shirt couleur</a> (40 $ le [pack]) absorbe l'huile et reste souple pour les pièces. Ratine : 40 $ en couleur, 50 $ en blanc. Pour essuyer les pièces finies avant la mesure, le <a href="{{blancs}}">t-shirt blanc</a> (64 $) ne laisse pas de teinture. Pour comparer, voir le guide <a href="{{guide-ratine}}">ratine ou t-shirt</a>.</p>
<h2>Attention aux copeaux</h2>
<p>Un chiffon qui a servi près d'une machine peut contenir des copeaux de métal coupants. Ne l'utilisez pas ensuite sur les mains ou une surface délicate.</p>""",
  "faq": [("Combien de sacs par mois pour un atelier?", "Cela dépend du nombre de postes et du type de travail. Notre <a href=\"{{calculateur}}\">calculateur</a> vous aide à estimer votre budget à partir de votre consommation."),
          ("Livrez-vous les zones industrielles?", "Oui, à l'adresse de votre entreprise. Hors Laval, Montréal, Rive-Sud et Rive-Nord, le minimum est de 1 000 lb par livraison.")]},
 {"path": "/en/machine-shop-rags/", "short": "Machine shops and fabrication",
  "title": "Rags for machine shops and metal fabrication",
  "desc": "Recycled rags for machine shops, welding and metal fabrication: cutting oil, coolant, machine maintenance. From $40 per 25 lb bag.",
  "eyebrow": "Machining · welding · metal fabrication", "h1": "Rags for machine shops and fabrication",
  "lede": "For cutting oil, coolant and machine tool maintenance, in [packs].",
  "card": "Cutting oil, coolant, machine tools.",
  "alt": "Bag of rags for a machine shop",
  "body": """<h2>In a machine shop</h2>
<ul><li>Wiping parts after machining, before measuring or inspection.</li>
<li>Cutting oil and coolant around lathes and machining centers.</li>
<li>Maintaining ways, vises and tools.</li>
<li>Hands, benches and floors.</li></ul>
<h2>Which rag to choose</h2>
<p><a href="{{couleur}}">Coloured T-shirt rags</a> ($40 per [pack]) absorb oil and stay soft for parts. Terry: $40 coloured, $50 white. For wiping finished parts before measuring, <a href="{{blancs}}">white T-shirt</a> ($64) leaves no dye. To compare, see the guide <a href="{{guide-ratine}}">terry vs T-shirt</a>.</p>
<h2>Watch out for chips</h2>
<p>A rag used near a machine can hold sharp metal chips. Don't reuse it on hands or a delicate surface.</p>""",
  "faq": [("How many bags per month for a shop?", "It depends on the number of stations and the type of work. Our <a href=\"{{calculateur}}\">calculator</a> helps you estimate your budget from your usage."),
          ("Do you deliver to industrial parks?", "Yes, to your business address. Outside Laval, Montréal, the South Shore and the North Shore, the minimum is 1,000 lb per delivery.")]})

S("soudure", SHOP, ["usinage", "blancs", "guide-metal"],
 {"path": "/chiffons-soudure-fabrication-metallique/", "short": "Soudure et fabrication métallique",
  "title": "Chiffons pour soudure et fabrication métallique – Laval",
  "desc": "Chiffons recyclés pour la soudure et la fabrication métallique : dégraissage avant soudure, meulage, préparation avant peinture. Dès 40 $ le sac de 25 lb.",
  "eyebrow": "Soudure · fabrication métallique · structures d'acier", "h1": "Chiffons pour la soudure et la fabrication métallique",
  "lede": "Pour dégraisser l'acier avant la soudure, essuyer la poussière de meulage et préparer les pièces avant la peinture, en [packs].",
  "card": "Dégraissage avant soudure, meulage, préparation avant peinture.",
  "alt": "Sac de chiffons d'atelier pour soudure et fabrication métallique",
  "body": """<h2>Où nos chiffons servent dans un atelier de métal</h2>
<ul><li><b>Avant la soudure</b> : essuyer l'huile, la graisse et la saleté de l'acier, avec votre solvant habituel.</li>
<li><b>Après le meulage et le perçage</b> : enlever la poussière et l'huile de coupe des pièces.</li>
<li><b>Avant la peinture ou le revêtement</b> : dernier essuyage des surfaces.</li>
<li><b>Entretien</b> : postes de soudure, scies, plieuses, perceuses, mains et établis.</li></ul>
<h2>Quel chiffon choisir</h2>
<table><thead><tr><th>Usage</th><th>Chiffon conseillé</th></tr></thead><tbody>
<tr><td>Huile, graisse, nettoyage courant</td><td><a href="{{couleur}}">T-shirt couleur</a>, 40 $</td></tr>
<tr><td>Dégraissage avant soudure ou peinture, pièces finies</td><td><a href="{{blancs}}">T-shirt blanc</a>, 64 $ : pas de transfert de teinture</td></tr>
<tr><td>Déversements d'huile ou de liquide de refroidissement</td><td>T-shirt couleur, 40 $ (ratine : 40 $ en couleur, 50 $ en blanc)</td></tr></tbody></table>
<p>Nos chiffons sont sans boutons, fermetures éclair ni pièces de métal, pour ne pas rayer les pièces.</p>
<h2>Sécurité près des étincelles</h2>
<p>Gardez les chiffons, propres ou souillés, loin de la zone de soudure et de meulage. Les chiffons imbibés de solvant ou d'huile vont dans un contenant métallique fermé. Voir le guide <a href="{{guide-huileux}}">chiffons huileux et risque d'incendie</a>.</p>""",
  "faq": [("Où acheter des chiffons pour un atelier de soudure à Laval ou Montréal?", "Chez Chiffons ÉCO (Entretien Laval), 1355 boul. Le Corbusier, Laval : [pack] de 25 lb à 40 $ en couleur ou 64 $ en t-shirt blanc, avant taxes. Ramassage à Laval, livraison à Laval (dès 15 $, dès 4 [packs]) et à Montréal (dès 18 $, dès 4 [packs])."),
          ("Quel chiffon pour dégraisser l'acier avant la soudure?", "Le t-shirt blanc : mince, il laisse peu de peluches et ne transfère pas de teinture sur la pièce. Utilisez-le avec votre solvant habituel."),
          ("Avez-vous un prix pour les gros ateliers?", "Oui : 31 $ en couleur et 54 $ en t-shirt blanc à partir de 50 [packs], avant taxes. Voir <a href=\"{{gros}}\">guenilles en gros</a>.")]},
 {"path": "/en/welding-metal-fabrication-rags/", "short": "Welding and metal fabrication",
  "title": "Rags for welding and metal fabrication shops – Laval",
  "desc": "Recycled rags for welding and metal fabrication shops: degreasing before welding, grinding, prep before painting. From $40 per 25 lb bag.",
  "eyebrow": "Welding · metal fabrication · structural steel", "h1": "Rags for welding and metal fabrication",
  "lede": "For degreasing steel before welding, wiping grinding dust and preparing parts before painting, in [packs].",
  "card": "Degreasing before welding, grinding, prep before painting.",
  "alt": "Bag of shop rags for welding and metal fabrication",
  "body": """<h2>Where our rags are used in a metal shop</h2>
<ul><li><b>Before welding</b>: wiping oil, grease and dirt off the steel, with your usual solvent.</li>
<li><b>After grinding and drilling</b>: removing dust and cutting oil from parts.</li>
<li><b>Before painting or coating</b>: the final wipe of the surfaces.</li>
<li><b>Maintenance</b>: welding stations, saws, press brakes, drills, hands and benches.</li></ul>
<h2>Which rag to choose</h2>
<table><thead><tr><th>Use</th><th>Recommended rag</th></tr></thead><tbody>
<tr><td>Oil, grease, everyday cleaning</td><td><a href="{{couleur}}">Coloured T-shirt</a>, $40</td></tr>
<tr><td>Degreasing before welding or painting, finished parts</td><td><a href="{{blancs}}">White T-shirt</a>, $64: no dye transfer</td></tr>
<tr><td>Oil or coolant spills</td><td>Coloured T-shirt, $40 (terry: $40 coloured, $50 white)</td></tr></tbody></table>
<p>Our rags have no buttons, zippers or metal parts, so they don't scratch parts.</p>
<h2>Safety near sparks</h2>
<p>Keep rags, clean or dirty, away from the welding and grinding area. Rags soaked with solvent or oil go in a closed metal container. See the guide <a href="{{guide-huileux}}">oily rags and fire risk</a>.</p>""",
  "faq": [("Where can I buy rags for a welding shop in Laval or Montréal?", "From Chiffons ÉCO (Entretien Laval), 1355 boul. Le Corbusier, Laval: 25 lb [pack] at $40 coloured or $64 white T-shirt, before tax. Pickup in Laval, delivery in Laval (from $15, from 4 [packs]) and Montréal (from $18, from 4 [packs])."),
          ("Which rag should I use to degrease steel before welding?", "White T-shirt: it's thin, leaves little lint and doesn't transfer dye to the part. Use it with your usual solvent."),
          ("Do you have pricing for large shops?", "Yes: $31 coloured and $54 white T-shirt from 50 [packs], before tax. See <a href=\"{{gros}}\">wholesale rags</a>.")]})

S("municipal", BAGS, ["entretien", "garage", "gros"],
 {"path": "/chiffons-municipalites-ecoles/", "short": "Municipalités et écoles",
  "title": "Chiffons pour municipalités, écoles et travaux publics",
  "desc": "Chiffons recyclés pour garages municipaux, travaux publics, arénas, écoles et institutions. Facture avec TPS et TVQ, dès 40 $ le sac de 25 lb.",
  "eyebrow": "Municipalités · travaux publics · écoles · institutions", "h1": "Chiffons pour municipalités, écoles et institutions",
  "lede": "Pour les garages municipaux, les travaux publics, les arénas et l'entretien des écoles, en [packs].",
  "card": "Garages municipaux, arénas, conciergerie des écoles et institutions.",
  "alt": "Sacs de chiffons recyclés pour institutions",
  "body": """<h2>Où nos chiffons servent</h2>
<ul><li><b>Garages municipaux et travaux publics</b> : entretien des camions, de la machinerie et des équipements de déneigement.</li>
<li><b>Arénas et centres sportifs</b> : entretien des machines et des installations.</li>
<li><b>Écoles et institutions</b> : conciergerie et entretien des bâtiments.</li></ul>
<h2>Un choix qui réduit les déchets</h2>
<p>Nos chiffons sont faits de textiles récupérés qui auraient fini à l'enfouissement. Un argument concret pour vos objectifs de réduction des déchets. Voir aussi le guide <a href="{{guide-papier}}">chiffons recyclés ou papier</a>.</p>
<h2>Achat et facturation</h2>
<p>Nous fournissons une facture avec nos numéros de TPS et de TVQ. Les prix sont avant taxes. La commande est payée d'avance et livrée dans les 5 jours suivant le paiement. Demandez une <a href="{{home#devis}}">soumission</a> pour votre service.</p>""",
  "faq": [("Pouvez-vous fournir une soumission pour notre service d'achats?", "Oui. Demandez-la en ligne ou par courriel à info@entretienlaval.ca, avec la quantité et l'adresse de livraison."),
          ("Livrez-vous plusieurs bâtiments?", "Nous livrons à l'adresse indiquée dans la soumission. Pour plusieurs adresses, précisez-les dans votre demande.")]},
 {"path": "/en/municipal-school-maintenance-rags/", "short": "Municipalities and schools",
  "title": "Rags for municipalities, schools and public works",
  "desc": "Recycled rags for municipal garages, public works, arenas, schools and institutions. Invoice with GST and QST, from $40 per 25 lb bag.",
  "eyebrow": "Municipalities · public works · schools · institutions", "h1": "Rags for municipalities, schools and institutions",
  "lede": "For municipal garages, public works, arenas and school maintenance, in [packs].",
  "card": "Municipal garages, arenas, school and institutional custodial work.",
  "alt": "Bags of recycled rags for institutions",
  "body": """<h2>Where our rags are used</h2>
<ul><li><b>Municipal garages and public works</b>: trucks, machinery and snow-removal equipment.</li>
<li><b>Arenas and sports centers</b>: machine and facility maintenance.</li>
<li><b>Schools and institutions</b>: custodial and building maintenance.</li></ul>
<h2>A choice that cuts waste</h2>
<p>Our rags are made from reclaimed textiles that would otherwise go to landfill: a concrete point for your waste-reduction goals. See also the guide <a href="{{guide-papier}}">recycled rags vs paper</a>.</p>
<h2>Purchasing and invoicing</h2>
<p>We provide an invoice with our GST and QST numbers. Prices are before tax. Orders are paid upfront and delivered within 5 days of payment. Request a <a href="{{home#devis}}">quote</a> for your department.</p>""",
  "faq": [("Can you provide a quote for our purchasing department?", "Yes. Request it online or by email at info@entretienlaval.ca, with the quantity and delivery address."),
          ("Do you deliver to several buildings?", "We deliver to the address in the quote. For several addresses, list them in your request.")]})

S("camions", BALE, ["garage", "gros", "guide-huileux"],
 {"path": "/chiffons-camions-lourds-transport/", "short": "Camions lourds et transport",
  "title": "Chiffons pour garages de camions lourds et transporteurs",
  "desc": "Guenilles recyclées pour garages de poids lourds, transporteurs et ateliers de remorques : huile, graisse, diesel. Dès 40 $ le sac de 25 lb.",
  "eyebrow": "Poids lourds · transport · remorques", "h1": "Chiffons pour camions lourds et entreprises de transport",
  "lede": "Pour l'huile, la graisse, le diesel et l'entretien de la flotte, en [packs].",
  "card": "Huile, graisse et diesel : le t-shirt couleur fait le travail (ratine : 40 $ en couleur, 50 $ en blanc).",
  "alt": "Sacs de chiffons recyclés pour garage de camions",
  "body": """<h2>À quoi servent nos chiffons dans un garage de camions</h2>
<ul><li><b>Vidanges et graissage</b> : moteurs, différentiels, sellettes et points de graissage.</li>
<li><b>Diesel et liquides</b> : petits déversements, bouchons et raccords.</li>
<li><b>Inspection et entretien</b> : essuyer les pièces avant de les vérifier.</li>
<li><b>Remorques et équipement</b> : freins, essieux et mécanismes.</li></ul>
<h2>Quel produit choisir</h2>
<p>Le <a href="{{couleur}}">t-shirt couleur</a> (40 $ le [pack]) absorbe l'huile et la graisse et convient au nettoyage courant. Ratine : 40 $ en couleur, 50 $ en blanc. Une flotte use beaucoup de chiffons : voir nos prix pour les <a href="{{gros}}">commandes en gros</a>.</p>
<h2>Sécurité</h2>
<p>Les chiffons imbibés d'huile vont dans un contenant métallique fermé. Voir le guide <a href="{{guide-huileux}}">chiffons huileux et risque d'incendie</a>.</p>""",
  "faq": [("Quel chiffon pour un garage de poids lourds?", "Le t-shirt couleur à 40 $ le sac de 25 lb, pour l'huile, la graisse et le nettoyage courant. Ratine : 40 $ en couleur, 50 $ en blanc."),
          ("Livrez-vous les transporteurs hors de Montréal?", "Oui. Nous livrons au Grand Montréal, et partout au Québec à partir de 1 000 lb (40 sacs).")]},
 {"path": "/en/truck-fleet-rags/", "short": "Heavy trucks and fleets",
  "title": "Rags for heavy truck garages and trucking fleets",
  "desc": "Recycled shop rags for heavy truck garages, trucking fleets and trailer shops: oil, grease, diesel. From $40 per 25 lb bag.",
  "eyebrow": "Heavy trucks · fleets · trailers", "h1": "Rags for heavy trucks and trucking companies",
  "lede": "For oil, grease, diesel and fleet maintenance, in [packs].",
  "card": "Oil, grease and diesel: coloured T-shirt rags do the job (terry: $40 coloured, $50 white).",
  "alt": "Bags of recycled rags for a truck garage",
  "body": """<h2>What truck garages use our rags for</h2>
<ul><li><b>Oil changes and greasing</b>: engines, differentials, fifth wheels and grease points.</li>
<li><b>Diesel and fluids</b>: small spills, caps and fittings.</li>
<li><b>Inspection and maintenance</b>: wiping parts before checking them.</li>
<li><b>Trailers and equipment</b>: brakes, axles and mechanisms.</li></ul>
<h2>Which product to choose</h2>
<p><a href="{{couleur}}">Coloured T-shirt rags</a> ($40 per [pack]) absorb oil and grease and work for everyday cleanup. Terry: $40 coloured, $50 white. A fleet goes through many rags: see our <a href="{{gros}}">bulk order</a> terms.</p>
<h2>Safety</h2>
<p>Oil-soaked rags belong in a closed metal container. See the guide <a href="{{guide-huileux}}">oily rags and fire risk</a>.</p>""",
  "faq": [("Which rag for a heavy truck garage?", "Coloured T-shirt rags at $40 per 25 lb bag, for oil, grease and everyday cleanup. Terry: $40 coloured, $50 white."),
          ("Do you deliver to fleets outside Montreal?", "Yes. We deliver across Greater Montreal, and anywhere in Québec from 1,000 lb (40 bags).")]})

S("pneus", BAG, ["garage", "couleur", "carrosserie"],
 {"path": "/chiffons-centres-de-pneus/", "short": "Centres de pneus",
  "title": "Chiffons pour centres de pneus et changement de pneus",
  "desc": "Guenilles recyclées pour centres de pneus : jantes, pâte de montage, mains, freins et nettoyage. Dès 40 $ le sac de 25 lb, livrées au Québec.",
  "eyebrow": "Pneus · jantes · alignement", "h1": "Chiffons pour centres de pneus",
  "lede": "Pour les jantes, la pâte de montage, les mains et le nettoyage pendant la saison des pneus, en [packs].",
  "card": "Jantes, pâte de montage, mains : prévoyez la saison des pneus.",
  "alt": "Sac de chiffons recyclés pour centre de pneus",
  "body": """<h2>À quoi servent nos chiffons dans un centre de pneus</h2>
<ul><li><b>Jantes et moyeux</b> : essuyer la saleté et la rouille avant le montage.</li>
<li><b>Pâte de montage</b> et lubrifiant de talon.</li>
<li><b>Freins et suspensions</b> pendant l'inspection.</li>
<li><b>Mains, machines et planchers</b> de l'atelier.</li></ul>
<h2>Prévoir la saison</h2>
<p>Au printemps et à l'automne, le volume de changements de pneus monte d'un coup. Commandez vos sacs avant la saison. Notre <a href="{{calculateur}}">calculateur</a> aide à estimer la quantité.</p>
<h2>Quel produit choisir</h2>
<p>Le <a href="{{couleur}}">t-shirt couleur</a> (40 $ le [pack]) convient à presque tout (ratine : 40 $ en couleur, 50 $ en blanc). Le t-shirt blanc (64 $) sert pour les jantes de couleur claire ou chromées.</p>""",
  "faq": [("Combien de chiffons pour la saison des pneus?", "Cela dépend du nombre de voitures. Notre calculateur estime la quantité selon votre usage par jour."),
          ("Quel chiffon pour un centre de pneus?", "Le t-shirt couleur à 40 $ le sac de 25 lb convient à la plupart des tâches. Ratine : 40 $ en couleur, 50 $ en blanc.")]},
 {"path": "/en/tire-shop-rags/", "short": "Tire shops",
  "title": "Rags for tire shops and tire changes – 25 lb bags",
  "desc": "Recycled shop rags for tire shops: rims, mounting paste, hands, brakes and cleanup. From $40 per 25 lb bag, delivered in Québec.",
  "eyebrow": "Tires · rims · alignment", "h1": "Rags for tire shops",
  "lede": "For rims, mounting paste, hands and cleanup during tire season, in [packs].",
  "card": "Rims, mounting paste, hands: plan ahead for tire season.",
  "alt": "Bag of recycled rags for a tire shop",
  "body": """<h2>What tire shops use our rags for</h2>
<ul><li><b>Rims and hubs</b>: wiping dirt and rust before mounting.</li>
<li><b>Mounting paste</b> and bead lubricant.</li>
<li><b>Brakes and suspension</b> during inspection.</li>
<li><b>Hands, machines and floors</b> in the shop.</li></ul>
<h2>Plan for the season</h2>
<p>In spring and fall, tire changes jump all at once. Order your bags before the season. Our <a href="{{calculateur}}">calculator</a> helps estimate the quantity.</p>
<h2>Which product to choose</h2>
<p><a href="{{couleur}}">Coloured T-shirt rags</a> ($40 per [pack]) fit almost everything (terry: $40 coloured, $50 white). White T-shirt ($64) is for light-colored or chrome rims.</p>""",
  "faq": [("How many rags for tire season?", "It depends on the number of cars. Our calculator estimates the quantity based on your daily use."),
          ("Which rag for a tire shop?", "Coloured T-shirt rags at $40 per 25 lb bag fit most tasks. Terry: $40 coloured, $50 white.")]})

S("pieces-auto", BAGS, ["gros", "garage", "couleur"],
 {"path": "/chiffons-magasins-pieces-auto-revente/", "short": "Magasins de pièces d'auto",
  "title": "Chiffons à revendre pour magasins de pièces d'auto",
  "desc": "Chiffons recyclés en sacs de 25 lb pour magasins de pièces d'auto : à revendre aux garages. Prix distributeur dès 50 sacs.",
  "eyebrow": "Pièces d'auto · distributeurs · revente", "h1": "Chiffons pour magasins de pièces d'auto",
  "lede": "Des sacs de 25 lb scellés, faciles à entreposer et à revendre à vos clients garagistes.",
  "card": "Sacs scellés à revendre aux garages, prix distributeur dès 50 sacs.",
  "alt": "Sacs de chiffons recyclés pour revente",
  "body": """<h2>Un produit que vos clients garagistes achètent chaque semaine</h2>
<p>Les garages et les carrossiers qui viennent chercher leurs pièces utilisent aussi des chiffons tous les jours. Nos sacs de 25 lb scellés se placent au comptoir ou en entrepôt.</p>
<h2>Prix distributeur</h2>
<ul><li>Au détail : 40 $ couleur, 64 $ t-shirt blanc le [pack].</li>
<li>Dès 50 [packs] : 31 $ couleur, 54 $ t-shirt blanc, ramassage à Laval.</li></ul>
<p>Prix avant taxes. Voir les conditions des <a href="{{gros}}">commandes en gros</a>.</p>
<h2>Pour votre propre atelier</h2>
<p>Si votre magasin a un atelier ou un service de livraison de pièces, le <a href="{{couleur}}">chiffon couleur</a> sert aussi à l'interne.</p>""",
  "faq": [("Offrez-vous un prix pour la revente?", "Oui : dès 50 sacs de 25 lb, 31 $ couleur et 54 $ t-shirt blanc, avec ramassage à Laval."),
          ("Les sacs sont-ils prêts à vendre?", "Oui. Ce sont des sacs de 25 lb scellés, faciles à entreposer.")]},
 {"path": "/en/auto-parts-store-rags-resale/", "short": "Auto parts stores",
  "title": "Rags for resale at auto parts stores – 25 lb bags",
  "desc": "Recycled rags in 25 lb bags for auto parts stores and distributors: resell to garages or use in your shop. Distributor price from 50 bags.",
  "eyebrow": "Auto parts · distributors · resale", "h1": "Rags for auto parts stores",
  "lede": "Sealed 25 lb bags, easy to store and resell to your garage customers.",
  "card": "Sealed bags to resell to garages, distributor price from 50 bags.",
  "alt": "Bags of recycled rags for resale",
  "body": """<h2>A product your garage customers buy every week</h2>
<p>Garages and body shops that pick up parts also use rags every day. Our sealed 25 lb bags fit at the counter or in the warehouse.</p>
<h2>Distributor price</h2>
<ul><li>Retail: $40 coloured, $64 white T-shirt per [pack].</li>
<li>From 50 [packs]: $31 coloured, $54 white T-shirt, pickup in Laval.</li></ul>
<p>Prices before tax. See our <a href="{{gros}}">bulk order</a> terms.</p>
<h2>For your own shop</h2>
<p>If your store has a shop or a parts delivery service, <a href="{{couleur}}">coloured rags</a> work in-house too.</p>""",
  "faq": [("Do you offer a resale price?", "Yes: from 50 bags of 25 lb, $31 coloured and $54 white T-shirt, with pickup in Laval."),
          ("Are the bags ready to sell?", "Yes. They are sealed 25 lb bags, easy to store.")]})

SECTOR2_PAGES = P
SECTOR2_KEYS = list(P)
