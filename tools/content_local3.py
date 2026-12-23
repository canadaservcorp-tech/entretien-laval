"""Greater Montréal local pages, batch 3: Montréal boroughs / industrial areas (zone Montréal) and South Shore towns.

Same template and rules as content_local2 (fees and minimums come from content_order.CHECKOUT through LOC._page).
Every town here is inside a checkout zone: Montréal island = postal codes H (not H7); South Shore = J4, J3Y, J3V, J5R, J6J, J6K.
Descriptions stay general (kinds of businesses in the area); no client names, no invented facts.
"""
import content_local2 as LOC

LOC.ZONE_NAME.setdefault("montreal", ("Montréal", "Montréal"))
BAG, BAGS, BALE, SHOP, WHITE = LOC.BAG, LOC.BAGS, LOC.BALE, LOC.SHOP, LOC.WHITE

M = []


def _p(key, name, zone, img, fr, en, rel, tf, df, te, de, i_fr, i_en, uh_fr, uh_en, u_fr, u_en, ex, ex_fr, ex_en, guides, faq_fr, faq_en):
    M.append(dict(key=key, name=name, zone=zone, img=img, fr=fr, en=en, rel=rel, title_fr=tf, desc_fr=df, title_en=te, desc_en=de,
                  intro_fr=i_fr, intro_en=i_en, uses_h_fr=uh_fr, uses_h_en=uh_en, uses_fr=u_fr, uses_en=u_en,
                  ex=ex, ex_fr=ex_fr, ex_en=ex_en, guides=guides, faq_fr=faq_fr, faq_en=faq_en))


def A(k, t): return f'<a href="{{{{{k}}}}}">{t}</a>'


# ---------------- Montréal island (zone Montréal: [feer], from 4 bags) ----------------
_p("ville-saint-laurent", "Saint-Laurent", "montreal", BALE,
   "/chiffons-guenilles-saint-laurent/", "/en/rags-saint-laurent-montreal/", ["industrie", "usinage", "acheteurs"],
   "Chiffons industriels à Saint-Laurent – livraison [fee]",
   "Fournisseur de chiffons d'essuyage pour les usines et ateliers de Saint-Laurent : sac de 25 lb dès 40 $, livraison [fee], dès 4 sacs, sans quantité maximale.",
   "Industrial rags in Saint-Laurent, Montréal – delivery [fee]",
   "Wiping rag supplier for Saint-Laurent factories and shops: 25 lb bag from $40, delivery [fee], from 4 bags, no maximum quantity.",
   "Saint-Laurent, dans l'ouest de l'île près de l'aéroport, est l'un des plus grands pôles industriels de Montréal : usines, entrepôts, ateliers d'usinage, fabrication et entreprises de l'aéronautique. La maintenance y passe beaucoup de chiffons pour l'huile, la graisse et les solvants.",
   "Saint-Laurent, in the west of the island near the airport, is one of Montréal's largest industrial hubs: factories, warehouses, machine shops, fabrication and aerospace companies. Maintenance crews there go through a lot of rags for oil, grease and solvents.",
   "Pour les usines et ateliers de Saint-Laurent", "For Saint-Laurent plants and shops",
   [("Maintenance d'usine", f"le {A('p-tshirt-couleur', 't-shirt couleur')} pour l'huile, la graisse et l'essuyage des machines. Voir {A('industrie', 'usines et industrie')}."),
    ("Usinage et fabrication", f"chiffons pour l'huile de coupe et les pièces. Voir {A('usinage', 'ateliers d’usinage')}."),
    ("Acheteurs et approvisionnement", f"prix fixes, facture, livraisons régulières. Voir {A('acheteurs', 'approvisionnement')}.")],
   [("Plant maintenance", f"{A('p-tshirt-couleur', 'coloured T-shirt')} rags for oil, grease and wiping down machines. See {A('industrie', 'factories and industry')}."),
    ("Machining and fabrication", f"rags for cutting oil and parts. See {A('usinage', 'machine shops')}."),
    ("Buyers and procurement", f"fixed prices, invoices, regular deliveries. See {A('acheteurs', 'procurement')}.")],
   [("tshirt-couleur", 6), ("tshirt-blanc", 2)],
   "Une usine de Saint-Laurent qui prend 6 sacs de t-shirt couleur pour la maintenance et 2 sacs de blanc pour les surfaces à garder propres",
   "A Saint-Laurent plant taking 6 bags of coloured T-shirt rags for maintenance and 2 white bags for surfaces that must stay clean",
   ["guide-industriel", "guide-solvants", "guide-souilles"],
   [("Livrez-vous les parcs industriels de Saint-Laurent?", "Oui, partout à Saint-Laurent (codes postaux H4). Pour de gros volumes réguliers, demandez une soumission : il n'y a pas de quantité maximale."),
    ("Pouvez-vous facturer l'entreprise?", "Oui. Chaque commande a une facture avec TPS et TVQ, payable par Interac ou virement bancaire.")],
   [("Do you deliver to the Saint-Laurent industrial parks?", "Yes, anywhere in Saint-Laurent (H4 postal codes). For large regular volumes, ask for a quote: there is no maximum quantity."),
    ("Can you invoice the company?", "Yes. Every order comes with an invoice showing GST and QST, payable by Interac or bank transfer.")])

_p("ville-anjou", "Anjou", "montreal", BAGS,
   "/chiffons-guenilles-anjou/", "/en/rags-anjou-montreal/", ["garage", "camions", "industrie"],
   "Chiffons et guenilles à Anjou (Montréal) – livraison [fee]",
   "Guenilles recyclées pour les garages, entrepôts et usines du parc industriel d'Anjou : sac de 25 lb dès 40 $, livraison [fee], dès 4 sacs.",
   "Rags and shop rags in Anjou, Montréal – delivery [fee]",
   "Recycled rags for garages, warehouses and plants in the Anjou industrial park: 25 lb bag from $40, delivery [fee], from 4 bags.",
   "Anjou, dans l'est de Montréal au croisement des autoroutes 25 et 40, a un grand parc industriel : entrepôts, distribution, transport, garages et ateliers. Les flottes de camions et les quais de chargement y utilisent des chiffons chaque jour.",
   "Anjou, in east Montréal where highways 25 and 40 meet, has a large industrial park: warehouses, distribution, trucking, garages and shops. Truck fleets and loading docks there use rags every day.",
   "Pour les entreprises d'Anjou", "For Anjou businesses",
   [("Garages et flottes de camions", f"le {A('p-tshirt-couleur', 't-shirt couleur')} pour l'huile et la graisse. Voir {A('camions', 'camions lourds et transport')}."),
    ("Entrepôts et distribution", f"essuyer l'équipement, les chariots élévateurs et les déversements. Voir {A('guide-deversement', 'déversement d’huile')}."),
    ("Usines", f"maintenance et production. Voir {A('industrie', 'usines et industrie')}.")],
   [("Garages and truck fleets", f"{A('p-tshirt-couleur', 'coloured T-shirt')} rags for oil and grease. See {A('camions', 'heavy trucks and transport')}."),
    ("Warehouses and distribution", f"wiping equipment, forklifts and spills. See {A('guide-deversement', 'oil spill cleanup')}."),
    ("Plants", f"maintenance and production. See {A('industrie', 'factories and industry')}.")],
   [("tshirt-couleur", 4)],
   "Un centre de distribution d'Anjou qui prend 4 sacs de t-shirt couleur pour l'entretien des chariots et du quai",
   "An Anjou distribution centre taking 4 bags of coloured T-shirt rags for forklift and dock upkeep",
   ["guide-deversement", "guide-huileux", "guide-garage-mois"],
   [("Quel chiffon pour une flotte de camions?", "Le t-shirt couleur à 40 $ le [pack] : il absorbe l'huile et la graisse courantes et coûte moins cher que le blanc."),
    ("Livrez-vous chaque mois?", "Oui, au même prix : choisissez la quantité et le rythme, avec facture à chaque livraison.")],
   [("Which rag for a truck fleet?", "Coloured T-shirt rags at $40 per [pack]: they soak up everyday oil and grease and cost less than white."),
    ("Do you deliver every month?", "Yes, at the same price: pick the quantity and schedule, with an invoice each delivery.")])

_p("ville-montreal-est", "Montréal-Est et Pointe-aux-Trembles", "montreal", BALE,
   "/chiffons-guenilles-montreal-est-pointe-aux-trembles/", "/en/rags-montreal-east-pointe-aux-trembles/", ["industrie", "soudure", "guide-huileux"],
   "Chiffons industriels à Montréal-Est et Pointe-aux-Trembles",
   "Chiffons d'essuyage pour l'industrie lourde de l'est de Montréal : raffinage, pétrochimie, métal. Sac de 25 lb dès 40 $, livraison [fee], dès 4 sacs.",
   "Industrial rags in Montréal-East and Pointe-aux-Trembles",
   "Wiping rags for heavy industry in east Montréal: refining, petrochemicals, metal. 25 lb bag from $40, delivery [fee], from 4 bags.",
   "Le bout est de l'île, Montréal-Est et Pointe-aux-Trembles, est le cœur de l'industrie lourde à Montréal : raffinage, pétrochimie, métallurgie, entrepôts et sous-traitants en maintenance. Ici, les chiffons servent à l'huile, aux solvants et aux arrêts d'entretien.",
   "The east end of the island, Montréal-East and Pointe-aux-Trembles, is the heart of heavy industry in Montréal: refining, petrochemicals, metalworking, warehouses and maintenance contractors. Here, rags go to oil, solvents and maintenance shutdowns.",
   "Pour l'industrie lourde de l'est", "For east-end heavy industry",
   [("Maintenance et arrêts d'usine", f"chiffons en volume, sans quantité maximale. Voir {A('industrie', 'usines et industrie lourde')}."),
    ("Soudure et métal", f"essuyer avant et après la soudure. Voir {A('soudure', 'soudure et fabrication')}."),
    ("Chiffons souillés", f"entreposage en contenant métallique fermé. Voir {A('guide-huileux', 'risque d’incendie')}.")],
   [("Maintenance and plant shutdowns", f"rags in volume, no maximum quantity. See {A('industrie', 'factories and heavy industry')}."),
    ("Welding and metal", f"wiping before and after welding. See {A('soudure', 'welding and fabrication')}."),
    ("Soiled rags", f"store them in a closed metal container. See {A('guide-huileux', 'fire risk')}.")],
   [("tshirt-couleur", 10)],
   "Un sous-traitant en maintenance de Montréal-Est qui prend 10 sacs de t-shirt couleur pour un arrêt d'usine",
   "A Montréal-East maintenance contractor taking 10 bags of coloured T-shirt rags for a plant shutdown",
   ["guide-huileux", "guide-solvants", "guide-souilles"],
   [("Pouvez-vous fournir un arrêt d'usine?", "Oui. En ligne jusqu'à 10 sacs; au-delà, demandez une soumission avec la date et la quantité."),
    ("Les chiffons tiennent-ils aux solvants?", "Le coton recyclé convient à la plupart des solvants courants. Les chiffons imbibés doivent aller dans un contenant métallique fermé.")],
   [("Can you supply a plant shutdown?", "Yes. Online up to 10 bags; above that, ask for a quote with the date and quantity."),
    ("Do the rags handle solvents?", "Recycled cotton suits most common solvents. Soaked rags must go in a closed metal container.")])

_p("ville-saint-leonard", "Saint-Léonard", "montreal", BAG,
   "/chiffons-guenilles-saint-leonard/", "/en/rags-saint-leonard-montreal/", ["carrosserie", "construction", "restauration"],
   "Chiffons et guenilles à Saint-Léonard – livraison [fee]",
   "Guenilles recyclées pour les carrosseries, entrepreneurs et restaurants de Saint-Léonard : sac de 25 lb dès 40 $, livraison [fee], dès 4 sacs.",
   "Rags and shop rags in Saint-Léonard, Montréal – delivery [fee]",
   "Recycled rags for body shops, contractors and restaurants in Saint-Léonard: 25 lb bag from $40, delivery [fee], from 4 bags.",
   "Saint-Léonard, dans l'est de Montréal, a une zone industrielle le long de l'autoroute Métropolitaine, avec des carrosseries, des entrepreneurs en construction, des ateliers et des distributeurs alimentaires, et beaucoup de restaurants et commerces sur ses grandes artères.",
   "Saint-Léonard, in east Montréal, has an industrial area along the Métropolitaine highway, with body shops, building contractors, workshops and food distributors, and many restaurants and shops on its main streets.",
   "Pour les entreprises de Saint-Léonard", "For Saint-Léonard businesses",
   [("Carrosserie", f"le {A('p-tshirt-blanc', 't-shirt blanc')} pour dégraisser avant la peinture. Voir {A('carrosserie', 'chiffons de carrosserie')}."),
    ("Construction et rénovation", f"chiffons pour le chantier, la peinture et le nettoyage final. Voir {A('construction', 'construction')}."),
    ("Restaurants", f"couleur pour la graisse, blanc pour l'inox. Voir {A('restauration', 'restaurants et cuisines')}.")],
   [("Body work", f"{A('p-tshirt-blanc', 'white T-shirt')} rags to degrease before paint. See {A('carrosserie', 'auto body rags')}."),
    ("Construction and renovation", f"rags for the site, painting and final cleanup. See {A('construction', 'construction')}."),
    ("Restaurants", f"coloured for grease, white for stainless. See {A('restauration', 'restaurants and kitchens')}.")],
   [("tshirt-blanc", 3), ("tshirt-couleur", 1)],
   "Une carrosserie de Saint-Léonard qui prend 3 sacs de t-shirt blanc pour la préparation et 1 sac de couleur pour l'atelier",
   "A Saint-Léonard body shop taking 3 bags of white T-shirt rags for prep and 1 coloured bag for the shop",
   ["guide-peluches", "guide-solvants", "guide-garage-mois"],
   [("Quel chiffon pour préparer la peinture?", "Le t-shirt blanc : coton mince, sans transfert de couleur, peu de peluches. Utilisez un chiffon propre pour la dernière passe."),
    ("Livrez-vous dès 4 sacs à Saint-Léonard?", "Oui : [feer] par commande, dès 4 sacs, en 5 jours après le paiement.")],
   [("Which rag for paint prep?", "White T-shirt rags: thin cotton, no colour transfer, little lint. Use a clean rag for the final pass."),
    ("Do you deliver from 4 bags in Saint-Léonard?", "Yes: [feer] per order, from 4 bags, within 5 days of payment.")])

_p("ville-montreal-nord", "Montréal-Nord", "montreal", BAGS,
   "/chiffons-guenilles-montreal-nord/", "/en/rags-montreal-north/", ["garage", "carrosserie", "pneus"],
   "Chiffons de garage à Montréal-Nord – livraison [fee]",
   "Guenilles recyclées pour les garages, carrosseries et centres de pneus de Montréal-Nord : sac de 25 lb dès 40 $, livraison [fee], dès 4 sacs.",
   "Shop rags in Montréal-North – delivery [fee]",
   "Recycled rags for garages, body shops and tire centres in Montréal-North: 25 lb bag from $40, delivery [fee], from 4 bags.",
   "Montréal-Nord, au bord de la rivière des Prairies face à Laval, compte beaucoup de garages, de carrosseries et de centres de pneus le long de ses grands boulevards, comme Pie-IX et Henri-Bourassa. C'est aussi à quelques minutes de notre entrepôt de Laval.",
   "Montréal-North, on the Rivière des Prairies facing Laval, has many garages, body shops and tire centres along its main boulevards, such as Pie-IX and Henri-Bourassa. It is also a few minutes from our Laval warehouse.",
   "Pour les garages de Montréal-Nord", "For Montréal-North garages",
   [("Mécanique", f"le {A('p-tshirt-couleur', 't-shirt couleur')} pour les mains, les outils et les pièces. Voir {A('garage', 'chiffons de garage')}."),
    ("Carrosserie", f"le {A('p-tshirt-blanc', 't-shirt blanc')} pour la préparation. Voir {A('carrosserie', 'carrosserie')}."),
    ("Pneus et jantes", f"nettoyer les jantes et les mains. Voir {A('pneus', 'centres de pneus')}.")],
   [("Mechanics", f"{A('p-tshirt-couleur', 'coloured T-shirt')} rags for hands, tools and parts. See {A('garage', 'garage rags')}."),
    ("Body work", f"{A('p-tshirt-blanc', 'white T-shirt')} rags for prep. See {A('carrosserie', 'auto body')}."),
    ("Tires and rims", f"cleaning rims and hands. See {A('pneus', 'tire centres')}.")],
   [("tshirt-couleur", 3), ("tshirt-blanc", 1)],
   "Un garage de Montréal-Nord qui prend 3 sacs de t-shirt couleur et 1 sac de blanc",
   "A Montréal-North garage taking 3 bags of coloured T-shirt rags and 1 white bag",
   ["guide-garage-mois", "guide-deversement", "guide-huileux"],
   [("Puis-je ramasser à Laval?", "Oui, gratuitement dès 1 sac au 1355 boul. Le Corbusier, à quelques minutes de Montréal-Nord par le pont Pie-IX."),
    ("Combien de sacs pour un garage par mois?", "Souvent 2 à 4 sacs pour un petit garage. Notre guide donne une méthode simple pour l'estimer.")],
   [("Can I pick up in Laval?", "Yes, free from 1 bag at 1355 boul. Le Corbusier, a few minutes from Montréal-North over the Pie-IX bridge."),
    ("How many bags does a garage need per month?", "Often 2 to 4 bags for a small garage. Our guide gives a simple way to estimate it.")])

_p("ville-lachine", "Lachine", "montreal", SHOP,
   "/chiffons-guenilles-lachine/", "/en/rags-lachine-montreal/", ["usinage", "soudure", "marine"],
   "Chiffons d'atelier à Lachine (Montréal) – livraison [fee]",
   "Chiffons d'essuyage pour les ateliers, usines et entrepôts du secteur industriel de Lachine : sac de 25 lb dès 40 $, livraison [fee], dès 4 sacs.",
   "Shop rags in Lachine, Montréal – delivery [fee]",
   "Wiping rags for workshops, plants and warehouses in the Lachine industrial area: 25 lb bag from $40, delivery [fee], from 4 bags.",
   "Lachine, dans le sud-ouest de l'île le long du canal de Lachine et du lac Saint-Louis, garde un secteur industriel actif : ateliers d'usinage, fabrication métallique, entrepôts et transport, ainsi que des marinas sur le lac.",
   "Lachine, in the south-west of the island along the Lachine Canal and Lake Saint-Louis, keeps an active industrial area: machine shops, metal fabrication, warehouses and transport, plus marinas on the lake.",
   "Pour les ateliers et usines de Lachine", "For Lachine shops and plants",
   [("Usinage", f"essuyer l'huile de coupe et les pièces. Voir {A('usinage', 'ateliers d’usinage')}."),
    ("Fabrication métallique", f"avant la soudure et la peinture. Voir {A('soudure', 'soudure et fabrication')}."),
    ("Marinas", f"entretien des bateaux et des moteurs. Voir {A('marine', 'marinas et bateaux')}.")],
   [("Machining", f"wiping cutting oil and parts. See {A('usinage', 'machine shops')}."),
    ("Metal fabrication", f"before welding and painting. See {A('soudure', 'welding and fabrication')}."),
    ("Marinas", f"boat and engine upkeep. See {A('marine', 'marinas and boats')}.")],
   [("tshirt-couleur", 3), ("tshirt-blanc", 1)],
   "Un atelier d'usinage de Lachine qui prend 3 sacs de t-shirt couleur et 1 sac de blanc pour les pièces finies",
   "A Lachine machine shop taking 3 bags of coloured T-shirt rags and 1 white bag for finished parts",
   ["guide-metal", "guide-solvants", "guide-huileux"],
   [("Livrez-vous Lachine et Dorval?", "Oui, toute l'île de Montréal est dans la zone Montréal : [zfee] par commande, dès 4 sacs."),
    ("Quel chiffon pour l'huile de coupe?", "Le t-shirt couleur pour l'essuyage courant; le blanc pour les pièces finies, sans transfert de couleur.")],
   [("Do you deliver to Lachine and Dorval?", "Yes, the whole island of Montréal is in the Montréal zone: [zfee] per order, from 4 bags."),
    ("Which rag for cutting oil?", "Coloured T-shirt rags for everyday wiping; white for finished parts, with no colour transfer.")])

_p("ville-lasalle", "LaSalle", "montreal", BAGS,
   "/chiffons-guenilles-lasalle/", "/en/rags-lasalle-montreal/", ["industrie", "entretien", "plomberie-cvac"],
   "Chiffons et guenilles à LaSalle (Montréal) – livraison [fee]",
   "Guenilles recyclées pour les usines, entrepreneurs et équipes d'entretien de LaSalle : sac de 25 lb dès 40 $, livraison [fee], dès 4 sacs.",
   "Rags and shop rags in LaSalle, Montréal – delivery [fee]",
   "Recycled rags for plants, contractors and cleaning crews in LaSalle: 25 lb bag from $40, delivery [fee], from 4 bags.",
   "LaSalle, dans le sud-ouest de Montréal, a un parc industriel avec des usines de production, de l'alimentation et des entrepôts, et beaucoup d'immeubles à logements entretenus par des concierges et des entrepreneurs en plomberie et chauffage.",
   "LaSalle, in south-west Montréal, has an industrial park with production plants, food processing and warehouses, and many apartment buildings looked after by custodians and plumbing and heating contractors.",
   "Pour les entreprises de LaSalle", "For LaSalle businesses",
   [("Usines", f"maintenance et production. Voir {A('industrie', 'usines et industrie')}."),
    ("Plomberie et chauffage", f"essuyer les raccords, l'huile et la suie. Voir {A('plomberie-cvac', 'plomberie et CVAC')}."),
    ("Concierges", f"ménage des immeubles et salles mécaniques. Voir {A('entretien', 'entretien ménager')}.")],
   [("Plants", f"maintenance and production. See {A('industrie', 'factories and industry')}."),
    ("Plumbing and heating", f"wiping fittings, oil and soot. See {A('plomberie-cvac', 'plumbing and HVAC')}."),
    ("Custodians", f"building and mechanical-room cleaning. See {A('entretien', 'janitorial')}.")],
   [("tshirt-couleur", 3), ("tshirt-blanc", 1)],
   "Un entrepreneur en chauffage de LaSalle qui prend 3 sacs de t-shirt couleur et 1 sac de blanc",
   "A LaSalle heating contractor taking 3 bags of coloured T-shirt rags and 1 white bag",
   ["guide-papier", "guide-ranger", "guide-huileux"],
   [("Livrez-vous aussi Verdun et le Sud-Ouest?", "Oui, toute l'île de Montréal (codes postaux H, sauf H7 qui est Laval) : [zfee] par commande, dès 4 sacs."),
    ("Les chiffons sont-ils propres?", "Oui : lavés à l'eau chaude, triés, traités à la chaleur, sans boutons ni fermetures éclair.")],
   [("Do you also deliver to Verdun and the South-West?", "Yes, the whole island of Montréal (H postal codes, except H7 which is Laval): [zfee] per order, from 4 bags."),
    ("Are the rags clean?", "Yes: washed in hot water, sorted, heat-treated, with no buttons or zippers.")])

_p("ville-ouest-ile", "Pointe-Claire et Dorval", "montreal", BALE,
   "/chiffons-guenilles-pointe-claire-dorval-ouest-de-l-ile/", "/en/rags-west-island-pointe-claire-dorval/", ["industrie", "acheteurs", "gros"],
   "Chiffons d'essuyage – Ouest-de-l'Île, Pointe-Claire, Dorval",
   "Chiffons recyclés pour les usines de l'Ouest-de-l'Île (Pointe-Claire, Dorval, Kirkland) : 40 $ le sac de 25 lb, livraison [fee], dès 4 sacs.",
   "Wiping rags – West Island, Pointe-Claire, Dorval",
   "Recycled rag supplier for West Island plants and businesses (Pointe-Claire, Dorval, Kirkland): $40 per 25 lb bag, delivery [fee], from 4 bags.",
   "L'Ouest-de-l'Île, avec Pointe-Claire, Dorval et Kirkland, a de grands parcs industriels le long des autoroutes 40 et 20, près de l'aéroport : fabrication, pharmaceutique, distribution, transport et services aux entreprises. Beaucoup d'acheteurs y gèrent l'approvisionnement de plusieurs sites.",
   "The West Island, with Pointe-Claire, Dorval and Kirkland, has large industrial parks along highways 40 and 20, near the airport: manufacturing, pharmaceuticals, distribution, transport and business services. Many buyers there handle supplies for several sites.",
   "Pour les entreprises de l'Ouest-de-l'Île", "For West Island businesses",
   [("Usines et entrepôts", f"maintenance, quais et chariots élévateurs. Voir {A('industrie', 'usines et industrie')}."),
    ("Acheteurs", f"prix fixes, documents fournisseur, facture. Voir {A('acheteurs', 'approvisionnement')}."),
    ("Gros volumes", f"aucune quantité maximale. Voir {A('gros', 'chiffons en gros')}.")],
   [("Plants and warehouses", f"maintenance, docks and forklifts. See {A('industrie', 'factories and industry')}."),
    ("Buyers", f"fixed prices, supplier documents, invoices. See {A('acheteurs', 'procurement')}."),
    ("Large volumes", f"no maximum quantity. See {A('gros', 'wholesale rags')}.")],
   [("tshirt-couleur", 5), ("tshirt-blanc", 3)],
   "Une usine de Pointe-Claire qui prend 5 sacs de t-shirt couleur et 3 sacs de blanc",
   "A Pointe-Claire plant taking 5 bags of coloured T-shirt rags and 3 white bags",
   ["guide-industriel", "guide-acheter", "guide-souilles"],
   [("L'Ouest-de-l'Île est-il dans la zone Montréal?", "Oui : Pointe-Claire, Dorval, Kirkland, Beaconsfield et les autres villes de l'île (codes postaux H9) sont livrées à [zfee] par commande, dès 4 sacs."),
    ("Avez-vous une fiche fournisseur?", "Oui : NEQ, numéros de TPS et TVQ, coordonnées et conditions sont sur notre fiche fournisseur, prête pour l'ouverture de compte.")],
   [("Is the West Island in the Montréal zone?", "Yes: Pointe-Claire, Dorval, Kirkland, Beaconsfield and the other island towns (H9 postal codes) get [zfee] delivery per order, from 4 bags."),
    ("Do you have a supplier profile?", "Yes: NEQ, GST and QST numbers, contacts and terms are on our supplier profile, ready for vendor setup.")])

_p("ville-ahuntsic", "Ahuntsic-Cartierville", "montreal", WHITE,
   "/chiffons-guenilles-ahuntsic-cartierville/", "/en/rags-ahuntsic-cartierville/", ["imprimerie", "garage", "restauration"],
   "Guenilles à Ahuntsic-Cartierville – livraison [fee]",
   "Chiffons recyclés pour les ateliers du secteur Chabanel, les imprimeries, garages et restaurants d'Ahuntsic-Cartierville : dès 40 $ le sac de 25 lb.",
   "Rags in Ahuntsic-Cartierville, Montréal – delivery [fee]",
   "Recycled rags for Chabanel-area workshops, print shops, garages and restaurants in Ahuntsic-Cartierville: from $40 per 25 lb bag.",
   "Ahuntsic-Cartierville, dans le nord de Montréal juste en face de Laval, regroupe le secteur Chabanel et ses ateliers, le Marché Central, des imprimeries, des garages le long de l'Acadie et de Crémazie, et beaucoup de restaurants.",
   "Ahuntsic-Cartierville, in north Montréal just across from Laval, brings together the Chabanel area and its workshops, the Marché Central, print shops, garages along l'Acadie and Crémazie, and many restaurants.",
   "Pour les entreprises d'Ahuntsic-Cartierville", "For Ahuntsic-Cartierville businesses",
   [("Imprimeries", f"le {A('p-tshirt-blanc', 't-shirt blanc')} pour l'encre et les rouleaux. Voir {A('imprimerie', 'imprimeries')}."),
    ("Garages", f"le {A('p-tshirt-couleur', 't-shirt couleur')} pour la mécanique. Voir {A('garage', 'chiffons de garage')}."),
    ("Restaurants", f"graisse et inox. Voir {A('restauration', 'restaurants et cuisines')}.")],
   [("Print shops", f"{A('p-tshirt-blanc', 'white T-shirt')} rags for ink and rollers. See {A('imprimerie', 'print shops')}."),
    ("Garages", f"{A('p-tshirt-couleur', 'coloured T-shirt')} rags for mechanics. See {A('garage', 'garage rags')}."),
    ("Restaurants", f"grease and stainless. See {A('restauration', 'restaurants and kitchens')}.")],
   [("tshirt-blanc", 3), ("tshirt-couleur", 1)],
   "Une imprimerie d'Ahuntsic qui prend 3 sacs de t-shirt blanc pour les presses et 1 sac de couleur pour l'entretien",
   "An Ahuntsic print shop taking 3 bags of white T-shirt rags for the presses and 1 coloured bag for upkeep",
   ["guide-peluches", "guide-solvants", "guide-vitres"],
   [("Quel chiffon pour une presse d'imprimerie?", "Le t-shirt blanc : il ne déteint pas et laisse peu de peluches sur les rouleaux et les plaques."),
    ("Est-ce près de votre entrepôt?", "Oui, de l'autre côté de la rivière des Prairies. Le ramassage gratuit à Laval est une option dès 1 sac.")],
   [("Which rag for a printing press?", "White T-shirt rags: they don't bleed and leave little lint on rollers and plates."),
    ("Is it close to your warehouse?", "Yes, just across the Rivière des Prairies. Free pickup in Laval is an option from 1 bag.")])

_p("ville-centre-ville", "Ville-Marie (centre-ville)", "montreal", BAGS,
   "/chiffons-guenilles-centre-ville-montreal/", "/en/rags-downtown-montreal/", ["entretien", "restauration", "municipal"],
   "Chiffons de nettoyage, centre-ville de Montréal – [fee]",
   "Chiffons de nettoyage en coton recyclé pour compagnies d'entretien, immeubles et restaurants du centre-ville de Montréal : dès 40 $ le sac de 25 lb.",
   "Cleaning rags in downtown Montréal – delivery [fee]",
   "Recycled cotton cleaning rags for cleaning companies, property managers and restaurants in downtown Montréal: from $40 per 25 lb bag.",
   "Le centre-ville de Montréal (arrondissement de Ville-Marie) concentre les tours de bureaux, les hôtels, les restaurants et les institutions. Les compagnies d'entretien ménager et les gestionnaires d'immeubles y nettoient chaque nuit des milliers de mètres carrés.",
   "Downtown Montréal (the Ville-Marie borough) is packed with office towers, hotels, restaurants and institutions. Cleaning companies and property managers clean thousands of square metres there every night.",
   "Pour l'entretien au centre-ville", "For downtown cleaning",
   [("Compagnies d'entretien ménager", f"le {A('p-tshirt-couleur', 't-shirt couleur')} pour le ménage courant. Voir {A('entretien', 'compagnies de nettoyage')}."),
    ("Vitres, miroirs, inox", f"le {A('p-tshirt-blanc', 't-shirt blanc')}, peu pelucheux. Voir {A('guide-vitres', 'vitres et inox')}."),
    ("Restaurants et hôtels", f"cuisines et salles. Voir {A('restauration', 'restaurants et cuisines')}.")],
   [("Cleaning companies", f"{A('p-tshirt-couleur', 'coloured T-shirt')} rags for everyday cleaning. See {A('entretien', 'cleaning companies')}."),
    ("Glass, mirrors, stainless", f"{A('p-tshirt-blanc', 'white T-shirt')} rags, low-lint. See {A('guide-vitres', 'glass and stainless')}."),
    ("Restaurants and hotels", f"kitchens and dining rooms. See {A('restauration', 'restaurants and kitchens')}.")],
   [("tshirt-couleur", 3), ("tshirt-blanc", 2)],
   "Une compagnie d'entretien du centre-ville qui prend 3 sacs de t-shirt couleur et 2 sacs de blanc pour les vitres",
   "A downtown cleaning company taking 3 bags of coloured T-shirt rags and 2 white bags for glass",
   ["guide-vitres", "guide-papier", "guide-lingettes"],
   [("Pouvez-vous livrer une tour de bureaux?", "Oui, à l'adresse de réception de l'immeuble. Indiquez le quai ou les heures de livraison dans la commande."),
    ("Chiffons ou papier pour le ménage?", "Les chiffons lavables remplacent une bonne partie du papier et coûtent moins cher à l'usage. Voir notre guide chiffons ou papier.")],
   [("Can you deliver to an office tower?", "Yes, to the building's receiving address. Add the dock or delivery hours to the order."),
    ("Rags or paper for cleaning?", "Washable rags replace much of the paper and cost less per use. See our rags vs paper guide.")])

# ---------------- South Shore (zone Rive-Sud: [feer], from 4 bags) ----------------
_p("ville-boucherville", "Boucherville", "rive-sud", BALE,
   "/chiffons-guenilles-boucherville/", "/en/rags-boucherville/", ["industrie", "camions", "acheteurs"],
   "Chiffons industriels à Boucherville – livraison [fee]",
   "Chiffons d'essuyage pour le parc industriel de Boucherville : usines, transport, entrepôts. Sac de 25 lb dès 40 $, livraison [fee], dès 4 sacs.",
   "Industrial rags in Boucherville – delivery [fee]",
   "Wiping rags for the Boucherville industrial park: plants, trucking, warehouses. 25 lb bag from $40, delivery [fee], from 4 bags.",
   "Boucherville, sur la Rive-Sud le long de l'autoroute 20, a l'un des grands parcs industriels de la région : usines, transport, entrepôts et distribution. C'est un bon endroit pour des livraisons régulières en volume.",
   "Boucherville, on the South Shore along highway 20, has one of the region's large industrial parks: plants, trucking, warehouses and distribution. It's a good place for regular deliveries in volume.",
   "Pour les entreprises de Boucherville", "For Boucherville businesses",
   [("Usines", f"maintenance et production. Voir {A('industrie', 'usines et industrie')}."),
    ("Transport", f"garages de flotte. Voir {A('camions', 'camions lourds')}."),
    ("Acheteurs", f"prix fixes et facture. Voir {A('acheteurs', 'approvisionnement')}.")],
   [("Plants", f"maintenance and production. See {A('industrie', 'factories and industry')}."),
    ("Trucking", f"fleet garages. See {A('camions', 'heavy trucks')}."),
    ("Buyers", f"fixed prices and invoices. See {A('acheteurs', 'procurement')}.")],
   [("tshirt-couleur", 6)],
   "Une usine de Boucherville qui prend 6 sacs de t-shirt couleur par mois",
   "A Boucherville plant taking 6 bags of coloured T-shirt rags a month",
   ["guide-industriel", "guide-acheter", "guide-souilles"],
   [("Boucherville est-elle dans la zone Rive-Sud?", "Oui (codes postaux J4B) : [feer] par commande, dès 4 sacs, en 5 jours après le paiement."),
    ("Y a-t-il une quantité maximale?", "Non. En ligne jusqu'à 10 sacs par commande; au-delà, demandez une soumission.")],
   [("Is Boucherville in the South Shore zone?", "Yes (J4B postal codes): [feer] per order, from 4 bags, within 5 days of payment."),
    ("Is there a maximum quantity?", "No. Online up to 10 bags per order; above that, ask for a quote.")])

_p("ville-saint-hubert", "Saint-Hubert", "rive-sud", BAG,
   "/chiffons-guenilles-saint-hubert/", "/en/rags-saint-hubert/", ["garage", "carrosserie", "construction"],
   "Chiffons de garage à Saint-Hubert – livraison [fee]",
   "Guenilles recyclées pour les garages, carrosseries et entrepreneurs de Saint-Hubert : sac de 25 lb dès 40 $, livraison [fee], dès 4 sacs.",
   "Shop rags in Saint-Hubert, Longueuil – delivery [fee]",
   "Recycled rags for garages, body shops and contractors in Saint-Hubert: 25 lb bag from $40, delivery [fee], from 4 bags.",
   "Saint-Hubert, l'arrondissement le plus étendu de Longueuil, compte un aéroport, une zone d'entreprises et beaucoup de garages, carrosseries et entrepreneurs le long du chemin de Chambly et des grands boulevards.",
   "Saint-Hubert, Longueuil's largest borough, has an airport, a business area and many garages, body shops and contractors along chemin de Chambly and the main boulevards.",
   "Pour les entreprises de Saint-Hubert", "For Saint-Hubert businesses",
   [("Garages", f"le {A('p-tshirt-couleur', 't-shirt couleur')}. Voir {A('garage', 'chiffons de garage')}."),
    ("Carrosseries", f"le {A('p-tshirt-blanc', 't-shirt blanc')}. Voir {A('carrosserie', 'carrosserie')}."),
    ("Entrepreneurs", f"chantier et peinture. Voir {A('construction', 'construction')}.")],
   [("Garages", f"{A('p-tshirt-couleur', 'coloured T-shirt')} rags. See {A('garage', 'garage rags')}."),
    ("Body shops", f"{A('p-tshirt-blanc', 'white T-shirt')} rags. See {A('carrosserie', 'auto body')}."),
    ("Contractors", f"job sites and painting. See {A('construction', 'construction')}.")],
   [("tshirt-couleur", 2), ("tshirt-blanc", 2)],
   "Un garage de Saint-Hubert qui prend 2 sacs de couleur et 2 sacs de blanc",
   "A Saint-Hubert garage taking 2 coloured bags and 2 white bags",
   ["guide-garage-mois", "guide-teinture", "guide-deversement"],
   [("Saint-Hubert est-il livré?", "Oui, avec la zone Rive-Sud (codes postaux J3Y et J4T) : [feer] par commande, dès 4 sacs."),
    ("Puis-je commander un seul sac?", "Pour la livraison sur la Rive-Sud, c'est 4 sacs minimum. Pour 1 à 3 sacs : ramassage gratuit à Laval.")],
   [("Do you deliver to Saint-Hubert?", "Yes, with the South Shore zone (J3Y and J4T postal codes): [feer] per order, from 4 bags."),
    ("Can I order a single bag?", "South Shore delivery starts at 4 bags. For 1 to 3 bags: free pickup in Laval.")])

_p("ville-chateauguay", "Châteauguay", "rive-sud", BAGS,
   "/chiffons-guenilles-chateauguay/", "/en/rags-chateauguay/", ["construction", "plomberie-cvac", "entretien"],
   "Chiffons et guenilles à Châteauguay – livraison [fee]",
   "Guenilles recyclées pour les entrepreneurs, plombiers et équipes d'entretien de Châteauguay : sac de 25 lb dès 40 $, livraison [fee], dès 4 sacs.",
   "Rags in Châteauguay – delivery [fee]",
   "Recycled rags for contractors, plumbers and cleaning crews in Châteauguay: 25 lb bag from $40, delivery [fee], from 4 bags.",
   "Châteauguay, sur la Rive-Sud à l'ouest, est une grande ville résidentielle où travaillent beaucoup d'entrepreneurs en construction et rénovation, de plombiers, d'électriciens et d'équipes d'entretien, avec des commerces le long du boulevard Saint-Jean-Baptiste.",
   "Châteauguay, on the western South Shore, is a large residential city where many building and renovation contractors, plumbers, electricians and cleaning crews work, with shops along boulevard Saint-Jean-Baptiste.",
   "Pour les entrepreneurs de Châteauguay", "For Châteauguay contractors",
   [("Construction et rénovation", f"chantier, peinture, nettoyage final. Voir {A('construction', 'construction')}."),
    ("Plomberie et chauffage", f"raccords, huile, suie. Voir {A('plomberie-cvac', 'plomberie et CVAC')}."),
    ("Entretien ménager", f"ménage après travaux. Voir {A('entretien', 'entretien ménager')}.")],
   [("Construction and renovation", f"job site, painting, final cleanup. See {A('construction', 'construction')}."),
    ("Plumbing and heating", f"fittings, oil, soot. See {A('plomberie-cvac', 'plumbing and HVAC')}."),
    ("Cleaning", f"post-renovation cleanup. See {A('entretien', 'janitorial')}.")],
   [("tshirt-couleur", 4)],
   "Un plombier de Châteauguay qui prend 4 sacs de t-shirt couleur pour ses camions",
   "A Châteauguay plumber taking 4 bags of coloured T-shirt rags for the vans",
   ["guide-teinture", "guide-ranger", "guide-huileux"],
   [("Châteauguay est-elle dans votre zone?", "Oui (codes postaux J6J et J6K) : [feer] par commande, dès 4 sacs."),
    ("Les chiffons ont-ils des boutons?", "Non : boutons, fermetures éclair et coutures épaisses sont retirés au tri.")],
   [("Is Châteauguay in your zone?", "Yes (J6J and J6K postal codes): [feer] per order, from 4 bags."),
    ("Do the rags have buttons?", "No: buttons, zippers and thick seams are removed during sorting.")])

_p("ville-la-prairie-candiac", "La Prairie et Candiac", "rive-sud", SHOP,
   "/chiffons-guenilles-la-prairie-candiac/", "/en/rags-la-prairie-candiac/", ["usinage", "industrie", "soudure"],
   "Chiffons industriels à La Prairie et Candiac – livraison [fee]",
   "Chiffons d'essuyage pour les parcs industriels de Candiac et La Prairie : usinage, fabrication, entrepôts. Dès 40 $ le sac de 25 lb, livraison [fee], dès 4 sacs.",
   "Industrial rags in La Prairie and Candiac – delivery [fee]",
   "Wiping rags for the Candiac and La Prairie industrial parks: machining, fabrication, warehouses. From $40 per 25 lb bag, delivery [fee], from 4 bags.",
   "La Prairie et Candiac, sur la Rive-Sud près de l'autoroute 15 et de la 30, ont des parcs industriels actifs : usinage, fabrication métallique, alimentation, entrepôts et transport.",
   "La Prairie and Candiac, on the South Shore near highways 15 and 30, have active industrial parks: machining, metal fabrication, food processing, warehouses and transport.",
   "Pour les parcs industriels", "For the industrial parks",
   [("Usinage", f"huile de coupe et pièces. Voir {A('usinage', 'ateliers d’usinage')}."),
    ("Fabrication métallique", f"avant la soudure et la peinture. Voir {A('soudure', 'soudure')}."),
    ("Usines et entrepôts", f"maintenance. Voir {A('industrie', 'usines et industrie')}.")],
   [("Machining", f"cutting oil and parts. See {A('usinage', 'machine shops')}."),
    ("Metal fabrication", f"before welding and painting. See {A('soudure', 'welding')}."),
    ("Plants and warehouses", f"maintenance. See {A('industrie', 'factories and industry')}.")],
   [("tshirt-couleur", 4), ("tshirt-blanc", 1)],
   "Un atelier de fabrication de Candiac qui prend 4 sacs de couleur et 1 sac de blanc",
   "A Candiac fabrication shop taking 4 coloured bags and 1 white bag",
   ["guide-metal", "guide-solvants", "guide-souilles"],
   [("La Prairie et Candiac sont-elles livrées?", "Oui (codes postaux J5R) : zone Rive-Sud, [feer] par commande, dès 4 sacs."),
    ("Faites-vous des livraisons régulières?", "Oui : toutes les 2 semaines ou chaque mois, au même prix, avec facture.")],
   [("Do you deliver to La Prairie and Candiac?", "Yes (J5R postal codes): South Shore zone, [feer] per order, from 4 bags."),
    ("Do you do regular deliveries?", "Yes: every 2 weeks or every month, at the same price, with an invoice.")])


NAME_EN = {"ville-montreal-est": "Montréal-East and Pointe-aux-Trembles", "ville-ouest-ile": "Pointe-Claire and Dorval",
           "ville-centre-ville": "downtown Montréal (Ville-Marie)", "ville-la-prairie-candiac": "La Prairie and Candiac"}


def _en_name(pg, fr_name, en_name):
    """English pages read the English place name (the template uses one name for both languages)."""
    pg["city_en"] = en_name
    for f, v in pg["en"].items():
        if isinstance(v, str):
            pg["en"][f] = v.replace(fr_name, en_name)
        elif f == "faq":
            pg["en"][f] = [(q.replace(fr_name, en_name), a.replace(fr_name, en_name)) for q, a in v]
    pg["en"]["short"] = en_name[0].upper() + en_name[1:]
    return pg


def pages(all_pages):
    titles = {k: {l: p[l]["short"] for l in ("fr", "en")} for k, p in all_pages.items()}
    out = {d["key"]: LOC._page(d, titles) for d in M}
    for k, n in NAME_EN.items():
        _en_name(out[k], next(d["name"] for d in M if d["key"] == k), n)
    return out


MTL_KEYS = [d["key"] for d in M if d["zone"] == "montreal"]
SUD_KEYS = [d["key"] for d in M if d["zone"] == "rive-sud"]
LOCAL3_KEYS = MTL_KEYS + SUD_KEYS
NAMES = [d["name"] for d in M]
