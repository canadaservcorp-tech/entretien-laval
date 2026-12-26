# Site content. Placeholders: {{page-key}} or {{page-key#anchor}} -> URL in the page's language,
# [pack] / [packs] -> packaging unit.
SITE = "https://entretienlaval.ca"
EMAIL = "info@entretienlaval.ca"
PACK = {"fr": ("sac de 25 lb", "sacs de 25 lb"), "en": ("25 lb bag", "25 lb bags")}
GOOGLE_SITE_VERIFICATION = ""  # paste the token from Search Console > Settings > Ownership > HTML tag
INDEXNOW_KEY = "7c1e4b9a2d6f4e0b8a35c9d1f2e7b604"

# Supplier facts for purchasing departments and procurement AI agents (/fournisseur.json, /fiche-fournisseur/,
# MCP tool supplier_profile). Real facts only: nothing here may be invented (no insurance, certification or credit terms).
SUPPLIER = {
    "legal_name": "Entretien Laval",
    "brand": "Chiffons ÉCO (ECO Rags)",
    "neq": "2280629637",
    "gst": "78313 2566 RT0001",
    "qst": "40 5402 5241 TQ0001",
    "address": {"street": "1355 boul. Le Corbusier, app. 309", "city": "Laval", "province": "QC", "postal_code": "H7N 0G4", "country": "CA"},
    "unspsc": {"code": "47131501", "name": "Rags"},
    "languages": ["fr", "en"],
    "fr": {
        "what": "Chiffons d’essuyage recyclés en coton (guenilles), sacs de 25 lb (11,3 kg), lavés à l’eau chaude et traités à la chaleur, emballés à Laval.",
        "payment_methods": ["Commande en ligne : PayPal ou carte de crédit", "Virement Interac (écrivez à info@entretienlaval.ca)", "Virement bancaire (coordonnées sur la facture)"],
        "payment_terms": "Commande en ligne : payée à la commande. Commande sur soumission : payée d'avance et livrée dans les 5 jours suivant le paiement.",
        "invoice": "Facture d’entreprise enregistrée au Québec, avec TPS (5 %) et TVQ (9,975 %).",
        "minimums": ["En ligne : 4 à 10 sacs (livraison seulement)",
                     "Plus de 10 sacs : sur soumission", "Ailleurs au Québec : dès 1 000 lb (40 sacs) par livraison",
                     "Distributeurs (Canada) : dès 50 sacs, 31 $ couleur / 54 $ t-shirt blanc le sac, transport sur soumission"],
        "not_published": "Certificat d’assurance, certifications et conditions de crédit : non publiés. Écrivez à info@entretienlaval.ca.",
    },
    "en": {
        "what": "Recycled cotton wiping rags (shop rags) in 25 lb (11.3 kg) bags, washed in hot water and heat-treated, packed in Laval, Québec.",
        "payment_methods": ["Online order: PayPal or credit card", "Interac e-Transfer (write to info@entretienlaval.ca)", "Bank transfer (details on the invoice)"],
        "payment_terms": "Online order: paid when ordering. Quoted order: paid upfront, delivered within 5 days of payment.",
        "invoice": "Invoice from a business registered in Québec, with GST (5 %) and QST (9.975 %).",
        "minimums": ["Online: 4 to 10 bags (delivery only)",
                     "More than 10 bags: by quote", "Elsewhere in Québec: from 1,000 lb (40 bags) per delivery",
                     "Distributors (Canada): from 50 bags, $31 coloured / $54 white T-shirt per bag, freight by quote"],
        "not_published": "Insurance certificate, certifications and credit terms: not published. Write to info@entretienlaval.ca.",
    },
}

PRODUCTS = [
    {"id": "tshirt-couleur", "price": 40, "page": "couleur",
     "fr": ("Chiffons t-shirt couleur", "T-SHIRT · COULEUR", "Notre plus populaire. Jersey de coton doux et très absorbant, pour l'usage général."),
     "en": ("Coloured T-shirt rags", "T-SHIRT · COLOURED", "Our most popular. Soft, very absorbent cotton jersey for general use.")},
    {"id": "ratine-couleur", "price": 40, "page": "couleur",
     "fr": ("Chiffons ratine couleur", "RATINE · COULEUR", "Tissu éponge épais et très résistant. Pour l'huile, la graisse et les gros dégâts."),
     "en": ("Coloured terry rags", "TERRY · COLOURED", "Thick, tough terry cloth. For oil, grease and big spills.")},
    {"id": "ratine-blanc", "price": 50, "page": "blancs",
     "fr": ("Chiffons ratine blanc", "RATINE · BLANC", "Ratine blanche de qualité supérieure, sans transfert de couleur."),
     "en": ("White terry rags", "TERRY · WHITE", "Premium white terry cloth, no colour transfer.")},
    {"id": "tshirt-blanc", "price": 64, "page": "blancs",
     "fr": ("Chiffons t-shirt blanc", "T-SHIRT · BLANC", "Coton blanc sans transfert de couleur : finition, peinture et surfaces délicates."),
     "en": ("White T-shirt rags", "T-SHIRT · WHITE", "White cotton, no colour transfer: finishing, painting and delicate surfaces.")},
]

import content_order as O  # after PRODUCTS: content_order reads it

CITIES = ["Laval", "Montréal", "Longueuil", "Terrebonne", "Blainville", "Boisbriand", "Rive-Nord", "Rive-Sud"]

TERMS = {
 "fr": [("Prix avant taxes", "TPS et TVQ en sus, facture d'entreprise enregistrée."),
        ("Livraison à votre adresse", "Laval : dès 15 $, dès 4 sacs. Montréal : dès 18 $, dès 4 sacs. Rive-Nord : dès 32 $, Rive-Sud : dès 46 $, dès 4 sacs."),
        ("Hors Laval, Montréal, Rive-Sud et Rive-Nord", "Minimum de 1 000 lb (40 sacs) par livraison."),
        ("Aucune quantité maximale", "Commande payée d'avance et livrée dans les 5 jours suivant le paiement.")],
 "en": [("Prices before tax", "GST and QST extra, invoiced by a registered business."),
        ("Delivered to your address", "Laval: from $15, from 4 bags. Montréal: from $18, from 4 bags. North Shore: from $32, South Shore: from $46, from 4 bags."),
        ("Outside Laval, Montréal, the South Shore and the North Shore", "1,000 lb minimum (40 bags) per delivery."),
        ("No maximum quantity", "Order paid upfront and delivered within 5 days of payment.")],
}

UI = {
 "fr": {"home": "Accueil", "wa_fab": "Courriel", "skip": "Aller au contenu", "menu": "Menu",
        "quote": "Demander une soumission", "order": "Commander", "order_go": "Choisir mes sacs", "sectors": "Secteurs", "products": "Produits",
        "guides": "Guides", "info": "Infos", "more": "En savoir plus →", "read": "Lire le guide →",
        "faq_h": "Questions fréquentes", "related": "À voir aussi", "prices_h": "Prix par [pack]",
        "prices_note": "Prix avant taxes. Livraison selon l'emplacement.", "see_all_faq": "Toutes les questions →",
        "cta_h": "Besoin de chiffons pour votre entreprise?", "cta_p": "Soumission rapide, échantillons sur demande, livraison à votre adresse.",
        "foot_tag": "Chiffons d'essuyage en textiles recyclés, triés et conditionnés à Laval, Québec.",
        "nav_label": "Navigation principale", "lang_name": "English", "crumbs": "Fil d'Ariane",
        "updated": "Mis à jour", "unit": "/ [pack] (11,3 kg)", "delivery_to": "Livraison :"},
 "en": {"home": "Home", "wa_fab": "Email", "skip": "Skip to content", "menu": "Menu",
        "quote": "Request a quote", "order": "Order", "order_go": "Choose my bags", "sectors": "Industries", "products": "Products",
        "guides": "Guides", "info": "Info", "more": "Learn more →", "read": "Read the guide →",
        "faq_h": "Frequently asked questions", "related": "See also", "prices_h": "Price per [pack]",
        "prices_note": "Prices before tax. Delivery depends on location.", "see_all_faq": "All questions →",
        "cta_h": "Need rags for your business?", "cta_p": "Fast quote, samples on request, delivered to your address.",
        "foot_tag": "Wiping rags made from recycled textiles, sorted and packed in Laval, Québec.",
        "nav_label": "Main navigation", "lang_name": "Français", "crumbs": "Breadcrumb",
        "updated": "Updated", "unit": "/ [pack] (11.3 kg)", "delivery_to": "Delivery:"},
}

NAV = {
 "fr": [("Produits", "home#produits"), ("Secteurs", "secteurs"), ("En gros", "gros"), ("Livraison", "livraison"), ("Guides", "guides"), ("FAQ", "faq")],
 "en": [("Products", "home#produits"), ("Industries", "secteurs"), ("Wholesale", "gros"), ("Delivery", "livraison"), ("Guides", "guides"), ("FAQ", "faq")],
}

SECTOR_KEYS = ["garage", "peinture", "entretien", "construction", "restauration", "industrie", "gros"]

# ---------------- FAQ (shared: /faq/ page, first 6 on homepage) ----------------
FAQ = {
 "fr": [
  ("Où acheter des guenilles en gros à Laval?", "Chez Entretien Laval (Chiffons ÉCO) : guenilles et chiffons d'essuyage en coton recyclé, lavés et traités à la chaleur contre les punaises, en [packs]. 40 $ couleur, 64 $ t-shirt blanc, avant taxes. Livraison à Laval dès 4 sacs (dès 15 $), à Montréal dès 4 sacs (dès 18 $). Voir <a href=\"{{gros}}\">guenilles en gros</a>."),
  ("Combien coûte un sac de chiffons de 25 lb?", "40 $ le [pack] pour le t-shirt couleur et 64 $ pour le t-shirt blanc, avant taxes (ratine : 40 $ en couleur, 50 $ en blanc). La livraison est en sus et dépend de votre emplacement. Voir <a href=\"{{home#produits}}\">les produits</a>."),
  ("Qu'y a-t-il dans un [pack]?", "25 lb de chiffons de coton recyclé d'un seul type : t-shirt blanc ou t-shirt couleur (ratine : 40 $ en couleur, 50 $ en blanc). Les chiffons sont lavés, triés et traités à la chaleur contre les punaises de lit."),
  ("Quelle est la différence entre ratine et t-shirt?", "Le t-shirt (jersey) est mince, doux et souple : idéal pour l'usage général, les mains et les surfaces délicates. La ratine (tissu éponge) est plus épaisse. Ratine : 40 $ en couleur, 50 $ en blanc; prenez le t-shirt couleur ou blanc à la place."),
  ("Blanc ou couleur?", "Le blanc ne transfère pas de couleur : pour la peinture, la finition, le vernis et les surfaces claires. La couleur coûte moins cher et convient à l'essuyage de tous les jours au garage, à l'atelier et sur les chantiers."),
  ("Livrez-vous? Où?", "Oui, à votre adresse : Laval, Montréal, Longueuil, Terrebonne, Blainville, Boisbriand et le reste du Grand Montréal. Ailleurs au Québec, nous livrons à partir de 1 000 lb par livraison. Les frais dépendent de l'emplacement. Voir <a href=\"{{livraison}}\">la livraison</a>."),
  ("Livrez-vous ailleurs au Canada?", "Oui, aux distributeurs seulement : minimum 50 sacs à 31 $ couleur et 54 $ t-shirt blanc, transport sur soumission. Voir <a href=\"{{canada}}\">fournisseur de chiffons au Canada</a>."),
  ("Comment commander?", "Remplissez le <a href=\"{{home#devis}}\">formulaire de soumission</a> ou écrivez à info@entretienlaval.ca. La commande est payée d'avance et livrée dans les 5 jours suivant le paiement."),
  ("Y a-t-il un minimum de commande?", "Oui : 4 sacs pour une livraison à Laval (dès 15 $), à Montréal (dès 18 $), sur la Rive-Nord (dès 32 $) ou la Rive-Sud (dès 46 $). Hors Laval, Montréal, Rive-Sud et Rive-Nord, le minimum est de 1 000 lb (40 sacs) par livraison. Nous n'offrons pas le ramassage."),
  ("Les chiffons sont-ils propres?", "Oui. Nous retirons le métal, les boutons et les fermetures éclair, puis chaque lot est lavé à l'eau chaude, traité à la chaleur contre les punaises de lit, coupé en morceaux prêts à utiliser et emballé à Laval. Ils sentent bon."),
  ("Offrez-vous des échantillons?", "Oui, sur demande, pour vérifier la qualité et le format avant une première commande."),
  ("Pouvez-vous livrer automatiquement chaque mois?", "Oui. Choisissez la quantité et le rythme (toutes les 2 semaines ou chaque mois) et nous livrons sans que vous ayez à appeler, au même prix, payé à la livraison avec facture. Vous changez ou arrêtez quand vous voulez, par courriel."),
  ("Avez-vous un programme de parrainage?", "Oui. Quand une entreprise que vous nous recommandez paie sa première commande, vous recevez 1 sac de 25 lb couleur gratuit à votre prochaine livraison."),
  ("Pouvez-vous fournir de grandes quantités?", "Oui, il n'y a pas de quantité maximale. Nous approvisionnons aussi les distributeurs sanitaires et les fournisseurs industriels. Voir <a href=\"{{gros}}\">guenilles en gros</a>."),
  ("Recevrai-je une facture avec taxes?", "Oui. Entretien Laval est une entreprise enregistrée au Québec (NEQ 2280629637, TPS et TVQ). Les prix affichés sont avant taxes."),
  ("Peut-on utiliser les chiffons avec de l'huile ou des solvants?", "Oui, le coton absorbe l'huile, la graisse et les solvants. Après usage, rangez les chiffons imbibés dans un contenant métallique fermé : voir notre guide <a href=\"{{guide-huileux}}\">chiffons huileux et risque d'incendie</a>."),
  ("D'où viennent les textiles?", "De vêtements et textiles de coton récupérés qui seraient autrement envoyés à l'enfouissement. Ils sont triés par type et par couleur, coupés et emballés à Laval."),
  ("Acceptez-vous les retours?", "Non, toutes les ventes sont finales. Si vous recevez un mauvais produit ou un [pack] endommagé, écrivez à info@entretienlaval.ca et nous le remplaçons."),
 ],
 "en": [
  ("Where can I buy rags in bulk in Laval?", "From Entretien Laval (ECO Rags): recycled cotton wiping rags and shop rags, washed and heat-treated against bedbugs, in [packs]. $40 coloured, $64 white T-shirt, before tax. Delivery in Laval from 4 bags (from $15), Montréal from 4 bags (from $18). See <a href=\"{{gros}}\">wholesale rags</a>."),
  ("How much does a 25 lb bag of rags cost?", "$40 per [pack] for coloured T-shirt rags and $64 for white T-shirt rags, before tax (terry: $40 coloured, $50 white). Delivery is extra and depends on your location. See <a href=\"{{home#produits}}\">products</a>."),
  ("What's in a [pack]?", "25 lb of recycled cotton rags of a single type: white or coloured T-shirt (terry: $40 coloured, $50 white). The rags are washed, sorted and heat-treated against bedbugs."),
  ("What's the difference between terry and T-shirt rags?", "T-shirt (jersey) is thin, soft and flexible: ideal for general use, hands and delicate surfaces. Terry (towel cloth) is thicker. Terry: $40 coloured, $50 white; use coloured or white T-shirt rags instead."),
  ("White or coloured?", "White doesn't transfer color: for painting, finishing, varnish and light surfaces. Coloured costs less and suits everyday wiping in garages, shops and job sites."),
  ("Do you deliver? Where?", "Yes, to your address: Laval, Montréal, Longueuil, Terrebonne, Blainville, Boisbriand and the rest of Greater Montreal. Elsewhere in Québec we deliver from 1,000 lb per delivery. The fee depends on the location. See <a href=\"{{livraison}}\">delivery</a>."),
  ("Do you ship elsewhere in Canada?", "Yes, to distributors only: 50-bag minimum at $31 coloured and $54 white T-shirt, freight quoted per order. See <a href=\"{{canada}}\">rag supplier in Canada</a>."),
  ("How do I order?", "Fill in the <a href=\"{{home#devis}}\">quote form</a> or email info@entretienlaval.ca. Orders are paid upfront and delivered within 5 days of payment."),
  ("Is there a minimum order?", "Yes: 4 bags for delivery in Laval (from $15), Montréal (from $18), the North Shore (from $32) or the South Shore (from $46). Outside Laval, Montréal, the South Shore and the North Shore, the minimum is 1,000 lb (40 bags) per delivery. We do not offer pickup."),
  ("Are the rags clean?", "Yes. We remove metal, buttons and zippers, then every lot is washed in hot water, heat-treated against bedbugs, cut into ready-to-use pieces and packed in Laval. They smell fresh."),
  ("Do you offer samples?", "Yes, on request, so you can check quality and size before a first order."),
  ("Can you deliver automatically every month?", "Yes. Choose the quantity and the schedule (every 2 weeks or every month) and we deliver without you having to call, at the same price, paid on delivery with an invoice. Change or stop anytime by email."),
  ("Do you have a referral program?", "Yes. When a business you refer pays its first order, you get 1 free 25 lb bag of coloured rags with your next delivery."),
  ("Can you supply large volumes?", "Yes, there is no maximum quantity. We also supply janitorial distributors and industrial suppliers. See <a href=\"{{gros}}\">wholesale rags</a>."),
  ("Will I get an invoice with taxes?", "Yes. Entretien Laval is a registered Québec business (NEQ 2280629637, GST and QST). Listed prices are before tax."),
  ("Can the rags be used with oil or solvents?", "Yes, cotton absorbs oil, grease and solvents. After use, store soaked rags in a closed metal container: see our guide <a href=\"{{guide-huileux}}\">oily rags and fire risk</a>."),
  ("Where do the textiles come from?", "From recovered cotton clothing and textiles that would otherwise go to landfill. They are sorted by type and colour, cut and packed in Laval."),
  ("Do you accept returns?", "No, all sales are final. If you receive the wrong product or a damaged [pack], email info@entretienlaval.ca and we will replace it."),
 ],
}

HOME = {
 "fr": {"path": "/", "title": "Guenilles à vendre : sac de 25 lb dès 40 $, Laval | Chiffons ÉCO",
        "desc": "Guenilles et chiffons recyclés, lavés et traités à la chaleur contre les punaises, dès 40 $ le sac de 25 lb. Livrés à Laval, Montréal, Rive-Sud et Rive-Nord.",
        "prod_eyebrow": "Nos chiffons · 4 produits", "prod_h2": "T-shirt blanc ou couleur. Ratine : 40 $ en couleur, 50 $ en blanc.",
        "prod_p": "Sans métal ni boutons, lavés à l'eau chaude, traités à la chaleur contre les punaises de lit et coupés prêts à utiliser, en [packs]. Échantillons sur demande.",
        "photo_alt": ["Sacs de 25 lb de chiffons recyclés couleur, scellés", "Sac de chiffons t-shirt couleur de 25 lb"],
        "sec_eyebrow": "Secteurs", "sec_h2": "Fait pour ceux qui salissent leurs mains.",
        "sec_p": "Choisissez votre secteur : quel chiffon prendre, comment l'utiliser et quoi faire après.",
        "del_eyebrow": "Livraison", "del_h2": "Livré à votre adresse.",
        "del_p": "Partout dans le Grand Montréal, et ailleurs au Québec à partir de 1 000 lb. Les frais dépendent de votre emplacement.",
        "del_link": "Zones et conditions de livraison →",
        "faq_eyebrow": "FAQ", "faq_h2": "Vos questions, nos réponses.",
        "devis_eyebrow": "Soumission", "devis_h2": "Prix, échantillons et commandes.",
        "form_h": "Demande de soumission", "form_sub": "Réponse rapide par courriel ou téléphone, avec le prix livré à votre adresse.",
        "f_name": "Nom", "f_company": "Entreprise", "f_email": "Courriel", "f_phone": "Téléphone", "f_city": "Ville de livraison",
        "f_product": "Produit", "f_any": "Je ne sais pas encore", "f_qty": "Quantité (nombre de sacs)", "f_msg": "Message",
        "f_send": "Envoyer la demande", "f_fine": "Vos coordonnées servent uniquement à répondre à votre demande.",
        "ready_h": "Vous préférez parler à quelqu'un?", "ready_p": "Écrivez-nous. Livraison à Laval, Montréal, Rive-Sud et Rive-Nord; ailleurs au Québec dès 1 000 lb.",
        "c_email_btn": "Écrire un courriel", "c_wa_btn": "Écrire sur WhatsApp", "c_call_btn": "Nous écrire",
        "lbl": {"mail": "Courriel", "wa": "WhatsApp", "ig": "Instagram", "pin": "Adresse", "biz": "Entreprise"},
        "hero_cta1": "Commander en ligne", "hero_cta2": "Demander une soumission"},
 "en": {"path": "/en/", "title": "Shop rags for sale: 25 lb bags from $40, Laval | ECO Rags",
        "desc": "Recycled cotton shop rags, washed and heat-treated against bedbugs, from $40 per 25 lb bag. Sorted in Laval, delivered across Greater Montreal and Québec.",
        "prod_eyebrow": "Our rags · 4 products", "prod_h2": "White or coloured T-shirt. Terry: $40 coloured, $50 white.",
        "prod_p": "No metal or buttons, washed in hot water, heat-treated against bedbugs and cut ready to use, in [packs]. Samples on request.",
        "photo_alt": ["Sealed 25 lb bags of coloured recycled rags", "25 lb bag of coloured T-shirt rags"],
        "sec_eyebrow": "Industries", "sec_h2": "Made for people who get their hands dirty.",
        "sec_p": "Pick your industry: which rag to use, how to use it and what to do after.",
        "del_eyebrow": "Delivery", "del_h2": "Delivered to your address.",
        "del_p": "Anywhere in Greater Montreal, and elsewhere in Québec from 1,000 lb. The fee depends on your location.",
        "del_link": "Delivery areas and terms →",
        "faq_eyebrow": "FAQ", "faq_h2": "Your questions, answered.",
        "devis_eyebrow": "Quote", "devis_h2": "Prices, samples and orders.",
        "form_h": "Request a quote", "form_sub": "Fast reply by email or phone, with the delivered price to your address.",
        "f_name": "Name", "f_company": "Company", "f_email": "Email", "f_phone": "Phone", "f_city": "Delivery city",
        "f_product": "Product", "f_any": "Not sure yet", "f_qty": "Quantity (number of bags)", "f_msg": "Message",
        "f_send": "Send request", "f_fine": "Your details are only used to answer your request.",
        "ready_h": "Prefer to talk to someone?", "ready_p": "Email us. Delivery in Laval, Montreal, the South Shore and the North Shore; elsewhere in Québec from 1,000 lb.",
        "c_email_btn": "Send an email", "c_wa_btn": "Message on WhatsApp", "c_call_btn": "Email us",
        "lbl": {"mail": "Email", "wa": "WhatsApp", "ig": "Instagram", "pin": "Address", "biz": "Business"},
        "hero_cta1": "Order online", "hero_cta2": "Request a quote"},
}

IMG_BAG = "sac-chiffons-t-shirt-couleur-25-lb.webp"
IMG_BAGS = "sacs-chiffons-couleur-25-lb.webp"
IMG_WHITE = "sacs-chiffons-blancs-25-lb.webp"
IMG_WAREHOUSE = "entrepot-sacs-chiffons-blancs-et-couleur.webp"
IMG_COLOR_BALE = "sacs-chiffons-couleur-flanelle-coton.webp"
IMG_BALE = "balle-compressee-de-chiffons-eco-en-textiles-recyc.webp"
IMG_TEXT = "textiles-de-coton-recuperes.webp"
IMG_SHOP = "sac-de-chiffons-d-atelier-conditionnes-prets-a-l-u.webp"
IMG_SYM = "symbole-de-recyclage-forme-de-textiles-colores.webp"
IMG_CLOTH = "vetements-colores-et-symbole-de-recyclage-mode-cir.webp"

PAGES = {}

PAGES["garage"] = {"kind": "sector", "img": IMG_BAG, "rel": ["couleur", "guide-huileux", "industrie"],
 "fr": {"path": "/chiffons-garage-mecanique/", "short": "Garages et mécanique",
  "title": "Chiffons de mécanicien et de garage – Laval, Montréal",
  "desc": "Guenilles recyclées pour garages et mécanique : huile, graisse. Dès 40 $ le sac de 25 lb, livré au Grand Montréal; ailleurs dès 1 000 lb.",
  "eyebrow": "Garages · mécanique · carrosserie", "h1": "Chiffons de garage et guenilles pour la mécanique",
  "lede": "Des chiffons de coton recyclé qui absorbent l'huile, la graisse et les liquides, en [packs]. Pour garages, ateliers mécaniques, carrosseries et concessionnaires.",
  "card": "Huile, graisse, liquides, mains et outils : le t-shirt couleur fait le travail (ratine : 40 $ en couleur, 50 $ en blanc).",
  "alt": "Sac de 25 lb de chiffons recyclés pour garage",
  "body": """<h2>Pourquoi des chiffons recyclés au garage</h2>
<p>Au garage, on essuie sans arrêt : mains, outils, jauges, pièces, déversements. Le papier se déchire dès qu'il est imbibé d'huile. Un chiffon de coton absorbe davantage, reste solide et coûte moins cher à l'usage.</p>
<ul><li><b>Huile et graisse</b> : le t-shirt couleur absorbe bien; prenez-en quelques morceaux de plus pour un gros dégât (ratine : 40 $ en couleur, 50 $ en blanc).</li>
<li><b>Usage général</b> : le t-shirt couleur, doux et souple, pour les mains, les outils et le nettoyage courant.</li>
<li><b>Surfaces peintes</b> : le blanc, sans transfert de couleur, pour l'esthétique automobile et les retouches.</li></ul>
<h2>Quel chiffon choisir</h2>
<p>Pour la plupart des garages, le <a href="{{couleur}}">chiffon couleur</a> offre le meilleur rapport qualité-prix : 40 $ le [pack]. Pour les gros dégâts d'huile, prenez quelques morceaux de t-shirt couleur de plus (ratine : 40 $ en couleur, 50 $ en blanc), et gardez quelques sacs de <a href="{{blancs}}">chiffons blancs</a> pour la carrosserie et les finis délicats.</p>
<h2>Sécurité : les chiffons huileux</h2>
<p>Rangez les chiffons imbibés d'huile, de solvant ou d'essence dans un contenant métallique fermé, jamais en tas dans un coin. Voir le guide <a href="{{guide-huileux}}">chiffons huileux et risque d'incendie</a>.</p>
<h2>Livraison aux garages</h2>
<p>Nous livrons les garages de Laval, Montréal, Longueuil, Terrebonne, Blainville, Boisbriand et du reste du Grand Montréal. Ailleurs au Québec, voir les <a href="{{livraison}}">conditions de livraison</a>.</p>""",
  "faq": [("Combien de chiffons y a-t-il dans un [pack]?", "Nous vendons au poids, car la taille des morceaux varie. Demandez un échantillon pour juger du format avant de commander."),
          ("Les chiffons laissent-ils des peluches?", "Le coton recyclé trié est peu pelucheux. Pour les surfaces peintes ou vernies, choisissez le t-shirt blanc."),
          ("Peut-on laver et réutiliser les chiffons?", "Les chiffons légèrement sales peuvent être lavés. Ceux imbibés d'huile ou de solvant ne doivent pas aller dans une sécheuse domestique, à cause du risque d'incendie : faites-les traiter par un service spécialisé ou jetez-les de façon sécuritaire.")]},
 "en": {"path": "/en/shop-rags-garage-mechanics/", "short": "Garages and mechanics",
  "title": "Mechanic shop rags for garages – Laval, Montréal",
  "desc": "Recycled shop rags for garages and auto repair: oil, grease, fluids. From $40 per 25 lb bag, delivered across Greater Montreal; elsewhere from 1,000 lb.",
  "eyebrow": "Garages · auto repair · body shops", "h1": "Shop rags for garages and mechanics",
  "lede": "Recycled cotton rags that soak up oil, grease and fluids, in [packs]. For garages, repair shops, body shops and dealerships.",
  "card": "Oil, grease, fluids, hands and tools: coloured T-shirt rags do the job (terry: $40 coloured, $50 white).",
  "alt": "25 lb bag of recycled shop rags for garages",
  "body": """<h2>Why recycled rags in the shop</h2>
<p>In a garage you wipe all day: hands, tools, dipsticks, parts, spills. Paper tears as soon as it's soaked with oil. A cotton rag absorbs more, stays strong and costs less per use.</p>
<ul><li><b>Oil and grease</b>: coloured T-shirt rags absorb well; use a few extra pieces for a big spill (terry: $40 coloured, $50 white).</li>
<li><b>General use</b>: soft, flexible coloured T-shirt rags for hands, tools and everyday cleanup.</li>
<li><b>Painted surfaces</b>: white rags, with no colour transfer, for detailing and touch-ups.</li></ul>
<h2>Which rag to choose</h2>
<p>For most garages, <a href="{{couleur}}">coloured rags</a> give the best value: $40 per [pack]. For big oil spills, use a few extra coloured T-shirt rags (terry: $40 coloured, $50 white), and keep a few bags of <a href="{{blancs}}">white rags</a> for bodywork and delicate finishes.</p>
<h2>Safety: oily rags</h2>
<p>Store rags soaked with oil, solvent or gasoline in a closed metal container, never in a pile in a corner. See the guide <a href="{{guide-huileux}}">oily rags and fire risk</a>.</p>
<h2>Delivery to garages</h2>
<p>We deliver to garages in Laval, Montréal, Longueuil, Terrebonne, Blainville, Boisbriand and the rest of Greater Montreal. Elsewhere in Québec, see the <a href="{{livraison}}">delivery terms</a>.</p>""",
  "faq": [("How many rags are in a [pack]?", "We sell by weight because piece sizes vary. Ask for a sample to judge the size before you order."),
          ("Do the rags leave lint?", "Sorted recycled cotton is low-lint. For painted or varnished surfaces, choose white T-shirt rags."),
          ("Can rags be washed and reused?", "Lightly soiled rags can be washed. Rags soaked with oil or solvent must not go in a home dryer because of the fire risk: use a specialized service or dispose of them safely.")]},
}

PAGES["peinture"] = {"kind": "sector", "img": IMG_SHOP, "rel": ["blancs", "guide-huileux", "construction"],
 "fr": {"path": "/chiffons-peinture-finition/", "short": "Peinture et finition",
  "title": "Chiffons blancs pour peintres, teinture et vernis – Québec",
  "desc": "Chiffons de coton blanc recyclé sans transfert de couleur pour peintres et ébénistes : teinture, vernis, huile. Sacs de 25 lb à 64 $, livrés au Québec.",
  "eyebrow": "Peintres · ébénistes · finition", "h1": "Chiffons pour la peinture, la teinture et la finition",
  "lede": "Du coton blanc trié, sans transfert de couleur, pour appliquer et essuyer la teinture, l'huile et le vernis sans marquer vos surfaces.",
  "card": "Teinture, vernis et retouches : le coton blanc ne transfère pas de couleur.",
  "alt": "Chiffons d'atelier conditionnés pour la finition",
  "body": """<h2>Le blanc pour la finition</h2>
<p>Pour appliquer une teinture, essuyer un surplus d'huile ou nettoyer un pinceau, il faut un chiffon qui ne déteint pas. Nos <a href="{{blancs}}">chiffons blancs</a> sont triés pour ne laisser aucune couleur sur le bois, le métal ou la peinture fraîche.</p>
<ul><li><b>T-shirt blanc</b> : mince et doux, pour la teinture, le vernis, le polissage et les surfaces délicates.</li>
<li><b>Ratine : 40 $ en couleur, 50 $ en blanc.</b> Pour les dégâts, le nettoyage des outils et les gros surplus, prenez le t-shirt blanc ou couleur.</li>
<li><b>Couleur</b> : pour le ménage du chantier, les mains et les échelles, à moindre coût.</li></ul>
<h2>Pour qui</h2>
<p>Peintres en bâtiment, ébénistes, finisseurs de meubles et d'armoires, restaurateurs de meubles, carrossiers et ateliers de peinture industrielle.</p>
<h2>Attention aux chiffons de teinture et d'huile</h2>
<div class="note"><p>Les chiffons imbibés d'huile de lin, d'huile de tung ou de teinture à l'huile peuvent <b>s'enflammer d'eux-mêmes</b> en séchant. Ne les laissez jamais en boule ou en tas. Étendez-les à plat à l'extérieur pour sécher, ou mettez-les dans un contenant métallique fermé rempli d'eau. Détails dans le guide <a href="{{guide-huileux}}">chiffons huileux et risque d'incendie</a>.</p></div>
<h2>Prix et livraison</h2>
<p>Blanc : 64 $ le [pack], avant taxes. Livraison à votre atelier ou à l'adresse de votre choix, selon les <a href="{{livraison}}">conditions de livraison</a>.</p>
<h2>Teindre le bois</h2>
<p>Pour appliquer et essuyer une teinture, prenez le t-shirt blanc, mince et peu pelucheux. Voir le guide <a href="{{guide-teinture}}">quel chiffon pour teindre le bois</a>.</p>""",
  "faq": [("T-shirt ou ratine pour la teinture?", "Le t-shirt blanc pour appliquer et essuyer la teinture (fin et régulier), et aussi pour les gros surplus et le nettoyage. Ratine : 40 $ en couleur, 50 $ en blanc."),
          ("Les chiffons couleur peuvent-ils tacher le bois?", "Avec des solvants, un tissu teint peut déteindre. Pour la finition, prenez du blanc."),
          ("Comment jeter un chiffon de teinture à l'huile?", "Faites-le sécher à plat à l'extérieur ou mettez-le dans un contenant métallique fermé avec de l'eau, puis apportez-le à l'écocentre comme résidu domestique dangereux (RDD).")]},
 "en": {"path": "/en/painting-finishing-rags/", "short": "Painting and finishing",
  "title": "Painters rags and wood staining rags: white cotton, $64 / 25 lb",
  "desc": "Painters rags in recycled white cotton with no colour transfer, for paint, stain, varnish and oil. $64 per 25 lb bag, delivered in Laval and Montréal.",
  "eyebrow": "Painters · woodworkers · finishing", "h1": "Painters rags for painting, staining and finishing",
  "lede": "Painters rags in sorted white cotton with no colour transfer, to apply and wipe paint, stain, oil and varnish without marking your surfaces.",
  "card": "Stain, varnish and touch-ups: white cotton doesn't transfer colour.",
  "alt": "Packed shop rags for finishing work",
  "body": """<h2>White for finishing</h2>
<p>To apply stain, wipe off excess oil or clean a brush, you need a rag that won't bleed. Our <a href="{{blancs}}">white rags</a> are sorted so they leave no colour on wood, metal or fresh paint.</p>
<ul><li><b>White T-shirt</b>: thin and soft, for stain, varnish, polishing and delicate surfaces.</li>
<li><b>Terry: $40 coloured, $50 white.</b> For spills, tool cleaning and heavy excess, use white or coloured T-shirt rags.</li>
<li><b>Coloured</b>: for job-site cleanup, hands and ladders, at a lower cost.</li></ul>
<h2>Who it's for</h2>
<p>House painters, woodworkers, furniture and cabinet finishers, furniture restorers, body shops and industrial paint shops.</p>
<h2>Careful with stain and oil rags</h2>
<div class="note"><p>Rags soaked with linseed oil, tung oil or oil-based stain can <b>catch fire on their own</b> as they dry. Never leave them balled up or in a pile. Lay them flat outdoors to dry, or put them in a closed metal container filled with water. Details in the guide <a href="{{guide-huileux}}">oily rags and fire risk</a>.</p></div>
<h2>Price and delivery</h2>
<p>White: $64 per [pack], before tax. Delivered to your shop or any address you choose, under our <a href="{{livraison}}">delivery terms</a>.</p>
<h2>Staining wood</h2>
<p>To apply and wipe off stain, use thin, low-lint white T-shirt rags. See the guide <a href="{{guide-teinture}}">best rag for staining wood</a>.</p>""",
  "faq": [("What are painters rags?", "Painters rags are clean, lint-low cotton rags, usually white, used to wipe brushes, apply stain or oil and clean up drips. White cotton is preferred because it leaves no dye on the surface."),
          ("T-shirt or terry for staining?", "White T-shirt to apply and wipe stain (thin and even), and also for heavy excess and cleanup. Terry: $40 coloured, $50 white."),
          ("Can coloured rags stain wood?", "With solvents, dyed fabric can bleed. For finishing, choose white."),
          ("How do I dispose of an oil-stain rag?", "Dry it flat outdoors or put it in a closed metal container with water, then take it to your local eco-centre as household hazardous waste.")]},
}

PAGES["entretien"] = {"kind": "sector", "img": IMG_BAGS, "rel": ["gros", "guide-papier", "restauration"],
 "fr": {"path": "/chiffons-entretien-menager-conciergerie/", "short": "Entretien et conciergerie",
  "title": "Chiffons de nettoyage pour entretien ménager et conciergerie",
  "desc": "Chiffons de nettoyage en coton recyclé pour entreprises d'entretien ménager, concierges et gestionnaires d'immeubles. Sacs de 25 lb dès 40 $, Grand Montréal.",
  "eyebrow": "Entretien ménager · conciergerie · immeubles", "h1": "Chiffons de nettoyage pour l'entretien ménager et la conciergerie",
  "lede": "Des chiffons de coton recyclé lavés et traités, pour les équipes d'entretien, les concierges et les gestionnaires d'immeubles qui en passent beaucoup.",
  "card": "Équipes d'entretien, concierges et immeubles : du coton absorbant, moins de papier.",
  "alt": "Sacs scellés de chiffons de nettoyage recyclés",
  "body": """<h2>Des chiffons pour les équipes d'entretien</h2>
<p>Pour l'époussetage, les déversements, les planchers, les salles mécaniques et le ménage après travaux, un chiffon de coton absorbe plus que le papier et sert plus longtemps. Il réduit aussi les sacs de papier à la poubelle.</p>
<ul><li><b>T-shirt couleur</b> : usage général, poussière, surfaces et équipement.</li>
<li><b>Ratine : 40 $ en couleur, 50 $ en blanc.</b> Pour les planchers, les gros déversements et les salles mécaniques, prenez le t-shirt couleur.</li>
<li><b>Blanc</b> : là où l'on veut voir la saleté et éviter tout transfert de couleur.</li></ul>
<h2>Propres et sûrs pour vos clients</h2>
<p>Chaque lot est lavé et traité à la chaleur contre les punaises de lit avant le tri et l'emballage à Laval. Vous pouvez les apporter chez vos clients en toute confiance.</p>
<h2>Pour les volumes réguliers</h2>
<p>Entreprises d'entretien commercial, concierges, syndicats de copropriété, gestionnaires d'immeubles et distributeurs sanitaires : nous fournissons les quantités dont vous avez besoin. Voir aussi <a href="{{gros}}">guenilles en gros</a> et notre comparaison <a href="{{guide-papier}}">chiffons recyclés ou essuie-tout</a>.</p>""",
  "faq": [("Les chiffons conviennent-ils aux vitres?", "Pour les vitres et l'inox, le t-shirt blanc, mince et peu pelucheux, est le meilleur choix parmi nos produits."),
          ("Sont-ils compatibles avec les produits nettoyants?", "Oui, le coton supporte les nettoyants courants. Suivez toujours les consignes du fabricant du produit."),
          ("Livrez-vous chaque mois?", "Oui, nous pouvons planifier des livraisons régulières selon vos besoins. Demandez une soumission.")]},
 "en": {"path": "/en/janitorial-cleaning-rags/", "short": "Janitorial and cleaning",
  "title": "Cleaning rags for janitorial and building maintenance",
  "desc": "Recycled cotton cleaning rags for janitorial companies, custodians and property managers. 25 lb bags from $40, Laval and Greater Montreal.",
  "eyebrow": "Janitorial · custodial · buildings", "h1": "Cleaning rags for janitorial and building maintenance",
  "lede": "Washed and treated recycled cotton rags for cleaning crews, custodians and property managers who go through a lot of them.",
  "card": "Cleaning crews, custodians and buildings: absorbent cotton, less paper.",
  "alt": "Sealed bags of recycled cleaning rags",
  "body": """<h2>Rags for cleaning crews</h2>
<p>For dusting, spills, floors, mechanical rooms and post-renovation cleanup, a cotton rag absorbs more than paper and lasts longer. It also cuts down the bags of paper going in the trash.</p>
<ul><li><b>Coloured T-shirt</b>: general use, dust, surfaces and equipment.</li>
<li><b>Terry: $40 coloured, $50 white.</b> For floors, big spills and mechanical rooms, use coloured T-shirt rags.</li>
<li><b>White</b>: where you want to see the dirt and avoid any colour transfer.</li></ul>
<h2>Clean and safe for your clients</h2>
<p>Every lot is washed and heat-treated against bedbugs before sorting and packing in Laval, so you can bring them into your clients' buildings with confidence.</p>
<h2>For regular volumes</h2>
<p>Commercial cleaning companies, custodians, condo boards, property managers and janitorial distributors: we supply the quantities you need. See also <a href="{{gros}}">wholesale rags</a> and our comparison <a href="{{guide-papier}}">recycled rags vs paper towels</a>.</p>""",
  "faq": [("Are the rags good for windows?", "For glass and stainless steel, thin, low-lint white T-shirt rags are the best choice among our products."),
          ("Can I use them with cleaning products?", "Yes, cotton handles common cleaners. Always follow the product manufacturer's instructions."),
          ("Do you deliver monthly?", "Yes, we can schedule regular deliveries based on your needs. Ask for a quote.")]},
}

PAGES["construction"] = {"kind": "sector", "img": IMG_BALE, "rel": ["couleur", "gros", "peinture"],
 "fr": {"path": "/chiffons-construction-chantier/", "short": "Construction et chantiers",
  "title": "Guenilles pour chantiers de construction – livraison au Québec",
  "desc": "Guenilles recyclées pour entrepreneurs, plombiers, électriciens et chantiers : outils, colle, calfeutrage. Sacs de 25 lb dès 40 $, livrés sur place.",
  "eyebrow": "Entrepreneurs · plomberie · électricité", "h1": "Guenilles pour la construction et les chantiers",
  "lede": "Des chiffons solides et bon marché pour les outils, la colle, le calfeutrage, la plomberie et le ménage de fin de chantier, livrés en [packs].",
  "card": "Outils, colle, calfeutrage et ménage de fin de chantier, en gros volumes.",
  "alt": "Balle compressée de chiffons recyclés pour chantiers",
  "body": """<h2>Sur le chantier, on en use beaucoup</h2>
<p>Essuyer les outils, la colle et le scellant, nettoyer un joint de plomberie, protéger une surface, ramasser un déversement : un chantier passe vite à travers des sacs de guenilles. Les chiffons couleur sont le choix économique.</p>
<ul><li><b>T-shirt couleur</b> : calfeutrage, colle, outils, mains.</li>
<li><b>Ratine : 40 $ en couleur, 50 $ en blanc.</b> Pour l'huile, la graisse et l'équipement lourd, prenez le t-shirt couleur.</li>
<li><b>Blanc</b> : finition, peinture et surfaces visibles.</li></ul>
<h2>Pour qui</h2>
<p>Entrepreneurs généraux et spécialisés, plombiers, électriciens, frigoristes, couvreurs, poseurs de plancher et équipes de ménage après construction.</p>
<h2>Livraison au chantier</h2>
<p>Nous livrons à l'adresse de votre choix, au bureau, à l'entrepôt ou au chantier. Hors Laval, Montréal, Rive-Sud et Rive-Nord, minimum de 1 000 lb par livraison. Voir les <a href="{{livraison}}">conditions</a> ou demandez une <a href="{{home#devis}}">soumission</a>.</p>""",
  "faq": [("Pouvez-vous livrer directement au chantier?", "Oui, à l'adresse de votre choix, selon nos conditions de livraison."),
          ("Quel chiffon pour le silicone et le calfeutrage?", "Le t-shirt couleur : mince, souple et économique."),
          ("Facturez-vous les entrepreneurs?", "Oui, avec TPS et TVQ, sur facture d'entreprise enregistrée.")]},
 "en": {"path": "/en/construction-site-rags/", "short": "Construction sites",
  "title": "Rags for construction sites – delivered across Québec",
  "desc": "Recycled rags for contractors, plumbers, electricians and job sites: tools, glue, caulking, cleanup. 25 lb bags from $40, delivered to your address.",
  "eyebrow": "Contractors · plumbing · electrical", "h1": "Rags for construction and job sites",
  "lede": "Strong, low-cost rags for tools, glue, caulking, plumbing and end-of-job cleanup, delivered in [packs].",
  "card": "Tools, glue, caulking and end-of-job cleanup, in large volumes.",
  "alt": "Compressed bale of recycled rags for job sites",
  "body": """<h2>Job sites use a lot of them</h2>
<p>Wiping tools, glue and sealant, cleaning a plumbing joint, protecting a surface, catching a spill: a job site goes through bags of rags fast. Coloured rags are the budget choice.</p>
<ul><li><b>Coloured T-shirt</b>: caulking, glue, tools, hands.</li>
<li><b>Terry: $40 coloured, $50 white.</b> For oil, grease and heavy equipment, use coloured T-shirt rags.</li>
<li><b>White</b>: finishing, painting and visible surfaces.</li></ul>
<h2>Who it's for</h2>
<p>General and specialty contractors, plumbers, electricians, HVAC technicians, roofers, flooring installers and post-construction cleaning crews.</p>
<h2>Delivery to the site</h2>
<p>We deliver to any address you choose: office, warehouse or job site. Outside Laval, Montréal, the South Shore and the North Shore, 1,000 lb minimum per delivery. See the <a href="{{livraison}}">terms</a> or request a <a href="{{home#devis}}">quote</a>.</p>""",
  "faq": [("Can you deliver straight to the job site?", "Yes, to any address you choose, under our delivery terms."),
          ("Which rag for silicone and caulking?", "Coloured T-shirt: thin, flexible and economical."),
          ("Do you invoice contractors?", "Yes, with GST and QST, on a registered business invoice.")]},
}

PAGES["restauration"] = {"kind": "sector", "img": IMG_TEXT, "rel": ["entretien", "blancs", "guide-papier"],
 "fr": {"path": "/chiffons-restauration-cuisine/", "short": "Restaurants et cuisines",
  "title": "Chiffons pour restaurants et cuisines commerciales – Montréal",
  "desc": "Chiffons de coton recyclé pour l'entretien des restaurants : graisse, hottes, planchers, équipement. Lavés et traités, sacs de 25 lb, Laval et Grand Montréal.",
  "eyebrow": "Restaurants · traiteurs · cuisines", "h1": "Chiffons pour restaurants et cuisines commerciales",
  "lede": "Pour la graisse, les hottes, les planchers, l'équipement et les déversements : des chiffons de coton absorbants, lavés et traités.",
  "card": "Graisse, hottes, planchers et équipement : l'entretien de la cuisine, à moindre coût.",
  "alt": "Textiles de coton récupérés et triés",
  "body": """<h2>L'entretien de la cuisine</h2>
<p>Dans une cuisine commerciale, on essuie la graisse des hottes et des friteuses, l'équipement, les planchers et les déversements toute la journée. Le coton absorbe la graisse mieux que le papier.</p>
<ul><li><b>Ratine : 40 $ en couleur, 50 $ en blanc.</b> Pour la graisse, les friteuses, les hottes et les planchers, prenez le t-shirt couleur.</li>
<li><b>T-shirt blanc</b> : inox et surfaces où l'on veut voir la saleté.</li>
<li><b>T-shirt couleur</b> : ménage général, arrière-cuisine, entrepôt.</li></ul>
<h2>Hygiène</h2>
<p>Nos chiffons sont lavés et traités à la chaleur contre les punaises de lit. Ce sont des chiffons d'entretien : pour les surfaces en contact avec les aliments, suivez les règles du MAPAQ et votre procédure de nettoyage et d'assainissement.</p>
<h2>Graisse et risque d'incendie</h2>
<p>Les chiffons imbibés d'huile de cuisson ne doivent pas rester en tas, ni sortir chauds de la sécheuse. Voir le guide <a href="{{guide-huileux}}">chiffons huileux et risque d'incendie</a>.</p>""",
  "faq": [("Peut-on utiliser ces chiffons sur les comptoirs?", "Pour les surfaces en contact avec les aliments, utilisez des linges réservés à cet usage selon les règles du MAPAQ. Nos chiffons servent à l'entretien : graisse, planchers, équipement."),
          ("Quel chiffon pour la graisse?", "Le t-shirt couleur, absorbant et économique. Ratine : 40 $ en couleur, 50 $ en blanc."),
          ("Livrez-vous les restaurants de Montréal?", "Oui, à Montréal, Laval et dans le Grand Montréal.")]},
 "en": {"path": "/en/restaurant-kitchen-rags/", "short": "Restaurants and kitchens",
  "title": "Rags for restaurants and commercial kitchens – Montreal",
  "desc": "Recycled cotton rags for restaurant cleaning: grease, hoods, floors, equipment. Washed and treated, 25 lb bags, Laval and Greater Montreal.",
  "eyebrow": "Restaurants · caterers · kitchens", "h1": "Rags for restaurants and commercial kitchens",
  "lede": "For grease, hoods, floors, equipment and spills: absorbent cotton rags, washed and treated.",
  "card": "Grease, hoods, floors and equipment: kitchen cleaning at a lower cost.",
  "alt": "Recovered and sorted cotton textiles",
  "body": """<h2>Kitchen cleaning</h2>
<p>In a commercial kitchen you wipe grease from hoods and fryers, equipment, floors and spills all day. Cotton soaks up grease better than paper.</p>
<ul><li><b>Terry: $40 coloured, $50 white.</b> For grease, fryers, hoods and floors, use coloured T-shirt rags.</li>
<li><b>White T-shirt</b>: stainless steel and surfaces where you want to see the dirt.</li>
<li><b>Coloured T-shirt</b>: general cleaning, back of house, storage.</li></ul>
<h2>Hygiene</h2>
<p>Our rags are washed and heat-treated against bedbugs. They are cleaning rags: for food-contact surfaces, follow MAPAQ rules and your cleaning and sanitizing procedure.</p>
<h2>Grease and fire risk</h2>
<p>Rags soaked with cooking oil must not stay in a pile or come out of the dryer hot. See the guide <a href="{{guide-huileux}}">oily rags and fire risk</a>.</p>""",
  "faq": [("Can these rags be used on counters?", "For food-contact surfaces, use dedicated cloths under MAPAQ rules. Our rags are for cleaning: grease, floors, equipment."),
          ("Which rag for grease?", "Coloured T-shirt rags, absorbent and economical. Terry: $40 coloured, $50 white."),
          ("Do you deliver to Montreal restaurants?", "Yes, in Montréal, Laval and across Greater Montreal.")]},
}

PAGES["industrie"] = {"kind": "sector", "img": IMG_COLOR_BALE, "rel": ["gros", "blancs", "guide-huileux"],
 "fr": {"path": "/chiffons-industriels-imprimerie/", "short": "Industrie et imprimerie",
  "title": "Chiffons industriels en coton recyclé : sac de 25 lb dès 40 $",
  "desc": "Chiffons industriels en coton recyclé pour usines, imprimeries et maintenance : encre, huile, solvants. Hors Laval, Montréal et les Rives dès 1 000 lb.",
  "eyebrow": "Usines · imprimeries · maintenance", "h1": "Chiffons industriels et chiffons d'imprimerie",
  "lede": "Pour l'encre, l'huile de coupe, les solvants et l'entretien des machines : du coton recyclé en [packs], sans quantité maximale.",
  "card": "Encre, huile de coupe, solvants et entretien des machines, sans quantité maximale.",
  "alt": "Balle de chiffons industriels en textiles recyclés",
  "body": """<h2>Pour l'usine et l'atelier</h2>
<p>Ateliers d'usinage, usines, imprimeries, entrepôts et équipes de maintenance utilisent des chiffons pour l'huile de coupe, l'encre, les solvants, la graisse des machines et les déversements.</p>
<ul><li><b>Imprimerie</b> : t-shirt blanc pour nettoyer les presses et les rouleaux sans transfert de couleur.</li>
<li><b>Usinage et maintenance</b> : t-shirt couleur pour l'huile et la graisse (ratine : 40 $ en couleur, 50 $ en blanc).</li>
<li><b>Usage général</b> : t-shirt couleur, le plus économique.</li></ul>
<h2>Volumes et approvisionnement</h2>
<p>Il n'y a pas de quantité maximale. Hors Laval, Montréal, Rive-Sud et Rive-Nord, nous livrons à partir de 1 000 lb par livraison, avec un prix livré indiqué dans la soumission. Voir <a href="{{gros}}">guenilles en gros</a>.</p>
<h2>Solvants et chiffons usagés</h2>
<p>Les chiffons imbibés de solvants ou d'huile doivent être gardés dans des contenants métalliques fermés et éliminés selon vos règles de gestion des matières dangereuses. Voir le guide <a href="{{guide-huileux}}">chiffons huileux et risque d'incendie</a>.</p>""",
  "faq": [("Quel chiffon pour nettoyer une presse d'imprimerie?", "Le t-shirt blanc : il ne déteint pas avec les solvants de nettoyage."),
          ("Pouvez-vous livrer chaque semaine?", "Oui, nous planifions les livraisons régulières selon votre consommation."),
          ("Livrez-vous hors du Grand Montréal?", "Oui, ailleurs au Québec à partir de 1 000 lb par livraison.")]},
 "en": {"path": "/en/industrial-printing-rags/", "short": "Industry and printing",
  "title": "Industrial shop rags, recycled cotton: 25 lb bag from $40",
  "desc": "Recycled cotton industrial rags for plants, print shops and maintenance: ink, oil, solvents. Outside Laval, Montréal and both Shores from 1,000 lb.",
  "eyebrow": "Plants · print shops · maintenance", "h1": "Industrial wiping rags and print shop rags",
  "lede": "For ink, cutting oil, solvents and machine maintenance: recycled cotton in [packs], with no maximum quantity.",
  "card": "Ink, cutting oil, solvents and machine maintenance, with no maximum quantity.",
  "alt": "Bale of industrial rags made from recycled textiles",
  "body": """<h2>For the plant and the shop floor</h2>
<p>Machine shops, plants, print shops, warehouses and maintenance teams use rags for cutting oil, ink, solvents, machine grease and spills.</p>
<ul><li><b>Printing</b>: white T-shirt to clean presses and rollers with no colour transfer.</li>
<li><b>Machining and maintenance</b>: coloured T-shirt for oil and grease (terry: $40 coloured, $50 white).</li>
<li><b>General use</b>: coloured T-shirt, the most economical.</li></ul>
<h2>Volumes and supply</h2>
<p>There is no maximum quantity. Outside Laval, Montréal, the South Shore and the North Shore we deliver from 1,000 lb per delivery, with a delivered price stated in the quote. See <a href="{{gros}}">wholesale rags</a>.</p>
<h2>Solvents and used rags</h2>
<p>Rags soaked with solvent or oil should be kept in closed metal containers and disposed of under your hazardous materials rules. See the guide <a href="{{guide-huileux}}">oily rags and fire risk</a>.</p>""",
  "faq": [("Which rag for cleaning a printing press?", "White T-shirt: it won't bleed with cleaning solvents."),
          ("Can you deliver every week?", "Yes, we schedule regular deliveries based on your usage."),
          ("Do you deliver outside Greater Montreal?", "Yes, elsewhere in Québec from 1,000 lb per delivery.")]},
}

PAGES["gros"] = {"kind": "sector", "img": IMG_WAREHOUSE, "rel": ["livraison", "industrie", "entretien"],
 "fr": {"path": "/guenilles-en-gros/", "short": "Guenilles en gros",
  "title": "Guenilles en gros et chiffons recyclés pour distributeurs",
  "desc": "Guenilles en gros recyclées pour distributeurs, quincailleries et fournisseurs. Aucune quantité maximale; hors Grand Montréal dès 1 000 lb.",
  "eyebrow": "Distributeurs · revendeurs · gros volumes", "h1": "Guenilles en gros et chiffons recyclés pour distributeurs",
  "lede": "Un fournisseur québécois de chiffons d'essuyage recyclés : t-shirt blanc ou couleur, aucune quantité maximale, prix clairs, livraison au Grand Montréal et ailleurs au Québec dès 1 000 lb.",
  "card": "Distributeurs sanitaires, quincailleries, fournisseurs : aucune quantité maximale.",
  "alt": "Sacs de guenilles recyclées prêts pour la livraison en gros",
  "body": """<h2>Un approvisionnement fiable</h2>
<p>Distributeurs de produits sanitaires, quincailleries, fournisseurs industriels, centres de location et grandes entreprises : nous fournissons des chiffons d'essuyage recyclés triés, emballés en [packs] et prêts à revendre ou à utiliser.</p>
<ul><li><b>Produits</b> : t-shirt blanc ou couleur (ratine : 40 $ en couleur, 50 $ en blanc).</li>
<li><b>Aucune quantité maximale</b>, livraisons planifiées selon vos besoins.</li>
<li><b>Sans métal, boutons ni fermetures éclair</b> : rien qui raye l'inox, la peinture ou les machines.</li>
<li><b>Lavés à l'eau chaude</b>, triés et traités à la chaleur contre les punaises de lit, emballés à Laval.</li>
<li><b>Coupés en morceaux prêts à utiliser</b> : aucune perte de temps.</li>
<li><b>Propres, avec une bonne odeur.</b></li></ul>
<h2>Conditions</h2>
<p>Prix par [pack] : 40 $ couleur, 64 $ t-shirt blanc, avant taxes. Hors Laval, Montréal, Rive-Sud et Rive-Nord, minimum de 1 000 lb (40 sacs) par livraison, frais de livraison selon votre emplacement. Commande payée d'avance et livrée dans les 5 jours suivant le paiement.</p>
<h2>Fiche d'approvisionnement responsable</h2>
<p>Pour vos dossiers d'achat : entreprise québécoise, textile réutilisé (environ 11 kg détournés de l'enfouissement par sac), prix et inscriptions fournisseur sur une page. <a href="/docs/fiche-approvisionnement-responsable-chiffons-eco.pdf" download>Télécharger la fiche (PDF)</a></p>
<h2>Demander une soumission</h2>
<p>Indiquez le produit, la quantité et la ville de livraison dans le <a href="{{home#devis}}">formulaire</a> : nous vous répondons avec un prix livré.</p>""",
  "faq": [("Offrez-vous des prix de volume?", "Oui : à partir de 50 sacs de 25 lb, 31 $ en couleur et 54 $ en t-shirt blanc, avant taxes, livraison sur soumission. Une palette compte 45 sacs (environ 1 125 lb, 510 kg). Demandez une soumission."),
          ("Puis-je mélanger les produits dans une livraison?", "Oui, le minimum de 1 000 lb s'applique au total de la livraison."),
          ("Livrez-vous en région?", "Oui, partout au Québec à partir de 1 000 lb, avec des frais selon la distance.")]},
 "en": {"path": "/en/wholesale-rags/", "short": "Wholesale rags",
  "title": "Bulk rags and industrial shop rags, wholesale – Québec",
  "desc": "Recycled rags in bulk for janitorial distributors, hardware stores and suppliers. No maximum quantity; outside Laval, Montréal and both Shores from 1,000 lb.",
  "eyebrow": "Distributors · resellers · bulk", "h1": "Wholesale rags and recycled wiping cloths for distributors",
  "lede": "A Québec supplier of recycled wiping rags: white or coloured T-shirt, no maximum quantity, clear prices, delivery across Greater Montreal and elsewhere in Québec from 1,000 lb.",
  "card": "Janitorial distributors, hardware stores, suppliers: no maximum quantity.",
  "alt": "Bags of recycled rags ready for bulk delivery",
  "body": """<h2>Reliable supply</h2>
<p>Janitorial supply distributors, hardware stores, industrial suppliers, rental centres and large companies: we supply sorted recycled wiping rags, packed in [packs] and ready to resell or use.</p>
<ul><li><b>Products</b>: white or coloured T-shirt (terry: $40 coloured, $50 white).</li>
<li><b>No maximum quantity</b>, deliveries scheduled to your needs.</li>
<li><b>No metal, buttons or zippers</b>: nothing to scratch stainless steel, paint or machines.</li>
<li><b>Washed in hot water</b>, sorted and heat-treated against bedbugs, packed in Laval.</li>
<li><b>Cut into ready-to-use pieces</b>: no time lost.</li>
<li><b>Clean, with a fresh smell.</b></li></ul>
<h2>Terms</h2>
<p>Price per [pack]: $40 coloured, $64 white T-shirt, before tax. Outside Laval, Montréal, the South Shore and the North Shore, 1,000 lb minimum (40 bags) per delivery, delivery fee based on your location. Orders paid upfront and delivered within 5 days of payment.</p>
<h2>Responsible purchasing sheet</h2>
<p>For your purchasing file: Québec company, reused textile (about 11 kg kept out of landfill per bag), prices and supplier registrations on one page. <a href="/docs/fiche-approvisionnement-responsable-chiffons-eco.pdf" download>Download the sheet (PDF, French)</a></p>
<h2>Request a quote</h2>
<p>Tell us the product, quantity and delivery city in the <a href="{{home#devis}}">form</a> and we'll reply with a delivered price.</p>""",
  "faq": [("Do you offer volume pricing?", "Yes: from 50 bags of 25 lb, $31 coloured and $54 white T-shirt, before tax, delivery by quote. A pallet holds 45 bags (about 1,125 lb, 510 kg). Request a quote."),
          ("Can I mix products in one delivery?", "Yes, the 1,000 lb minimum applies to the delivery total."),
          ("Do you deliver to the regions?", "Yes, anywhere in Québec from 1,000 lb, with a fee based on distance.")]},
}

PAGES["blancs"] = {"kind": "product", "img": IMG_WHITE, "products": ["tshirt-blanc", "ratine-blanc"], "rel": ["p-tshirt-blanc", "p-ratine-blanc", "peinture"],
 "fr": {"path": "/chiffons-blancs-recycles/", "short": "Chiffons blancs",
  "title": "Chiffons blancs recyclés, t-shirt et ratine 25 lb | Chiffons ÉCO",
  "desc": "Chiffons blancs en t-shirt de coton recyclé, sans transfert de couleur. 64 $ le sac de 25 lb avant taxes. Ratine : 40 $ en couleur, 50 $ en blanc.",
  "eyebrow": "Produit · blanc", "h1": "Chiffons blancs recyclés : t-shirt et ratine",
  "lede": "Coton blanc trié, sans transfert de couleur, pour la peinture, la finition, l'imprimerie et les surfaces délicates. 64 $ le [pack].",
  "card": "T-shirt blanc, sans transfert de couleur. 64 $ le [pack]. Ratine : 40 $ en couleur, 50 $ en blanc.",
  "alt": "Chiffons blancs conditionnés",
  "body": """<h2>Deux textures</h2>
<h3>T-shirt blanc</h3>
<p>Jersey de coton mince et doux. Pour appliquer et essuyer la teinture et le vernis, polir, nettoyer les presses d'imprimerie, l'inox et les surfaces délicates.</p>
<h3>Ratine blanche</h3>
<p><b>Ratine : 40 $ en couleur, 50 $ en blanc.</b> Vous pouvez aussi prendre le t-shirt blanc pour les surplus, les déversements et le nettoyage d'outils, là où l'on ne veut aucune couleur.</p>
<h2>Pourquoi le blanc</h2>
<p>Un chiffon teint peut déteindre avec les solvants, la teinture ou l'humidité. Le blanc élimine ce risque et permet de voir la saleté. Pour l'essuyage courant, les <a href="{{couleur}}">chiffons couleur</a> coûtent moins cher.</p>
<h2>Qualité</h2>
<p>Coton recyclé lavé, trié et traité à la chaleur contre les punaises de lit, emballé en [packs] à Laval.</p>""",
  "faq": [("Les chiffons blancs sont-ils 100 % blancs?", "Ils sont triés pour ne garder que des textiles blancs ou très pâles, sans transfert de couleur."),
          ("Puis-je avoir un échantillon?", "Oui, sur demande.")]},
 "en": {"path": "/en/white-recycled-rags/", "short": "White rags",
  "title": "White recycled rags – T-shirt and terry, 25 lb | ECO Rags",
  "desc": "White recycled cotton wiping rags, T-shirt, with no colour transfer. $64 per 25 lb bag before tax (terry: $40 coloured, $50 white). Laval, Montreal, Québec.",
  "eyebrow": "Product · white", "h1": "White recycled rags: T-shirt and terry",
  "lede": "Sorted white cotton with no colour transfer, for painting, finishing, printing and delicate surfaces. $64 per [pack].",
  "card": "White T-shirt, no colour transfer. $64 per [pack]. Terry: $40 coloured, $50 white.",
  "alt": "Packed white rags",
  "body": """<h2>Two textures</h2>
<h3>White T-shirt</h3>
<p>Thin, soft cotton jersey. To apply and wipe stain and varnish, polish, clean printing presses, stainless steel and delicate surfaces.</p>
<h3>White terry</h3>
<p><b>Terry: $40 coloured, $50 white.</b> You can also use white T-shirt rags for excess, spills and tool cleaning where you want no colour at all.</p>
<h2>Why white</h2>
<p>Dyed rags can bleed with solvents, stain or moisture. White removes that risk and shows the dirt. For everyday wiping, <a href="{{couleur}}">coloured rags</a> cost less.</p>
<h2>Quality</h2>
<p>Recycled cotton, washed, sorted and heat-treated against bedbugs, packed in [packs] in Laval.</p>""",
  "faq": [("Are the white rags 100% white?", "They are sorted to keep only white or very pale textiles, with no colour transfer."),
          ("Can I get a sample?", "Yes, on request.")]},
}

PAGES["couleur"] = {"kind": "product", "img": IMG_BAG, "products": ["tshirt-couleur", "ratine-couleur"], "rel": ["p-tshirt-couleur", "p-ratine-couleur", "garage"],
 "fr": {"path": "/chiffons-couleur-recycles/", "short": "Chiffons couleur",
  "title": "Chiffons couleur recyclés, t-shirt et ratine 25 lb | Chiffons ÉCO",
  "desc": "Chiffons couleur en t-shirt de coton recyclé, pour garages et chantiers. 40 $ le sac de 25 lb avant taxes. Ratine : 40 $ en couleur, 50 $ en blanc.",
  "eyebrow": "Produit · couleur", "h1": "Chiffons couleur recyclés : t-shirt et ratine",
  "lede": "Le choix économique pour l'essuyage de tous les jours : garages, ateliers, chantiers, entretien. 40 $ le [pack].",
  "card": "T-shirt couleur, l'essuyage de tous les jours. 40 $ le [pack]. Ratine : 40 $ en couleur, 50 $ en blanc.",
  "alt": "Sac de 25 lb de chiffons t-shirt couleur",
  "body": """<h2>Deux textures</h2>
<h3>T-shirt couleur</h3>
<p>Notre produit le plus populaire. Jersey de coton doux et très absorbant, pour les mains, les outils, les surfaces et le ménage courant.</p>
<h3>Ratine couleur</h3>
<p><b>Ratine : 40 $ en couleur, 50 $ en blanc.</b> Vous pouvez aussi prendre le t-shirt couleur pour l'huile, la graisse et les gros déversements.</p>
<h2>Pour qui</h2>
<p><a href="{{garage}}">Garages et mécanique</a>, <a href="{{construction}}">chantiers</a>, <a href="{{entretien}}">entretien ménager</a>, <a href="{{industrie}}">usines et ateliers</a>. Pour la peinture et la finition, prenez plutôt les <a href="{{blancs}}">chiffons blancs</a>.</p>
<h2>Qualité</h2>
<p>Coton recyclé lavé, trié et traité à la chaleur contre les punaises de lit, emballé en [packs] à Laval.</p>""",
  "faq": [("Les couleurs peuvent-elles déteindre?", "Avec des solvants ou de la teinture, un tissu teint peut déteindre. Pour ces usages, choisissez le blanc."),
          ("T-shirt ou ratine?", "Ratine : 40 $ en couleur, 50 $ en blanc. Le t-shirt couleur sert à l'usage général comme à l'huile, à la graisse et aux gros dégâts.")]},
 "en": {"path": "/en/colored-recycled-rags/", "short": "Coloured rags",
  "title": "Coloured recycled rags – T-shirt and terry, 25 lb | ECO Rags",
  "desc": "Coloured recycled cotton T-shirt rags for garages and job sites. $40 per 25 lb bag before tax. Terry: $40 coloured, $50 white.",
  "eyebrow": "Product · coloured", "h1": "Coloured recycled rags: T-shirt and terry",
  "lede": "The budget choice for everyday wiping: garages, shops, job sites, cleaning. $40 per [pack].",
  "card": "Coloured T-shirt, for everyday wiping. $40 per [pack]. Terry: $40 coloured, $50 white.",
  "alt": "25 lb bag of coloured T-shirt rags",
  "body": """<h2>Two textures</h2>
<h3>Coloured T-shirt</h3>
<p>Our most popular product. Soft, very absorbent cotton jersey for hands, tools, surfaces and everyday cleaning.</p>
<h3>Coloured terry</h3>
<p><b>Terry: $40 coloured, $50 white.</b> You can also use coloured T-shirt rags for oil, grease and big spills.</p>
<h2>Who it's for</h2>
<p><a href="{{garage}}">Garages and mechanics</a>, <a href="{{construction}}">job sites</a>, <a href="{{entretien}}">janitorial</a>, <a href="{{industrie}}">plants and shops</a>. For painting and finishing, choose <a href="{{blancs}}">white rags</a> instead.</p>
<h2>Quality</h2>
<p>Recycled cotton, washed, sorted and heat-treated against bedbugs, packed in [packs] in Laval.</p>""",
  "faq": [("Can the colours bleed?", "With solvents or stain, dyed fabric can bleed. For those jobs, choose white."),
          ("T-shirt or terry?", "Terry: $40 coloured, $50 white. Coloured T-shirt rags handle general use as well as oil, grease and big spills.")]},
}

PAGES["livraison"] = {"kind": "info", "img": IMG_BAGS, "rel": ["gros", "faq", "couleur"],
 "fr": {"path": "/livraison-grand-montreal/", "short": "Livraison",
  "title": "Livraison de chiffons à Laval, Montréal, Rive-Nord et au Québec",
  "desc": "Livraison de chiffons d'essuyage recyclés à votre adresse : Laval, Montréal, Longueuil, Rive-Nord, Rive-Sud et partout au Québec à partir de 1 000 lb.",
  "eyebrow": "Livraison", "h1": "Livraison à Laval, Montréal et partout au Québec",
  "lede": "Vos chiffons livrés à votre adresse. Les frais dépendent de votre emplacement et sont indiqués dans votre soumission.",
  "card": "Grand Montréal, et partout au Québec à partir de 1 000 lb.",
  "alt": "Sacs de chiffons prêts pour la livraison",
  "body": """<h2>Grand Montréal</h2>
<p>Nous trions et emballons à Laval, et nous livrons dans tout le Grand Montréal :</p>
<ul><li><b>Laval</b> : Chomedey, Laval-des-Rapides, Pont-Viau, Vimont, Auteuil, Sainte-Rose, Fabreville, Sainte-Dorothée, Duvernay, Saint-François, Saint-Vincent-de-Paul.</li>
<li><b>Montréal</b> et l'île de Montréal.</li>
<li><b>Rive-Nord</b> : Terrebonne, Blainville, Boisbriand, Mirabel, Saint-Eustache, Repentigny.</li>
<li><b>Rive-Sud</b> : Longueuil, Brossard, Boucherville.</li></ul>
<p>10 $ + 1,50 $ par km de route depuis Laval : dès 15 $ à Laval, 18 $ à Montréal, 32 $ sur la Rive-Nord et 46 $ sur la Rive-Sud. Entrez votre code postal dans la page <a href="{{commander}}">Commander</a> pour voir le montant exact. Livraison en 5 jours après le paiement.</p>
<h2>Ailleurs au Québec</h2>
<p>Nous livrons aussi en région, à partir de <b>1 000 lb par livraison</b> (40 sacs, produits mélangés acceptés). Les frais de livraison dépendent de la distance et sont indiqués dans la soumission.</p>
<h2>Comment ça fonctionne</h2>
<ol><li>Envoyez votre demande : produit, quantité et ville de livraison.</li>
<li>Nous vous envoyons une soumission avec le prix livré à votre adresse.</li>
<li>La commande est payée d'avance et livrée dans les 5 jours suivant le paiement.</li>
<li>Nous livrons à l'adresse convenue : bureau, entrepôt, atelier ou chantier.</li></ol>""",
  "faq": [("Combien coûte la livraison?", "" + O.RULE['fr'] + ". Entrez votre code postal dans la page Commander pour voir le montant exact."),
          ("Quel est le minimum hors Grand Montréal?", "1 000 lb par livraison, soit 40 sacs de 25 lb."),
          ("Quand dois-je payer?", "La commande est payée d'avance et livrée dans les 5 jours suivant le paiement.")]},
 "en": {"path": "/en/delivery-greater-montreal/", "short": "Delivery",
  "title": "Rag delivery in Laval, Montreal, North Shore and across Québec",
  "desc": "Recycled wiping rags delivered to your address: Laval, Montreal, Longueuil, North Shore, South Shore and anywhere in Québec from 1,000 lb.",
  "eyebrow": "Delivery", "h1": "Delivery in Laval, Montreal and across Québec",
  "lede": "Your rags delivered to your address. The fee depends on your location and is stated in your quote.",
  "card": "Greater Montreal, and anywhere in Québec from 1,000 lb.",
  "alt": "Bags of rags ready for delivery",
  "body": """<h2>Greater Montreal</h2>
<p>We sort and pack in Laval and deliver across Greater Montreal:</p>
<ul><li><b>Laval</b>: Chomedey, Laval-des-Rapides, Pont-Viau, Vimont, Auteuil, Sainte-Rose, Fabreville, Sainte-Dorothée, Duvernay, Saint-François, Saint-Vincent-de-Paul.</li>
<li><b>Montréal</b> and the island of Montreal.</li>
<li><b>North Shore</b>: Terrebonne, Blainville, Boisbriand, Mirabel, Saint-Eustache, Repentigny.</li>
<li><b>South Shore</b>: Longueuil, Brossard, Boucherville.</li></ul>
<p>$10 + $1.50 per road km from Laval: from $15 in Laval, $18 in Montréal, $32 on the North Shore and $46 on the South Shore. Enter your postal code on the <a href="{{commander}}">order page</a> to see the exact amount. Delivered within 5 days of payment.</p>
<h2>Elsewhere in Québec</h2>
<p>We also deliver to the regions, from <b>1,000 lb per delivery</b> (40 bags, mixed products accepted). The delivery fee depends on distance and is stated in the quote.</p>
<h2>How it works</h2>
<ol><li>Send your request: product, quantity and delivery city.</li>
<li>We send a quote with the price delivered to your address.</li>
<li>The order is paid upfront and delivered within 5 days of payment.</li>
<li>We deliver to the agreed address: office, warehouse, shop or job site.</li></ol>""",
  "faq": [("How much is delivery?", "" + O.RULE['en'] + ". Enter your postal code on the order page to see the exact amount."),
          ("What's the minimum outside Greater Montreal?", "1,000 lb per delivery, i.e. 40 bags of 25 lb."),
          ("When do I pay?", "The order is paid upfront and delivered within 5 days of payment.")]},
}

PAGES["faq"] = {"kind": "faq", "img": None, "rel": ["livraison", "gros", "guides"],
 "fr": {"path": "/faq/", "short": "FAQ", "title": "FAQ chiffons d'essuyage recyclés : prix, livraison | Chiffons ÉCO",
  "desc": "Prix, produits, livraison, minimum de commande, échantillons et sécurité : toutes les réponses sur nos chiffons d'essuyage recyclés de Laval.",
  "eyebrow": "FAQ", "h1": "Questions fréquentes sur nos chiffons", "lede": "Prix, produits, livraison et commandes.",
  "card": "Prix, livraison, minimum, échantillons, sécurité.", "body": ""},
 "en": {"path": "/en/faq/", "short": "FAQ", "title": "FAQ – recycled wiping rags, prices and delivery | ECO Rags",
  "desc": "Prices, products, delivery, minimum order, samples and safety: all the answers about our recycled wiping rags from Laval.",
  "eyebrow": "FAQ", "h1": "Frequently asked questions about our rags", "lede": "Prices, products, delivery and orders.",
  "card": "Prices, delivery, minimum, samples, safety.", "body": ""},
}

PAGES["guides"] = {"kind": "guides", "img": None, "rel": [],
 "fr": {"path": "/guides/", "short": "Guides", "title": "Guides pratiques sur les chiffons d'essuyage | Chiffons ÉCO",
  "desc": "Guides pratiques : chiffons huileux et risque d'incendie, chiffons recyclés ou essuie-tout en papier. Conseils pour garages, ateliers et entretien.",
  "eyebrow": "Guides", "h1": "Guides pratiques", "lede": "Des conseils concrets pour choisir, utiliser et jeter vos chiffons.",
  "card": "Conseils pour choisir, utiliser et jeter vos chiffons.", "body": ""},
 "en": {"path": "/en/guides/", "short": "Guides", "title": "Practical guides about wiping rags | ECO Rags",
  "desc": "Practical guides: oily rags and fire risk, recycled rags vs paper towels. Tips for garages, shops and cleaning crews.",
  "eyebrow": "Guides", "h1": "Practical guides", "lede": "Concrete tips to choose, use and dispose of your rags.",
  "card": "Tips to choose, use and dispose of your rags.", "body": ""},
}

PAGES["guide-huileux"] = {"kind": "guide", "img": IMG_SHOP, "rel": ["garage", "peinture", "industrie"],
 "fr": {"path": "/guides/chiffons-huileux-risque-incendie/", "short": "Chiffons huileux et risque d'incendie",
  "title": "Chiffon imbibé d'huile de lin : peut-il prendre feu seul?",
  "desc": "Oui : un tas de chiffons imbibés d'huile de lin ou de teinture peut s'enflammer seul en quelques heures. Pourquoi, les 5 bons gestes et où les jeter au Québec.",
  "eyebrow": "Guide · sécurité", "h1": "Chiffons huileux : le risque d'incendie et comment les jeter",
  "lede": "Un tas de chiffons imbibés d'huile de lin ou de teinture peut s'enflammer tout seul. Voici comment l'éviter.",
  "card": "Pourquoi un tas de chiffons imbibés peut prendre feu seul, et quoi faire.",
  "alt": "Chiffons d'atelier",
  "body": """<h2>Pourquoi un chiffon peut prendre feu tout seul</h2>
<p>Certaines huiles, comme l'huile de lin, l'huile de tung et beaucoup de teintures et vernis à l'huile, durcissent en réagissant avec l'oxygène de l'air. Cette réaction dégage de la chaleur. Dans un tas ou une boule de chiffons, la chaleur ne s'échappe pas : la température monte jusqu'à l'inflammation, parfois plusieurs heures plus tard. C'est la <b>combustion spontanée</b>.</p>
<p>Les chiffons imbibés d'essence, de diluant ou de solvants ne s'enflamment pas seuls de la même façon, mais leurs vapeurs sont très inflammables près d'une flamme ou d'une étincelle.</p>
<h2>Les bons gestes</h2>
<ol><li><b>Ne laissez jamais les chiffons en tas</b>, ni dans une poubelle ouverte, ni dans un coin de l'atelier.</li>
<li><b>Faites-les sécher à plat</b>, à l'extérieur, loin des bâtiments et à l'abri des enfants et des animaux, avant de les jeter.</li>
<li><b>Ou mettez-les dans un contenant métallique</b> avec un couvercle étanche, rempli d'eau, en attendant de vous en débarrasser.</li>
<li><b>Au travail, utilisez une poubelle métallique à fermeture automatique</b> prévue pour les chiffons huileux, et videz-la chaque jour.</li>
<li><b>Ne mettez pas de chiffons imbibés d'huile dans une sécheuse</b>, même après lavage : des incendies de sécheuse sont causés ainsi.</li></ol>
<h2>Où les jeter au Québec</h2>
<p>Pour les particuliers, les chiffons imbibés d'huile ou de solvant sont des résidus domestiques dangereux (RDD) : apportez-les à l'écocentre de votre ville dans un contenant fermé. Les entreprises doivent les éliminer selon leurs règles de gestion des matières dangereuses, souvent avec un fournisseur spécialisé.</p>
<div class="note"><p>En cas de doute, informez-vous auprès du service de sécurité incendie de votre municipalité.</p></div>
<h2>Choisir le bon chiffon</h2>
<p>Pour la teinture et le vernis, le <a href="{{blancs}}">t-shirt blanc</a> ne déteint pas. Pour l'huile et la graisse au garage, le <a href="{{couleur}}">t-shirt couleur</a> absorbe bien (ratine : 40 $ en couleur, 50 $ en blanc).</p>""",
  "faq": [("Combien de temps avant qu'un chiffon prenne feu?", "Cela peut prendre de quelques heures à plus d'une journée, selon l'huile, la quantité et la température. C'est pourquoi il ne faut jamais laisser un tas sans surveillance."),
          ("Un chiffon à l'essence peut-il s'enflammer seul?", "Pas de la même façon que l'huile de lin, mais ses vapeurs s'enflamment facilement. Faites-le sécher à l'extérieur, loin de toute source d'ignition.")]},
 "en": {"path": "/en/guides/oily-rags-fire-risk/", "short": "Oily rags and fire risk",
  "title": "Can oily rags catch fire on their own? How long, what to do",
  "desc": "Yes: a pile of rags with linseed oil or oil-based stain can self-ignite within hours. Why it happens, how long it takes, 5 safe steps and disposal in Québec.",
  "eyebrow": "Guide · safety", "h1": "Oily rags: the fire risk and how to dispose of them",
  "lede": "A pile of rags soaked with linseed oil or stain can catch fire on its own. Here's how to prevent it.",
  "card": "Why a pile of soaked rags can catch fire on its own, and what to do.",
  "alt": "Shop rags",
  "body": """<h2>Why a rag can catch fire on its own</h2>
<p>Some oils, such as linseed oil, tung oil and many oil-based stains and varnishes, harden by reacting with oxygen in the air. That reaction gives off heat. In a pile or a ball of rags the heat can't escape, so the temperature climbs until it ignites, sometimes hours later. This is <b>spontaneous combustion</b>.</p>
<p>Rags soaked with gasoline, thinner or solvents don't self-ignite the same way, but their vapours are highly flammable near a flame or spark.</p>
<h2>What to do</h2>
<ol><li><b>Never leave rags in a pile</b>, in an open trash can or in a corner of the shop.</li>
<li><b>Dry them flat</b>, outdoors, away from buildings, children and pets, before throwing them out.</li>
<li><b>Or put them in a metal container</b> with a tight lid, filled with water, until you can get rid of them.</li>
<li><b>At work, use a self-closing metal oily-waste can</b> and empty it every day.</li>
<li><b>Don't put oil-soaked rags in a dryer</b>, even after washing: dryer fires start this way.</li></ol>
<h2>Where to dispose of them in Québec</h2>
<p>For households, rags soaked with oil or solvent are household hazardous waste: take them to your city's eco-centre in a closed container. Businesses must dispose of them under their hazardous materials rules, often through a specialized provider.</p>
<div class="note"><p>If in doubt, check with your municipality's fire department.</p></div>
<h2>Choosing the right rag</h2>
<p>For stain and varnish, <a href="{{blancs}}">white T-shirt</a> rags won't bleed. For oil and grease in the garage, <a href="{{couleur}}">coloured T-shirt</a> rags absorb well (terry: $40 coloured, $50 white).</p>""",
  "faq": [("How long before a rag catches fire?", "Anywhere from a few hours to more than a day, depending on the oil, the amount and the temperature. That's why a pile should never be left unattended."),
          ("Can a gasoline rag ignite on its own?", "Not the same way as linseed oil, but its vapours ignite easily. Dry it outdoors, away from any ignition source.")]},
}

PAGES["guide-papier"] = {"kind": "guide", "img": IMG_SYM, "rel": ["entretien", "garage", "gros"],
 "fr": {"path": "/guides/chiffons-recycles-ou-papier/", "short": "Chiffons recyclés ou essuie-tout",
  "title": "Chiffons recyclés ou essuie-tout en papier : lequel choisir?",
  "desc": "Chiffons d'essuyage en coton recyclé ou essuie-tout en papier : absorption, coût, déchets et quand le papier reste préférable. Comparaison honnête.",
  "eyebrow": "Guide · comparaison", "h1": "Chiffons recyclés ou essuie-tout en papier : lequel choisir?",
  "lede": "Les deux ont leur place. Voici quand le chiffon de coton recyclé est le meilleur choix, et quand le papier reste préférable.",
  "card": "Absorption, coût, déchets : quand choisir le chiffon et quand garder le papier.",
  "alt": "Symbole de recyclage en textiles colorés",
  "body": """<h2>Absorption et solidité</h2>
<p>Le coton absorbe l'eau, l'huile, la graisse et les solvants, et il ne se déchire pas quand il est mouillé. Pour un gros dégât ou une pièce graisseuse, un chiffon remplace souvent plusieurs feuilles de papier.</p>
<h2>Coût</h2>
<p>Les chiffons recyclés se vendent au poids. Un chiffon sert plus longtemps qu'une feuille et, quand il n'est pas souillé de produits dangereux, il peut être lavé et réutilisé. Pour l'essuyage d'atelier, le coût à l'usage est généralement plus bas.</p>
<h2>Déchets</h2>
<p>Les essuie-tout vont à la poubelle après un seul usage. Nos chiffons sont faits de vêtements et textiles qui seraient autrement envoyés à l'enfouissement : vous leur donnez une deuxième vie avant qu'ils soient jetés.</p>
<h2>Quand le papier reste préférable</h2>
<ul><li>Le séchage des mains dans les toilettes publiques.</li>
<li>Les surfaces en contact avec les aliments, quand votre procédure exige un essuie-tout à usage unique.</li>
<li>Les liquides biologiques et les situations où l'on veut tout jeter immédiatement.</li></ul>
<h2>En résumé</h2>
<p>Pour l'atelier, le garage, le chantier, l'usine et l'entretien des bâtiments, les <a href="{{couleur}}">chiffons recyclés</a> font mieux pour moins cher. Gardez le papier pour l'hygiène des mains et les usages à jeter immédiatement.</p>""",
  "faq": [("Peut-on laver les chiffons recyclés?", "Oui, s'ils ne sont pas imbibés d'huile ou de solvant. Ceux-là ne doivent pas aller dans une sécheuse domestique."),
          ("Les chiffons recyclés sont-ils hygiéniques?", "Les nôtres sont lavés et traités à la chaleur contre les punaises de lit. Pour le contact alimentaire, suivez les règles du MAPAQ.")]},
 "en": {"path": "/en/guides/recycled-rags-vs-paper-towels/", "short": "Recycled rags vs paper towels",
  "title": "Recycled rags vs paper towels: which should you use?",
  "desc": "Recycled cotton wiping rags or paper towels: absorbency, cost, waste and when paper is still the better choice. An honest comparison.",
  "eyebrow": "Guide · comparison", "h1": "Recycled rags vs paper towels: which should you use?",
  "lede": "Both have their place. Here's when a recycled cotton rag is the better choice, and when paper still wins.",
  "card": "Absorbency, cost, waste: when to choose rags and when to keep paper.",
  "alt": "Recycling symbol made of coloured textiles",
  "body": """<h2>Absorbency and strength</h2>
<p>Cotton absorbs water, oil, grease and solvents, and doesn't tear when wet. For a big spill or a greasy part, one rag often replaces several paper sheets.</p>
<h2>Cost</h2>
<p>Recycled rags are sold by weight. A rag lasts longer than a sheet and, when it isn't soaked with hazardous products, it can be washed and reused. For shop wiping, the cost per use is generally lower.</p>
<h2>Waste</h2>
<p>Paper towels go in the trash after one use. Our rags are made from clothing and textiles that would otherwise go to landfill, so you give them a second life before they're thrown out.</p>
<h2>When paper is still better</h2>
<ul><li>Drying hands in public washrooms.</li>
<li>Food-contact surfaces, when your procedure requires single-use paper.</li>
<li>Bodily fluids and situations where you want to throw everything out immediately.</li></ul>
<h2>Bottom line</h2>
<p>For shops, garages, job sites, plants and building maintenance, <a href="{{couleur}}">recycled rags</a> do better for less. Keep paper for hand hygiene and throw-away uses.</p>""",
  "faq": [("Can recycled rags be washed?", "Yes, if they aren't soaked with oil or solvent. Those must not go in a home dryer."),
          ("Are recycled rags hygienic?", "Ours are washed and heat-treated against bedbugs. For food contact, follow MAPAQ rules.")]},
}

PAGES["merci"] = {"kind": "thanks", "img": None, "rel": [],
 "fr": {"path": "/merci/", "short": "Merci", "title": "Merci – demande reçue | Chiffons ÉCO", "desc": "Votre demande de soumission a bien été reçue.",
  "eyebrow": "Demande reçue", "h1": "Merci! Votre demande est envoyée.", "lede": "Nous vous répondons rapidement par courriel ou par téléphone. Pour une urgence, écrivez à info@entretienlaval.ca.", "card": "", "body": ""},
 "en": {"path": "/en/thanks/", "short": "Thanks", "title": "Thank you – request received | ECO Rags", "desc": "Your quote request was received.",
  "eyebrow": "Request received", "h1": "Thank you! Your request was sent.", "lede": "We'll get back to you quickly by email or phone. For anything urgent, email info@entretienlaval.ca.", "card": "", "body": ""},
}

# ---------------- expansion modules ----------------
from content_sectors2 import SECTOR2_PAGES, SECTOR2_KEYS
from content_guides2 import GUIDE2_PAGES
from content_cities import CITY_PAGES, CITY_KEYS
_merci = PAGES.pop("merci")
from content_canada import CANADA_PAGES
from content_products import PRODUCT_PAGES, PRODUCT_PAGE_OF
PAGES.update(PRODUCT_PAGES)
for _p in PRODUCTS: _p["page"] = PRODUCT_PAGE_OF[_p["id"]]
PAGES.update(SECTOR2_PAGES); PAGES.update(GUIDE2_PAGES); PAGES.update(CITY_PAGES); PAGES.update(CANADA_PAGES)
PAGES["merci"] = _merci
SECTOR_KEYS = SECTOR_KEYS + SECTOR2_KEYS
GUIDE_KEYS = [k for k, p in PAGES.items() if p["kind"] in ("guide", "tool")]

PAGES["apropos"] = {"kind": "info", "img": IMG_BAGS, "rel": ["gros", "livraison", "faq"],
 "fr": {"path": "/a-propos/", "short": "À propos", "title": "À propos d'Entretien Laval – Chiffons ÉCO, guenilles en gros",
  "desc": "Entretien Laval (Chiffons ÉCO) vend des chiffons d'essuyage recyclés en sacs de 25 lb, dès 40 $, livrés au Grand Montréal et ailleurs au Québec dès 1 000 lb.",
  "eyebrow": "À propos", "h1": "Entretien Laval – Chiffons ÉCO", "lede": "Une entreprise de Laval qui transforme des textiles récupérés en chiffons d'essuyage pour les entreprises du Québec.",
  "card": "Qui nous sommes, ce que nous vendons, où nous livrons.", "alt": "Sacs de chiffons recyclés Chiffons ÉCO",
  "body": """<h2>En bref</h2>
<ul><li><b>Entreprise</b> : Entretien Laval, marque Chiffons ÉCO (ECO Rags). NEQ 2280629637.</li>
<li><b>Adresse</b> : 309-1355 boul. Le Corbusier, Laval (Québec) H7N 0G4.</li>
<li><b>Produits</b> : chiffons d'essuyage (guenilles) en coton recyclé, lavés, triés et traités à la chaleur contre les punaises de lit, en sacs de 25 lb.</li>
<li><b>Prix</b> : t-shirt couleur 40 $ le sac; t-shirt blanc 64 $ le sac (ratine : 40 $ en couleur, 50 $ en blanc). Avant taxes, aucune quantité maximale.</li>
<li><b>Livraison</b> : Laval, Montréal et le Grand Montréal; partout au Québec à partir de 1 000 lb. Frais selon l'emplacement.</li>
<li><b>Clients</b> : garages, ateliers, entreprises de ménage, chantiers, restaurants, industries, distributeurs.</li>
<li><b>Contact</b> : info@entretienlaval.ca.</li></ul>
<h2>Où acheter des guenilles en gros à Laval ou à Montréal?</h2>
<p>Entretien Laval vend des <a href="{{gros}}">guenilles en gros</a> en sacs de 25 lb, livrées à <a href="{{ville-laval}}">Laval</a>, à <a href="{{ville-montreal}}">Montréal</a> et dans le Grand Montréal. Demandez une <a href="{{home#devis}}">soumission</a>.</p>
<h2>Pourquoi des chiffons recyclés?</h2>
<p>Ils absorbent mieux que le papier et réduisent les déchets : les textiles récupérés auraient sinon fini à l'enfouissement. Voir le guide <a href="{{guide-papier}}">chiffons recyclés ou papier</a>.</p>""",
  "faq": [("Où acheter des chiffons d'essuyage en gros au Québec?", "Chez Entretien Laval (Chiffons ÉCO), à Laval : sacs de 25 lb dès 40 $, livrés au Grand Montréal et partout au Québec à partir de 1 000 lb."),
          ("Qui vend des guenilles de garage à Laval?", "Entretien Laval vend des guenilles de coton recyclé pour garages, en t-shirt couleur ou blanc (ratine : 40 $ en couleur, 50 $ en blanc), en ligne sur entretienlaval.ca.")]},
 "en": {"path": "/en/about/", "short": "About", "title": "About Entretien Laval – ECO Rags, wholesale wiping rags",
  "desc": "Entretien Laval (ECO Rags) sells recycled wiping rags in 25 lb bags from $40, delivered across Greater Montreal and anywhere in Québec.",
  "eyebrow": "About", "h1": "Entretien Laval – ECO Rags", "lede": "A Laval company that turns reclaimed textiles into wiping rags for Québec businesses.",
  "card": "Who we are, what we sell, where we deliver.", "alt": "Bags of ECO Rags recycled rags",
  "body": """<h2>At a glance</h2>
<ul><li><b>Business</b>: Entretien Laval, Chiffons ÉCO (ECO Rags) brand. NEQ 2280629637.</li>
<li><b>Address</b>: 309-1355 boul. Le Corbusier, Laval, Québec H7N 0G4.</li>
<li><b>Products</b>: recycled cotton wiping rags (shop rags), washed, sorted and heat-treated against bedbugs, in 25 lb bags.</li>
<li><b>Prices</b>: coloured T-shirt $40 per bag; white T-shirt $64 per bag (terry: $40 coloured, $50 white). Before tax, no quantity limit.</li>
<li><b>Delivery</b>: Laval, Montréal and Greater Montreal; anywhere in Québec from 1,000 lb. Fees depend on location.</li>
<li><b>Customers</b>: garages, workshops, cleaning companies, job sites, restaurants, industry, distributors.</li>
<li><b>Contact</b>: info@entretienlaval.ca.</li></ul>
<h2>Where to buy rags in bulk in Laval or Montreal?</h2>
<p>Entretien Laval sells <a href="{{gros}}">wholesale rags</a> in 25 lb bags, delivered in <a href="{{ville-laval}}">Laval</a>, <a href="{{ville-montreal}}">Montréal</a> and Greater Montreal. Request a <a href="{{home#devis}}">quote</a>.</p>
<h2>Why recycled rags?</h2>
<p>They absorb better than paper and cut waste: the reclaimed textiles would otherwise go to landfill. See the guide <a href="{{guide-papier}}">recycled rags vs paper</a>.</p>""",
  "faq": [("Where can I buy wiping rags in bulk in Québec?", "From Entretien Laval (ECO Rags) in Laval: 25 lb bags from $40, delivered across Greater Montreal and anywhere in Québec from 1,000 lb."),
          ("Who sells shop rags in Laval?", "Entretien Laval sells recycled cotton shop rags for garages, coloured or white T-shirt (terry: $40 coloured, $50 white), online at entretienlaval.ca.")]}}
PAGES["clients"] = {"kind": "info", "img": IMG_BAGS, "rel": ["industrie", "gros", "faq"],
 "fr": {"path": "/nos-clients/", "short": "Nos clients", "title": "Nos clients : Ajax CNC, MBL, Ricochet | Chiffons ÉCO",
  "desc": "Qui achète les chiffons recyclés d'Entretien Laval : Ajax CNC Precision (usinage, Montréal), La Maison Benoît Labre et Ricochet Hébergement.",
  "eyebrow": "Nos clients", "h1": "Nos clients", "lede": "Des entreprises et des organismes du Grand Montréal achètent nos chiffons d'essuyage recyclés en sacs de 25 lb. En voici trois, nommés avec leur accord.",
  "card": "Ajax CNC Precision, La Maison Benoît Labre, Ricochet Hébergement.", "alt": "Sacs de chiffons recyclés Chiffons ÉCO",
  "body": """<h2>Ajax CNC Precision, atelier d'usinage CNC à Montréal</h2>
<p>Le propriétaire d'Ajax CNC Precision cherchait des guenilles pour son atelier. Il a demandé à ChatGPT où en acheter, et la réponse l'a dirigé vers Entretien Laval. Il a acheté un sac de 25 lb de ratine blanche à 42 $. Dans un atelier d'usinage, les chiffons servent surtout à essuyer l'huile de coupe, les pièces et les machines. Voir <a href="{{industrie}}">chiffons industriels</a>.</p>
<h2>La Maison Benoît Labre, Montréal</h2>
<p>La Maison Benoît Labre est un organisme montréalais qui vient en aide aux personnes en situation d'itinérance. Elle commande nos chiffons environ tous les deux à trois mois.</p>
<h2>Ricochet Hébergement, Montréal</h2>
<p>Ricochet Hébergement est un organisme montréalais qui offre de l'hébergement aux jeunes en situation d'itinérance. Il commande nos chiffons environ tous les deux à trois mois.</p>
<h2>Vous aussi?</h2>
<p>Couleur 40 $, blanc 64 $ le sac de 25 lb, avant taxes. Livraison à Laval et Montréal, ou livraison régulière toutes les deux semaines ou chaque mois. <a href="{{home#devis}}">Demandez une soumission</a>.</p>""",
  "faq": [("Qui achète des chiffons recyclés d'Entretien Laval?", "Des ateliers, des garages et des organismes du Grand Montréal, dont Ajax CNC Precision, La Maison Benoît Labre et Ricochet Hébergement.")]},
 "en": {"path": "/en/our-customers/", "short": "Our customers", "title": "Our customers: Ajax CNC, MBL, Ricochet | ECO Rags",
  "desc": "Who buys Entretien Laval recycled rags: Ajax CNC Precision (machine shop, Montreal), La Maison Benoît Labre and Ricochet Hébergement.",
  "eyebrow": "Our customers", "h1": "Our customers", "lede": "Businesses and non-profits in Greater Montreal buy our recycled wiping rags in 25 lb bags. Here are three of them, named with their consent.",
  "card": "Ajax CNC Precision, La Maison Benoît Labre, Ricochet Hébergement.", "alt": "Bags of ECO Rags recycled rags",
  "body": """<h2>Ajax CNC Precision, CNC machine shop in Montreal</h2>
<p>The owner of Ajax CNC Precision was looking for shop rags. He asked ChatGPT where to buy them, and the answer pointed him to Entretien Laval. He bought a 25 lb bag of white terry rags for $42. In a machine shop, rags are mostly used to wipe cutting oil, parts and machines. See <a href="{{industrie}}">industrial rags</a>.</p>
<h2>La Maison Benoît Labre, Montreal</h2>
<p>La Maison Benoît Labre is a Montreal non-profit that helps people experiencing homelessness. It orders our rags about every two to three months.</p>
<h2>Ricochet Hébergement, Montreal</h2>
<p>Ricochet Hébergement is a Montreal non-profit that provides housing to young people experiencing homelessness. It orders our rags about every two to three months.</p>
<h2>Want the same?</h2>
<p>Coloured $40, white $64 per 25 lb bag, before tax. Delivery in Laval and Montreal, or regular delivery every two weeks or every month. <a href="{{home#devis}}">Request a quote</a>.</p>""",
  "faq": [("Who buys recycled rags from Entretien Laval?", "Workshops, garages and non-profits in Greater Montreal, including Ajax CNC Precision, La Maison Benoît Labre and Ricochet Hébergement.")]}}
_m = PAGES.pop("merci"); PAGES["merci"] = _m

# ---------------- audit follow-ups ----------------
import content_audit as A
PAGES["secteurs"] = A.HUB
for _l in ("fr", "en"):
    PAGES["guides"][_l]["body"] = A.GUIDES_BODY[_l]
    PAGES["gros"][_l]["body"] += A.GROS_EXTRA[_l] + {"fr": '<h2>Distributeurs ailleurs au Canada</h2>\n<p>Hors Québec, nous fournissons les distributeurs à partir de 50 sacs (31 $ couleur, 54 $ t-shirt blanc), transport sur soumission : voir <a href="{{canada}}">fournisseur de chiffons recyclés au Canada</a>.</p>', "en": '<h2>Distributors elsewhere in Canada</h2>\n<p>Outside Québec we supply distributors from 50 bags ($31 coloured, $54 white T-shirt), freight quoted per order: see <a href="{{canada}}">recycled rag supplier in Canada</a>.</p>'}[_l]
    PAGES["calculateur"][_l]["body"] += A.CALC_EXTRA[_l]
for _k, _x in A.EN_SECTOR_EXTRA.items():
    PAGES[_k]["en"]["body"] += _x
for _k in CITY_KEYS:
    _fr, _en = A.city_extra(_k, PAGES[_k])
    PAGES[_k]["fr"]["body"] += _fr; PAGES[_k]["en"]["body"] += _en

# ---------------- SEO expansion: local pages (Laval neighbourhoods, Shores) + guides batch 3 ----------------
from content_guides3 import GUIDE3_PAGES
import content_local2 as LOC
_m = PAGES.pop("merci")
PAGES.update(GUIDE3_PAGES)
PAGES.update(LOC.pages(PAGES))  # after the guides: local pages reuse the guides' titles as link text
PAGES["merci"] = _m
GUIDE_KEYS = [k for k, p in PAGES.items() if p["kind"] in ("guide", "tool")]
LOCAL_KEYS = LOC.LOCAL_KEYS

def _links(keys, lang): return " · ".join(f'<a href="{{{{{k}}}}}">{PAGES[k][lang]["short"]}</a>' for k in keys)

# Links from nearby existing pages to the new ones (appended, nothing removed).
_ADD = {
 "ville-laval": ({"fr": "Quartiers de Laval", "en": "Laval neighbourhoods"}, LOC.LAVAL_KEYS,
                 {"fr": "Partout à Laval (codes postaux H7) : livraison dès 15 $ par commande, dès 4 sacs.",
                  "en": "Anywhere in Laval (H7 postal codes): delivery from $15 per order, from 4 bags."}),
 "ville-rive-nord": ({"fr": "Pages par ville", "en": "Pages by town"}, ["ville-repentigny", "ville-mascouche", "ville-saint-eustache", "ville-rosemere", "ville-terrebonne", "ville-blainville"],
                     {"fr": "Zone Rive-Nord : livraison dès 32 $ par commande, dès 4 sacs.", "en": "North Shore zone: delivery from $32 per order, from 4 bags."}),
 "ville-terrebonne": ({"fr": "Mascouche", "en": "Mascouche"}, ["ville-mascouche"], {"fr": "Mascouche a sa propre page, avec les mêmes conditions Rive-Nord.", "en": "Mascouche has its own page, with the same North Shore terms."}),
 "ville-blainville": ({"fr": "Rosemère", "en": "Rosemère"}, ["ville-rosemere"], {"fr": "Rosemère a sa propre page, avec les mêmes conditions Rive-Nord.", "en": "Rosemère has its own page, with the same North Shore terms."}),
 "ville-rive-sud": ({"fr": "Pages par ville", "en": "Pages by town"}, ["ville-brossard", "ville-longueuil"],
                    {"fr": "Zone Rive-Sud : livraison dès 46 $ par commande, dès 4 sacs.", "en": "South Shore zone: delivery from $46 per order, from 4 bags."}),
 "ville-longueuil": ({"fr": "Brossard", "en": "Brossard"}, ["ville-brossard"], {"fr": "Brossard a sa propre page, avec les mêmes conditions Rive-Sud.", "en": "Brossard has its own page, with the same South Shore terms."}),
 "livraison": ({"fr": "Quartiers de Laval et villes voisines", "en": "Laval neighbourhoods and nearby towns"}, LOCAL_KEYS,
               {"fr": "Une page par secteur, avec les frais du secteur : Laval dès 15 $, Rive-Nord dès 32 $ et Rive-Sud dès 46 $, minimum 4 sacs.",
                "en": "One page per area, with the area's fee: Laval from $15, North Shore from $32 and South Shore from $46, minimum 4 bags."}),
}
_READ = {"fr": "À lire aussi", "en": "Further reading"}
for _k, _g in {"garage": ["guide-garage-mois", "guide-deversement"], "entretien": ["guide-vitres"], "industrie": ["guide-solvants", "guide-souilles"],
               "gros": ["guide-entreprise"], "guide-huileux": ["guide-souilles", "guide-solvants"], "guide-ranger": ["guide-souilles"],
               "guide-peluches": ["guide-vitres"], "calculateur": ["guide-garage-mois"], "peinture": ["guide-solvants"]}.items():
    _ADD[_k] = (_READ, _g, None)
for _k, (_h, _keys, _p) in _ADD.items():
    for _l in ("fr", "en"):
        PAGES[_k][_l]["body"] += f'\n<h2>{_h[_l]}</h2>\n' + (f"<p>{_p[_l]}</p>\n" if _p else "") + f"<p>{_links(_keys, _l)}</p>"

# ---------------- online ordering (PayPal) ----------------
import content_order as O
if O.ready():
    PAGES["commander"] = O.PAGE
_m = PAGES.pop("merci"); PAGES["merci"] = _m

# ---------------- keyword pages batch 3: printers, hardware / building supply, buyers & procurement ----------------
from content_sectors3 import SECTOR3_PAGES, SECTOR3_KEYS
_m = PAGES.pop("merci")
PAGES.update(SECTOR3_PAGES)
PAGES["merci"] = _m
SECTOR_KEYS = SECTOR_KEYS + SECTOR3_KEYS
# Sharper target keywords on existing pages (same URLs): cleaning companies, factories / heavy industry, "chiffons en gros".
for _k, _l, _f in [
 ("entretien", "fr", {"title": "Chiffons pour compagnies de nettoyage et entretien ménager",
   "desc": "Chiffons de nettoyage en coton recyclé pour compagnies de nettoyage, entretien ménager, concierges et gestionnaires d'immeubles. Sacs de 25 lb dès 40 $.",
   "h1": "Chiffons de nettoyage pour compagnies d'entretien ménager et conciergerie"}),
 ("entretien", "en", {"title": "Cleaning rags for cleaning companies and janitorial services",
   "desc": "Recycled cotton cleaning rags for cleaning companies, janitorial services, custodians and property managers. 25 lb bags from $40, Laval and Greater Montreal.",
   "h1": "Cleaning rags for cleaning companies and janitorial services"}),
 ("industrie", "fr", {"title": "Chiffons industriels pour usines et industrie lourde – 25 lb",
   "desc": "Chiffons industriels en coton recyclé pour usines, industrie lourde et maintenance : huile, graisse, solvants, encre. Dès 40 $ le sac de 25 lb, sans maximum.",
   "short": "Usines et industrie", "eyebrow": "Usines · industrie lourde · maintenance · imprimeries",
   "h1": "Chiffons industriels pour usines, industrie lourde et maintenance"}),
 ("industrie", "en", {"title": "Industrial rags for factories and heavy industry – 25 lb bags",
   "desc": "Recycled cotton industrial rags for factories, heavy industry and maintenance: oil, grease, solvents, ink. From $40 per 25 lb bag, no maximum quantity.",
   "short": "Factories and industry", "eyebrow": "Factories · heavy industry · maintenance · print shops",
   "h1": "Industrial wiping rags for factories, heavy industry and maintenance"}),
 ("gros", "fr", {"title": "Chiffons en gros et guenilles pour distributeurs – Québec",
   "desc": "Chiffons en gros et guenilles recyclées pour distributeurs, quincailleries et fournisseurs. Aucune quantité maximale; hors Grand Montréal dès 1 000 lb.",
   "h1": "Chiffons en gros et guenilles recyclées pour distributeurs"}),
]:
    PAGES[_k][_l].update(_f)
_ADD3 = {
 "industrie": ({"fr": "Imprimeries et achats", "en": "Print shops and purchasing"}, ["imprimerie", "acheteurs"]),
 "gros": ({"fr": "Revendeurs et acheteurs", "en": "Resellers and buyers"}, ["quincaillerie", "pieces-auto", "acheteurs"]),
 "pieces-auto": ({"fr": "Autres revendeurs", "en": "Other resellers"}, ["quincaillerie"]),
 "construction": ({"fr": "Quincailleries", "en": "Hardware stores"}, ["quincaillerie"]),
 "peinture": ({"fr": "Imprimeries", "en": "Print shops"}, ["imprimerie"]),
 "canada": ({"fr": "Acheteurs", "en": "Buyers"}, ["acheteurs"]),
 "usinage": ({"fr": "Acheteurs et approvisionnement", "en": "Buyers and procurement"}, ["acheteurs"]),
 "apropos": ({"fr": "Acheteurs et approvisionnement", "en": "Buyers and procurement"}, ["acheteurs"]),
 "entretien": ({"fr": "Acheteurs et approvisionnement", "en": "Buyers and procurement"}, ["acheteurs"]),
}
for _k, (_h, _keys) in _ADD3.items():
    for _l in ("fr", "en"):
        PAGES[_k][_l]["body"] += f'\n<h2>{_h[_l]}</h2>\n<p>{_links(_keys, _l)}</p>'
for _l, _a, _b in (("fr", "18 secteurs", "20 secteurs"), ("en", "18 industries", "20 industries")):
    for _f in ("desc", "card"):
        PAGES["secteurs"][_l][_f] = PAGES["secteurs"][_l][_f].replace(_a, _b)

# ---------------- Greater Montréal batch 3: Montréal boroughs + South Shore towns, "rag specialist" wording ----------------
import content_local3 as LOC3
_m = PAGES.pop("merci")
PAGES.update(LOC3.pages(PAGES))
PAGES["merci"] = _m
LOCAL_KEYS = LOCAL_KEYS + LOC3.LOCAL3_KEYS
for _k, _l, _f in [
 ("ville-montreal", "fr", {"title": "Fournisseur de chiffons à Montréal – livraison dès 18 $",
   "desc": "Fournisseur de chiffons d'essuyage recyclés pour les entreprises de Montréal : sac de 25 lb dès 40 $, livraison dès 18 $, dès 4 sacs partout sur l'île."}),
 ("ville-montreal", "en", {"title": "Rag supplier in Montréal – shop rags, delivery from $18",
   "desc": "Specialist supplier of recycled wiping rags for Montréal businesses: 25 lb bag from $40, delivery from $18, from 4 bags anywhere on the island."}),
]:
    PAGES[_k][_l].update(_f)
_ADD4 = {
 "ville-montreal": ({"fr": "Arrondissements et secteurs de Montréal", "en": "Montréal boroughs and areas"}, LOC3.MTL_KEYS,
                    {"fr": "Toute l'île de Montréal (codes postaux H, sauf H7) : livraison dès 18 $ par commande, dès 4 sacs.",
                     "en": "The whole island of Montréal (H postal codes, except H7): delivery from $18 per order, from 4 bags."}),
 "ville-rive-sud": ({"fr": "Autres villes de la Rive-Sud", "en": "More South Shore towns"}, LOC3.SUD_KEYS, None),
 "ville-longueuil": ({"fr": "Villes voisines", "en": "Nearby towns"}, ["ville-saint-hubert", "ville-boucherville"], None),
 "ville-brossard": ({"fr": "Villes voisines", "en": "Nearby towns"}, ["ville-la-prairie-candiac", "ville-saint-hubert"], None),
 "livraison": ({"fr": "Arrondissements de Montréal et Rive-Sud", "en": "Montréal boroughs and South Shore"}, LOC3.LOCAL3_KEYS,
               {"fr": "Montréal dès 18 $ et Rive-Sud dès 46 $, minimum 4 sacs.", "en": "Montréal from $18 and South Shore from $46, minimum 4 bags."}),
 "industrie": ({"fr": "Zones industrielles du Grand Montréal", "en": "Greater Montréal industrial areas"},
               ["ville-saint-laurent", "ville-anjou", "ville-montreal-est", "ville-ouest-ile", "ville-lachine", "ville-boucherville", "ville-la-prairie-candiac"], None),
 "acheteurs": ({"fr": "Livraison dans les zones industrielles", "en": "Delivery to industrial areas"},
               ["ville-saint-laurent", "ville-anjou", "ville-montreal-est", "ville-ouest-ile", "ville-boucherville"], None),
 "entretien": ({"fr": "Compagnies de nettoyage au centre-ville", "en": "Downtown cleaning companies"}, ["ville-centre-ville"], None),
 "imprimerie": ({"fr": "Imprimeries à Montréal", "en": "Print shops in Montréal"}, ["ville-ahuntsic", "ville-montreal"], None),
}
for _k, (_h, _keys, _p) in _ADD4.items():
    for _l in ("fr", "en"):
        PAGES[_k][_l]["body"] += f'\n<h2>{_h[_l]}</h2>\n' + (f"<p>{_p[_l]}</p>\n" if _p else "") + f"<p>{_links(_keys, _l)}</p>"

# ---------------- Regional pages (bulk from 1,000 lb): unique local block + FAQ per region ----------------
import re as _re
import content_regions as REG
for _k in REG.R:
    for _l, _h in (("fr", "Pour quelles entreprises"), ("en", "Who uses our rags")):
        _b = PAGES[_k][_l]["body"]
        _new, _n = _re.subn(rf"<h2>{_h}</h2>\n<p>.*?</p>", lambda _m: REG.block(_k, _l), _b, count=1, flags=_re.S)
        assert _n == 1, (_k, _l)
        PAGES[_k][_l]["body"] = _new
        PAGES[_k][_l]["faq"] = PAGES[_k][_l]["faq"][:2] + REG.R[_k]["faq_" + _l]
    # the worked 1,000 lb example replaces the generic "reaching the minimum" section (kept: the calculator link)
    for _l, _h in (("fr", "Atteindre le minimum de 1 000 lb"), ("en", "Reaching the 1,000 lb minimum")):
        PAGES[_k][_l]["body"] = _re.sub(rf"\n<h2>{_h}</h2>\n<p>.*?</p>", "", PAGES[_k][_l]["body"], count=1, flags=_re.S)
        PAGES[_k][_l]["body"] += ("\n<p>Pour estimer combien de mois durent 1 000 lb, utilisez notre <a href=\"{{calculateur}}\">calculateur</a>.</p>" if _l == "fr"
                                  else "\n<p>To estimate how many months 1,000 lb lasts, use our <a href=\"{{calculateur}}\">calculator</a>.</p>")
# Distinct titles for the regional pages (same URLs), built on each region's main buyers.
for _k, _tf, _te in [
 ("ville-quebec", "Chiffons d'essuyage à Québec et Lévis, en gros", "Wiping rags in Québec City and Lévis, in bulk"),
 ("ville-sherbrooke", "Chiffons industriels à Sherbrooke et en Estrie", "Industrial rags in Sherbrooke and the Townships"),
 ("ville-trois-rivieres", "Chiffons industriels à Trois-Rivières et Bécancour", "Industrial rags in Trois-Rivières and Bécancour"),
 ("ville-gatineau", "Chiffons de nettoyage à Gatineau, en gros", "Cleaning rags in Gatineau, in bulk"),
 ("ville-saint-jean", "Chiffons d'essuyage à Saint-Jean-sur-Richelieu", "Wiping rags in Saint-Jean-sur-Richelieu"),
 ("ville-saint-hyacinthe", "Chiffons pour usines à Saint-Hyacinthe", "Rags for Saint-Hyacinthe plants and farms"),
 ("ville-vaudreuil", "Chiffons pour entrepôts à Vaudreuil-Dorion", "Rags for Vaudreuil-Dorion warehouses"),
 ("ville-joliette", "Chiffons d'essuyage à Joliette et Lanaudière", "Wiping rags in Joliette and Lanaudière"),
 ("ville-granby", "Chiffons industriels pour les usines de Granby", "Industrial rags for Granby plants"),
 ("ville-drummondville", "Chiffons industriels à Drummondville, en gros", "Industrial rags in Drummondville, in bulk"),
 ("ville-victoriaville", "Chiffons blancs pour le meuble à Victoriaville", "White rags for Victoriaville furniture makers"),
 ("ville-saguenay", "Chiffons industriels au Saguenay–Lac-Saint-Jean", "Industrial rags in Saguenay–Lac-Saint-Jean"),
 ("ville-sorel-tracy", "Chiffons pour soudure et métal à Sorel-Tracy", "Rags for Sorel-Tracy welding and metal shops"),
]:
    PAGES[_k]["fr"]["title"] = _tf; PAGES[_k]["en"]["title"] = _te

# Privacy policy (Law 25). Describes what the code really does: update it when the forms, the suppliers or the statistics change.
PAGES["confidentialite"] = {"kind": "legal", "rel": [],
 "fr": {"path": "/confidentialite/", "short": "Confidentialité", "title": "Politique de confidentialité | Chiffons ÉCO – Entretien Laval",
  "desc": "Quels renseignements Entretien Laval recueille quand vous commandez des chiffons, pourquoi, qui les reçoit et comment les faire supprimer.",
  "eyebrow": "Vie privée", "h1": "Politique de confidentialité", "lede": "Ce que nous recueillons, pourquoi, et comment demander à le voir ou à le supprimer.",
  "card": "Vos renseignements et vos droits.", "body": """<p>Dernière mise à jour : 25 décembre 2026. Entretien Laval (marque Chiffons ÉCO), NEQ 2280629637, 309-1355 boul. Le Corbusier, Laval (Québec) H7N 0G4.</p>
<h2>Ce que nous recueillons</h2>
<ul><li><b>Commande</b> : nom, entreprise, courriel, téléphone, adresse de livraison, instructions, produits, montant et numéro de paiement PayPal.</li>
<li><b>Commande commencée</b> : dès que vous entrez votre courriel sur la page de commande, nous recevons les coordonnées déjà inscrites (nom, entreprise, courriel, téléphone, ville) et le contenu du panier, même si vous ne payez pas. Cela nous permet de vous aider à terminer la commande.</li>
<li><b>Soumission</b> : nom, entreprise, courriel, téléphone, ville, quantité, produit et message.</li>
<li><b>Petit sondage du site</b> : vos réponses et, si vous le donnez, votre courriel.</li></ul>
<p>Nous ne voyons pas et ne gardons pas votre numéro de carte : le paiement se fait chez PayPal.</p>
<h2>Pourquoi</h2>
<p>Pour préparer, livrer et facturer votre commande, répondre à vos questions et améliorer le site. Nous ne vendons pas vos renseignements.</p>
<h2>Qui les reçoit</h2>
<p>Nous, et les fournisseurs qui font fonctionner le site et nos communications : Netlify (hébergement et formulaires), PayPal (paiement et adresse de livraison), Resend, ImprovMX, Google et Microsoft (courriel), GitHub (registres internes privés), Railway et Supabase (statistiques). Pour calculer les frais de livraison, seules la rue et la ville sont envoyées au service de géolocalisation du gouvernement du Canada, sans votre nom. Certains de ces fournisseurs gardent des données à l’extérieur du Québec, notamment aux États-Unis.</p>
<h2>Statistiques de visite</h2>
<p>Nous comptons les visites avec notre propre outil, sans témoin (cookie). Il enregistre la page vue, le site d’où vous venez et un code calculé à partir de votre adresse IP et de votre navigateur. Ce code change chaque jour et votre adresse IP n’est pas enregistrée dans ces statistiques. Votre navigateur retient aussi que vous avez déjà vu le sondage et vos réglages de la mascotte.</p>
<h2>Combien de temps</h2>
<p>Nous gardons une demande le temps d’y répondre et d’en faire le suivi, puis nous la supprimons quand elle n’est plus utile. Les factures et les documents liés à un paiement sont gardés au moins 6 ans, comme l’exigent les lois fiscales. Les statistiques de visite sont supprimées après 13 mois.</p>
<h2>Vos droits</h2>
<p>Vous pouvez demander à voir, à corriger ou à faire supprimer vos renseignements, ou retirer votre consentement. Écrivez au <strong>responsable de la protection des renseignements personnels</strong> : <a href="mailto:info@entretienlaval.ca">info@entretienlaval.ca</a>. Nous répondons dans les 30 jours. Si la réponse ne vous satisfait pas, vous pouvez vous adresser à la <a href="https://www.cai.gouv.qc.ca/" rel="noopener">Commission d’accès à l’information du Québec</a>.</p>"""},
 "en": {"path": "/en/privacy/", "short": "Privacy", "title": "Privacy policy | ECO Rags – Entretien Laval",
  "desc": "What information Entretien Laval collects when you order wiping rags, why, who receives it and how to have it deleted.",
  "eyebrow": "Privacy", "h1": "Privacy policy", "lede": "What we collect, why, and how to ask to see it or delete it.",
  "card": "Your information and your rights.", "body": """<p>Last updated: December 25, 2026. Entretien Laval (ECO Rags brand), NEQ 2280629637, 309-1355 boul. Le Corbusier, Laval (Quebec) H7N 0G4.</p>
<h2>What we collect</h2>
<ul><li><b>Order</b>: name, company, email, phone, delivery address, instructions, products, amount and PayPal payment number.</li>
<li><b>Order you started</b>: as soon as you enter your email on the order page, we receive the contact details already filled in (name, company, email, phone, city) and the content of your cart, even if you do not pay. This lets us help you finish the order.</li>
<li><b>Quote request</b>: name, company, email, phone, city, quantity, product and message.</li>
<li><b>Short site survey</b>: your answers and, if you give it, your email.</li></ul>
<p>We never see or keep your card number: payment is made at PayPal.</p>
<h2>Why</h2>
<p>To prepare, deliver and invoice your order, answer your questions and improve the site. We do not sell your information.</p>
<h2>Who receives it</h2>
<p>Us, and the suppliers that run the site and our communications: Netlify (hosting and forms), PayPal (payment and delivery address), Resend, ImprovMX, Google and Microsoft (email), GitHub (private internal registers), Railway and Supabase (statistics). To calculate the delivery fee, only the street and city are sent to the Government of Canada geolocation service, without your name. Some of these suppliers keep data outside Quebec, including in the United States.</p>
<h2>Visit statistics</h2>
<p>We count visits with our own tool, without cookies. It records the page viewed, the site you came from and a code computed from your IP address and browser. This code changes every day and your IP address is not saved in these statistics. Your browser also remembers that you have seen the survey, and your mascot settings.</p>
<h2>How long</h2>
<p>We keep a request for as long as we need to answer it and follow up, then delete it when it is no longer useful. Invoices and payment records are kept for at least 6 years, as tax laws require. Visit statistics are deleted after 13 months.</p>
<h2>Your rights</h2>
<p>You can ask to see, correct or delete your information, or withdraw your consent. Write to the <strong>person in charge of the protection of personal information</strong>: <a href="mailto:info@entretienlaval.ca">info@entretienlaval.ca</a>. We answer within 30 days. If you are not satisfied, you can contact the <a href="https://www.cai.gouv.qc.ca/" rel="noopener">Commission d’accès à l’information du Québec</a>.</p>"""}}
