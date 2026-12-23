"""Regional pages outside the online zones (bulk delivery from 1,000 lb): one unique block per region.

Each region gets its own economy paragraph, a worked 1,000 lb example (40 bags, prices from the price list,
delivery fee left to the quote), a reseller paragraph and two FAQ entries. Facts stay general (well-known
industries of the region); no client names, no invented fees.
"""
PRICE = {"c": 40, "b": 64}
NAME = {"fr": {"c": "t-shirt couleur", "b": "t-shirt blanc"}, "en": {"c": "coloured T-shirt", "b": "white T-shirt"}}

R = {
 "ville-quebec": dict(
  h_fr="L'économie de la région de Québec", h_en="The Québec City area economy",
  eco_fr="La région de Québec vit beaucoup des services et de l'administration publique, mais elle a aussi des parcs industriels actifs à Sainte-Foy, à Saint-Augustin-de-Desmaures et à Lévis, un port, et le chantier naval de Lévis. Ce sont les garages, les entreprises d'entretien d'immeubles et les ateliers de ces parcs qui consomment le plus de chiffons.",
  eco_en="The Québec City area relies heavily on services and public administration, but it also has active industrial parks in Sainte-Foy, Saint-Augustin-de-Desmaures and Lévis, a port, and the Lévis shipyard. Garages, building maintenance companies and the shops in those parks use the most rags.",
  ex=[("c", 30), ("b", 10)], who_fr="Une entreprise d'entretien d'immeubles de Québec qui fait sa réserve pour plusieurs mois", who_en="A Québec City building maintenance company stocking up for several months",
  dist_fr="À 250 km, une livraison de 1 000 lb est rentable surtout pour un distributeur de produits d'entretien ou une entreprise à plusieurs sites qui répartit les sacs entre ses équipes.",
  dist_en="At 250 km, a 1,000 lb delivery makes most sense for a janitorial supply distributor or a multi-site company that splits the bags between its crews.",
  faq_fr=[("Livrez-vous aussi Lévis et la Rive-Sud de Québec?", "Oui, aux mêmes conditions : 1 000 lb par livraison, frais selon l'adresse, indiqués dans la soumission."),
          ("Combien de temps 1 000 lb durent-ils pour une équipe d'entretien?", "Cela dépend de la taille de l'équipe. Notre calculateur donne une estimation en mois à partir de votre consommation actuelle.")],
  faq_en=[("Do you also deliver to Lévis and the South Shore of Québec City?", "Yes, on the same terms: 1,000 lb per delivery, fee based on the address, shown in the quote."),
          ("How long does 1,000 lb last for a cleaning crew?", "It depends on the crew size. Our calculator estimates it in months from your current usage.")]),
 "ville-sherbrooke": dict(
  h_fr="L'économie de l'Estrie", h_en="The Eastern Townships economy",
  eco_fr="Sherbrooke est la capitale de l'Estrie, avec un grand parc industriel régional, des usines de fabrication, des ateliers de métal et beaucoup d'entreprises de services autour des universités et des hôpitaux. Magog et les petites villes voisines ajoutent des ateliers et des garages.",
  eco_en="Sherbrooke is the capital of the Eastern Townships, with a large regional industrial park, manufacturing plants, metal shops and many service businesses around its universities and hospitals. Magog and the nearby towns add workshops and garages.",
  ex=[("c", 35), ("b", 5)], who_fr="Une usine du parc industriel de Sherbrooke qui commande pour sa maintenance", who_en="A Sherbrooke industrial park plant ordering for its maintenance",
  dist_fr="Un distributeur de l'Estrie peut revendre nos sacs aux garages et ateliers de la région : le prix distributeur dès 50 sacs (31 $ couleur, 54 $ t-shirt blanc) s'applique en ramassage à Laval.",
  dist_en="An Eastern Townships distributor can resell our bags to garages and shops in the region: the distributor price from 50 bags ($31 coloured, $54 white T-shirt) applies with pickup in Laval.",
  faq_fr=[("Livrez-vous Magog et Granby dans la même tournée?", "Si l'adresse de livraison est unique et la commande atteint 1 000 lb, oui. Pour plusieurs adresses, demandez une soumission."),
          ("Quel chiffon pour un atelier de métal?", "Le t-shirt couleur pour l'huile de coupe et la graisse; le blanc pour essuyer les pièces finies avant la peinture.")],
  faq_en=[("Can Magog and Granby be on the same run?", "If there is one delivery address and the order reaches 1,000 lb, yes. For several addresses, ask for a quote."),
          ("Which rag for a metal shop?", "Coloured T-shirt rags for cutting oil and grease; white for wiping finished parts before painting.")]),
 "ville-trois-rivieres": dict(
  h_fr="L'industrie en Mauricie et à Bécancour", h_en="Industry in Mauricie and Bécancour",
  eco_fr="La Mauricie a une longue histoire industrielle, des pâtes et papiers à la métallurgie. Le parc industriel et portuaire de Bécancour, de l'autre côté du fleuve, regroupe de grandes usines de chimie et d'aluminium. La maintenance de ces installations demande des chiffons en volume.",
  eco_en="Mauricie has a long industrial history, from pulp and paper to metalworking. The Bécancour industrial and port park, across the river, has large chemical and aluminium plants. Maintaining those facilities takes rags in volume.",
  ex=[("c", 40)], who_fr="Un sous-traitant en maintenance industrielle de Bécancour", who_en="A Bécancour industrial maintenance contractor",
  dist_fr="Pour les arrêts d'usine, plusieurs livraisons de 1 000 lb peuvent être planifiées d'avance, avec une facture par livraison.",
  dist_en="For plant shutdowns, several 1,000 lb deliveries can be planned ahead, with one invoice per delivery.",
  faq_fr=[("Pouvez-vous livrer pour un arrêt d'usine à Bécancour?", "Oui. Donnez la date, la quantité et l'adresse de réception dans votre demande de soumission."),
          ("Les chiffons conviennent-ils aux solvants?", "Le coton recyclé convient à la plupart des solvants courants. Les chiffons souillés doivent être entreposés dans un contenant métallique fermé.")],
  faq_en=[("Can you deliver for a plant shutdown in Bécancour?", "Yes. Give the date, quantity and receiving address in your quote request."),
          ("Do the rags handle solvents?", "Recycled cotton suits most common solvents. Soiled rags must be stored in a closed metal container.")]),
 "ville-gatineau": dict(
  h_fr="L'économie de l'Outaouais", h_en="The Outaouais economy",
  eco_fr="Gatineau compte beaucoup de bureaux et d'immeubles publics, donc beaucoup d'entreprises d'entretien ménager et de gestion d'immeubles. La construction, les garages et les commerces le long des grands boulevards complètent la demande.",
  eco_en="Gatineau has many offices and public buildings, so many cleaning and property management companies. Construction, garages and the businesses along the main boulevards add to the demand.",
  ex=[("c", 25), ("b", 15)], who_fr="Une compagnie d'entretien ménager de Gatineau qui entretient des immeubles de bureaux", who_en="A Gatineau cleaning company looking after office buildings",
  dist_fr="Le t-shirt blanc est populaire auprès des équipes d'entretien de bureaux : il ne déteint pas sur les surfaces et laisse peu de peluches sur les vitres.",
  dist_en="White T-shirt rags are popular with office cleaning crews: they don't bleed onto surfaces and leave little lint on glass.",
  faq_fr=[("Livrez-vous en Ontario, à Ottawa?", "Pour l'Ontario, nous travaillons avec des distributeurs, dès 50 sacs, transport soumis par commande. Voir notre page fournisseur au Canada."),
          ("Quel chiffon pour les vitres de bureaux?", "Le t-shirt blanc, mince et peu pelucheux. Voir notre guide sur les chiffons pour vitres et inox.")],
  faq_en=[("Do you deliver to Ottawa, Ontario?", "For Ontario we work with distributors, from 50 bags, with freight quoted per order. See our Canada supplier page."),
          ("Which rag for office glass?", "White T-shirt rags, thin and low-lint. See our guide to rags for glass and stainless steel.")]),
 "ville-saint-jean": dict(
  h_fr="L'économie du Haut-Richelieu", h_en="The Haut-Richelieu economy",
  eco_fr="Saint-Jean-sur-Richelieu a plusieurs parcs industriels avec des usines de fabrication, de l'aéronautique, de l'agroalimentaire et du transport, et une base militaire. Autour, le Haut-Richelieu est agricole : fermes, machinerie et garages ruraux.",
  eco_en="Saint-Jean-sur-Richelieu has several industrial parks with manufacturing, aerospace, food processing and trucking, plus a military base. Around it, the Haut-Richelieu is farm country: farms, machinery and rural garages.",
  ex=[("c", 32), ("b", 8)], who_fr="Un fabricant du parc industriel de Saint-Jean", who_en="A manufacturer in the Saint-Jean industrial park",
  dist_fr="Les fermes et concessionnaires de machinerie agricole du Haut-Richelieu peuvent regrouper une commande de 1 000 lb livrée à une seule adresse.",
  dist_en="Farms and farm equipment dealers in the Haut-Richelieu can group a 1,000 lb order delivered to a single address.",
  faq_fr=[("Saint-Jean est à 55 km : pourquoi un minimum de 1 000 lb?", "Saint-Jean est hors de nos zones de livraison en ligne (Laval, Montréal, Rive-Sud, Rive-Nord). Le ramassage gratuit à Laval reste possible dès 1 sac."),
          ("Avez-vous des chiffons pour la machinerie agricole?", "Oui : le t-shirt couleur pour l'huile et la graisse. Voir notre page fermes et machinerie agricole.")],
  faq_en=[("Saint-Jean is 55 km away: why a 1,000 lb minimum?", "Saint-Jean is outside our online delivery zones (Laval, Montréal, South Shore, North Shore). Free pickup in Laval is still possible from 1 bag."),
          ("Do you have rags for farm machinery?", "Yes: coloured T-shirt rags for oil and grease. See our farms and farm machinery page.")]),
 "ville-saint-hyacinthe": dict(
  h_fr="La technopole agroalimentaire", h_en="Québec's agri-food hub",
  eco_fr="Saint-Hyacinthe est un grand centre agroalimentaire du Québec : usines de transformation alimentaire, recherche, équipements agricoles et services aux fermes de la région maskoutaine. Les usines alimentaires ont besoin de chiffons propres pour l'entretien des équipements.",
  eco_en="Saint-Hyacinthe is one of Québec's main agri-food centres: food processing plants, research, farm equipment and services to the farms of the Maskoutains region. Food plants need clean rags for equipment upkeep.",
  ex=[("b", 20), ("c", 20)], who_fr="Une usine de transformation alimentaire de Saint-Hyacinthe", who_en="A Saint-Hyacinthe food processing plant",
  dist_fr="Nos chiffons sont lavés à l'eau chaude et traités à la chaleur, mais ce sont des chiffons recyclés : pour un contact direct avec les aliments, suivez les règles de votre programme de salubrité.",
  dist_en="Our rags are washed in hot water and heat-treated, but they are recycled rags: for direct food contact, follow your food safety program's rules.",
  faq_fr=[("Les chiffons peuvent-ils servir en usine alimentaire?", "Oui pour l'entretien des équipements, des planchers et des zones techniques. Pour le contact direct avec les aliments, suivez votre programme de salubrité."),
          ("Livrez-vous les fermes autour de Saint-Hyacinthe?", "Oui, dès 1 000 lb à une même adresse. Plusieurs fermes peuvent regrouper leur commande.")],
  faq_en=[("Can the rags be used in a food plant?", "Yes for equipment, floors and technical areas. For direct food contact, follow your food safety program."),
          ("Do you deliver to farms around Saint-Hyacinthe?", "Yes, from 1,000 lb to one address. Several farms can group their order.")]),
 "ville-vaudreuil": dict(
  h_fr="Un carrefour logistique", h_en="A logistics crossroads",
  eco_fr="Vaudreuil-Dorion et Vaudreuil-Soulanges sont au croisement des autoroutes 20, 30 et 40 : de grands entrepôts, des centres de distribution, des entreprises de transport et des parcs industriels s'y sont installés. Quais, chariots élévateurs et flottes de camions consomment beaucoup de chiffons.",
  eco_en="Vaudreuil-Dorion and Vaudreuil-Soulanges sit where highways 20, 30 and 40 meet: large warehouses, distribution centres, trucking companies and industrial parks have settled there. Docks, forklifts and truck fleets use a lot of rags.",
  ex=[("c", 40)], who_fr="Un centre de distribution de Vaudreuil-Dorion pour l'entretien des chariots et des quais", who_en="A Vaudreuil-Dorion distribution centre for forklift and dock upkeep",
  dist_fr="Un entrepôt reçoit déjà des palettes : une livraison de 1 000 lb (40 sacs) s'intègre facilement à la réception.",
  dist_en="A warehouse already receives pallets: a 1,000 lb delivery (40 bags) fits easily into receiving.",
  faq_fr=[("Vaudreuil-Dorion est-elle dans la zone Montréal?", "Non : elle est hors de l'île, donc livrée dès 1 000 lb. L'Ouest-de-l'Île (Pointe-Claire, Dorval) est dans la zone Montréal, dès 4 sacs."),
          ("Quel chiffon pour une flotte de camions?", "Le t-shirt couleur à 40 $ le sac : il absorbe l'huile et la graisse courantes.")],
  faq_en=[("Is Vaudreuil-Dorion in the Montréal zone?", "No: it's off the island, so delivery starts at 1,000 lb. The West Island (Pointe-Claire, Dorval) is in the Montréal zone, from 4 bags."),
          ("Which rag for a truck fleet?", "Coloured T-shirt rags at $40 per bag: they soak up everyday oil and grease.")]),
 "ville-joliette": dict(
  h_fr="L'économie de Lanaudière", h_en="The Lanaudière economy",
  eco_fr="Joliette est le centre de Lanaudière : fabrication, transformation du bois et du métal, agriculture et beaucoup de garages et d'entrepreneurs qui servent les municipalités de la région.",
  eco_en="Joliette is the hub of Lanaudière: manufacturing, wood and metal processing, farming, and many garages and contractors serving the region's towns.",
  ex=[("c", 30), ("b", 10)], who_fr="Un atelier de fabrication de Joliette", who_en="A Joliette fabrication shop",
  dist_fr="Plus près de Laval, Repentigny, Terrebonne et Mascouche sont dans notre zone Rive-Nord : livraison dès 32 $, dès 4 sacs.",
  dist_en="Closer to Laval, Repentigny, Terrebonne and Mascouche are in our North Shore zone: delivery from $32, from 4 bags.",
  faq_fr=[("Pourquoi Repentigny est-elle livrée dès 4 sacs et pas Joliette?", "Repentigny est dans la zone Rive-Nord (dès 32 $ dès 4 sacs). Joliette est plus loin : livraison dès 1 000 lb ou ramassage gratuit à Laval."),
          ("Avez-vous des chiffons pour l'ébénisterie?", "Oui : le t-shirt blanc pour la teinture, le vernis et l'huile, sans transfert de couleur.")],
  faq_en=[("Why does Repentigny get delivery from 4 bags but not Joliette?", "Repentigny is in the North Shore zone (from $32 from 4 bags). Joliette is farther: delivery from 1,000 lb, or free pickup in Laval."),
          ("Do you have rags for woodworking?", "Yes: white T-shirt rags for stain, varnish and oil, with no colour transfer.")]),
 "ville-granby": dict(
  h_fr="L'industrie de Granby", h_en="Granby's industry",
  eco_fr="Granby a un grand parc industriel, avec notamment des usines de plastique, de caoutchouc, de métal et d'alimentation, et beaucoup de petites entreprises manufacturières. La maintenance et la production y utilisent des chiffons tous les jours.",
  eco_en="Granby has a large industrial park with plastics, rubber, metal and food plants, and many small manufacturers. Maintenance and production there use rags every day.",
  ex=[("c", 28), ("b", 12)], who_fr="Une usine de plastique de Granby", who_en="A Granby plastics plant",
  dist_fr="Pour les moules et les pièces moulées, le t-shirt blanc évite de laisser de la couleur sur les surfaces.",
  dist_en="For moulds and moulded parts, white T-shirt rags avoid leaving colour on surfaces.",
  faq_fr=[("Quel chiffon pour essuyer des moules?", "Le t-shirt blanc : coton mince, sans transfert de couleur et peu pelucheux."),
          ("Plusieurs usines du parc peuvent-elles commander ensemble?", "Oui, si la livraison se fait à une seule adresse et totalise 1 000 lb.")],
  faq_en=[("Which rag for wiping moulds?", "White T-shirt rags: thin cotton, no colour transfer, little lint."),
          ("Can several plants in the park order together?", "Yes, if delivery goes to one address and totals 1,000 lb.")]),
 "ville-drummondville": dict(
  h_fr="Un pôle manufacturier", h_en="A manufacturing hub",
  eco_fr="Drummondville, au croisement des autoroutes 20 et 55, est l'une des villes les plus industrielles du Centre-du-Québec : des centaines d'entreprises manufacturières, du transport et de la logistique, dans plusieurs parcs industriels.",
  eco_en="Drummondville, where highways 20 and 55 meet, is one of the most industrial cities in Centre-du-Québec: hundreds of manufacturers, trucking and logistics, across several industrial parks.",
  ex=[("c", 36), ("b", 4)], who_fr="Un manufacturier de Drummondville", who_en="A Drummondville manufacturer",
  dist_fr="Avec autant d'usines, un distributeur local de fournitures industrielles peut revendre nos sacs : prix distributeur dès 50 sacs, en ramassage à Laval.",
  dist_en="With so many plants, a local industrial supply distributor can resell our bags: distributor price from 50 bags, with pickup in Laval.",
  faq_fr=[("Vendez-vous aux distributeurs de Drummondville?", "Oui : dès 50 sacs, 31 $ couleur et 54 $ t-shirt blanc, en ramassage à Laval. Voir notre page guenilles en gros."),
          ("Faites-vous des livraisons régulières?", "Oui, par livraisons de 1 000 lb planifiées d'avance, avec facture.")],
  faq_en=[("Do you sell to Drummondville distributors?", "Yes: from 50 bags, $31 coloured and $54 white T-shirt, with pickup in Laval. See our wholesale rags page."),
          ("Do you do regular deliveries?", "Yes, as 1,000 lb deliveries planned ahead, with an invoice.")]),
 "ville-victoriaville": dict(
  h_fr="Le meuble et le bois des Bois-Francs", h_en="Furniture and wood in the Bois-Francs",
  eco_fr="Victoriaville et les Bois-Francs sont connus pour la fabrication de meubles et la transformation du bois, avec aussi des ateliers de métal et de l'agroalimentaire. La teinture et la finition du bois demandent des chiffons blancs.",
  eco_en="Victoriaville and the Bois-Francs are known for furniture making and wood processing, along with metal shops and food processing. Staining and wood finishing call for white rags.",
  ex=[("b", 25), ("c", 15)], who_fr="Une fabrique de meubles de Victoriaville", who_en="A Victoriaville furniture maker",
  dist_fr="Les chiffons imbibés d'huile de finition peuvent s'enflammer seuls : étalez-les à plat pour sécher ou mettez-les dans un contenant métallique fermé.",
  dist_en="Rags soaked with finishing oil can ignite on their own: lay them flat to dry or put them in a closed metal container.",
  faq_fr=[("Quel chiffon pour teindre ou vernir des meubles?", "Le t-shirt blanc, sans transfert de couleur. Voir notre guide sur le meilleur chiffon pour teindre le bois."),
          ("Les chiffons d'huile de finition sont-ils dangereux?", "Oui, ils peuvent s'enflammer spontanément. Voir notre guide sur le risque d'incendie des chiffons huileux.")],
  faq_en=[("Which rag for staining or varnishing furniture?", "White T-shirt rags, with no colour transfer. See our guide to the best rag for staining wood."),
          ("Are finishing-oil rags dangerous?", "Yes, they can self-ignite. See our guide on the fire risk of oily rags.")]),
 "ville-saguenay": dict(
  h_fr="Aluminium et forêt au Saguenay", h_en="Aluminium and forestry in Saguenay",
  eco_fr="Le Saguenay–Lac-Saint-Jean est une grande région de l'aluminium et de la forêt : alumineries, usines de pâtes et papiers, scieries, port et beaucoup de sous-traitants en maintenance industrielle.",
  eco_en="Saguenay–Lac-Saint-Jean is a major aluminium and forestry region: smelters, pulp and paper mills, sawmills, a port and many industrial maintenance contractors.",
  ex=[("c", 40)], who_fr="Un sous-traitant en maintenance industrielle du Saguenay", who_en="A Saguenay industrial maintenance contractor",
  dist_fr="À 460 km, le transport compte : regrouper plusieurs mois de consommation dans une livraison de 1 000 lb ou plus est le plus économique.",
  dist_en="At 460 km, freight matters: grouping several months of usage into one delivery of 1,000 lb or more is the most economical.",
  faq_fr=[("Livrez-vous au Lac-Saint-Jean?", "Oui, dès 1 000 lb à une même adresse; les frais selon la distance sont indiqués dans la soumission."),
          ("Quel chiffon pour la maintenance d'une aluminerie ou d'une usine?", "Le t-shirt couleur pour l'huile et la graisse. Voir notre page usines et industrie lourde.")],
  faq_en=[("Do you deliver to Lac-Saint-Jean?", "Yes, from 1,000 lb to one address; the distance-based fee is shown in the quote."),
          ("Which rag for smelter or plant maintenance?", "Coloured T-shirt rags for oil and grease. See our factories and heavy industry page.")]),
 "ville-sorel-tracy": dict(
  h_fr="Métallurgie et port à Sorel-Tracy", h_en="Metalworking and port in Sorel-Tracy",
  eco_fr="Sorel-Tracy, au confluent du Richelieu et du Saint-Laurent, est une ville de métallurgie et de fabrication lourde, avec un port et une longue tradition de construction navale. Soudure, usinage et maintenance y utilisent beaucoup de chiffons.",
  eco_en="Sorel-Tracy, where the Richelieu meets the St. Lawrence, is a metalworking and heavy fabrication town, with a port and a long shipbuilding tradition. Welding, machining and maintenance there use a lot of rags.",
  ex=[("c", 34), ("b", 6)], who_fr="Un atelier de soudure et de fabrication de Sorel-Tracy", who_en="A Sorel-Tracy welding and fabrication shop",
  dist_fr="Les ateliers voisins peuvent regrouper leur commande pour atteindre 1 000 lb à une seule adresse.",
  dist_en="Neighbouring shops can group their order to reach 1,000 lb at one address.",
  faq_fr=[("Quel chiffon pour la soudure?", "Le t-shirt couleur pour dégraisser avant et nettoyer après la soudure. Voir notre page soudure et fabrication."),
          ("Livrez-vous Contrecœur et Saint-Joseph-de-Sorel?", "Oui, dès 1 000 lb à une même adresse.")],
  faq_en=[("Which rag for welding?", "Coloured T-shirt rags to degrease before and clean up after welding. See our welding and fabrication page."),
          ("Do you deliver to Contrecœur and Saint-Joseph-de-Sorel?", "Yes, from 1,000 lb to one address.")]),
}


def _money(v, lang): return f"{v:,.0f} $".replace(",", " ") if lang == "fr" else f"${v:,.0f}"


def block(key, lang):
    d = R[key]; fr = lang == "fr"
    bags = sum(q for _, q in d["ex"]); goods = sum(PRICE[p] * q for p, q in d["ex"])
    parts = " + ".join(f"{q} × {_money(PRICE[p], lang)} ({NAME[lang][p]})" for p, q in d["ex"])
    if fr:
        lb = f"{bags * 25:,}".replace(",", " ")
        ex = (f"<p>{d['who_fr']} : {parts} = <b>{_money(goods, lang)} avant taxes</b> pour {bags} sacs ({lb} lb), "
              f"plus les frais de livraison indiqués dans la soumission. Exemple de calcul seulement.</p>")
        return f"<h2>{d['h_fr']}</h2>\n<p>{d['eco_fr']}</p>\n<h2>Exemple de commande de 1 000 lb</h2>\n{ex}\n<p>{d['dist_fr']}</p>"
    ex = (f"<p>{d['who_en']}: {parts} = <b>{_money(goods, lang)} before tax</b> for {bags} bags ({bags * 25:,} lb), "
          f"plus the delivery fee shown in the quote. Example calculation only.</p>")
    return f"<h2>{d['h_en']}</h2>\n<p>{d['eco_en']}</p>\n<h2>Example 1,000 lb order</h2>\n{ex}\n<p>{d['dist_en']}</p>"
