# Lot : bralina-offre-01 · version 1 · statut : produit (15.12.2026)

Objectif et audience : images éditoriales de la proposition commerciale Contrast × Bralina (PDF 16:9). Lecteur : Samuel Braz, gérant de l'atelier de broderie Bralina Sàrl.
Format et nombre : 6 images (5 en 16:9, 1 en 3:4).
Mode : exploration (une image par usage de page).
Exemples (hors marque, structure seulement) : réponses W3C de Tribal Worldwide (VIA Outlets, Wren Kitchens, IA/Wireframes) et de R/West, retenues par Diego (captures dans CONTRAST/SOURCES-DESIGN/generated/offres-2026-12-14/references).
  On reprend : photo plein cadre de couverture et d'intercalaire, moitié de page photo face à un texte court, vraie matière du métier du client.
  On ne copie pas : marques, chiffres, personnes ni images des agences.
Angle : « Votre atelier, ouvert en ligne » — montrer le métier réel (machines, fils, textiles brodés), pas un bureau.
Interdits (retours Contrast 14.12) : rendu IA visible, lumière dorée, halo, étincelles, grain argentique, look années 60, écrans allumés, texte, lettres, logos ou marques dans l'image.
Assets réels réutilisés : photos bralina.ch (écussons FC Bassecourt, BEG SA, amicale de Cologny, fanion Servette) ; logo Contrast ; portraits équipe du site Contrast.
Fabrication : Higgsfield, demande explicite de Diego (« X-Field ou autre ») le 15.12.2026.
  - Objets et lieux : GPT Image 2.6 (modèle par défaut Higgsfield), qualité high, 2k — devis 2 crédits/image.
  - Mains d'une brodeuse au travail : Soul 2.0 (personne réaliste), 2k — devis 0,12 crédit.
Texte, logo, chiffres et maquettes du site : composés en HTML, jamais générés.

| # | Usage dans le PDF | Fichier | Modèle | Job ID | Coût devisé |
|---|---|---|---|---|---|
| A | Couverture | raw/A-machine.png → img/gen-machine.jpg | gpt_image_2_6 | 63a5b50c-9c95-4f84-a891-5ddcc0007671 | 2 |
| B | Intercalaire « Ce que nous avons compris » | raw/B-fils.png → img/gen-fils.jpg | gpt_image_2_6 | aad06c5e-eab6-41c4-8291-c76b7fe7b12f | 2 |
| C | Page atelier (mains au travail) | raw/C-mains.png, retouche locale C-mains-inpaint.png (faux logo de machine effacé) → img/gen-mains.jpg | soul_2 | 67f53bb7-e1ab-4891-b184-c1ddb3355b82 | 0,12 |
| D | Boutique de club (maillots brodés) | raw/D-club.png → img/gen-club.jpg | gpt_image_2_6 | fea3c3fe-6355-497b-af0a-c68bb7a79bfa | 2 |
| E | Intercalaire « Notre proposition » / Merci | raw/E-aiguille.png → img/gen-aiguille.jpg | gpt_image_2_6 | 728d9e30-3367-4d67-af7a-f47c1bc1f54e | 2 |
| F | Commande prête à l'atelier | raw/F-commande.png → img/gen-commande.jpg | gpt_image_2_6 | b9292168-849a-4205-ae61-37fbf25fbfaf | 2 |

Personnes : générées et fictives ; jamais présentées comme l'équipe de Bralina ni comme un client.
Générations : 6 soumises, 6 terminées, aucune relance. Coût devisé total : 10,12 crédits (5 × 2 + 0,12) ; débit réel à relever dans les transactions Higgsfield.
Contrôle (15.12, lecture à l'écran) : A, B, D, E, F sans texte ni logo lisible ; C portait un faux logo de fabricant sur la machine, effacé en retouche locale gratuite (OpenCV). Mains de C plausibles. Écussons de D et emblèmes de F abstraits.
Retours : en attente.

## v4 · 15.12.2026 — palette neutre et bureau Kuia
- Retour Diego sur v3 : pas d'orange (le cuivre est retiré partout), design plus moderne. Enregistré.
- Intercalaire « Qui nous sommes. » (p. 04) : image réutilisée, pas de nouvelle génération (0 crédit) — `CONTRAST/SOURCES-DESIGN/gabarit-offre/2026-12-14/v4-retouche-E/plateau-final.png` (bureau inspiré de Kuia Neuchâtel, Higgsfield Seedream 5.5, job fe65b3e0-6fb2-493f-ac35-e758fe0a42f6), exportée en `img/kuia-plateau.jpg`.
- Image générée : elle évoque nos futurs bureaux, ce n'est pas une photo réelle.

## v5 · 15.12.2026 — architecture V2 (23 pages, CHF 14’250.–)
- Nouvelle image, page 08 « Que se passe-t-il après avoir vu votre logo ? » : bord de terrain de football, panneaux publicitaires vierges, sans personne ni texte. Higgsfield gpt_image_2_6, high, 2k, 16:9, job a2875700-5ca6-4071-8bed-ea308b528e4d, devis 2 crédits. Brut : `raw/G-terrain-a2875700.png`.
- Logo officiel Bralina (`offre/presentation/assets/logo-bralina-transparent.png`) posé en composition sur le panneau central (ImageMagick, mode produit), jamais généré → `img/gen-terrain-bralina.jpg`.
- Réutilisés sans génération : photos bralina.ch (dont `bralina-production.jpg`), lot du 15.12 (machine, aiguille, club, commande), bureau Kuia, portraits.
- Composé en HTML/SVG : maquettes (accueil, réalisations, boutique avec vêtements dessinés, configurateur avec logo fictif « Durand », administration avec données fictives), carte des cantons (fond Code for Germany « click_that_hood », `data/ch-cantons.geojson`).
- Retours : en attente.

## v6 · 15.12.2026 — date et place de Bralina
- Retour Diego sur v5 : mettre la date du jour ; bug du mockup mobile ; « on ne parle pas assez de Bralina et de ce que ça peut lui apporter un nouveau site ». Enregistré.
- Date : 15 décembre 2026 sur la couverture et en tête de la lettre (La Grande-Béroche).
- Téléphone de la page « Une plateforme pour développer Bralina » (p. 12, ex-p. 10) : coupé en bas de page → réduit à 86 % et replacé dans la page.
- Trois pages ajoutées (26 pages) : « Votre travail parle pour vous » (photos réelles bralina.ch : BEG SA · FC Coffrane, FC Bassecourt, Amicale des sapeurs-pompiers de Cologny, Servette FC Chênois Féminin), « Ce qui change pour vos clients et pour votre atelier » (aujourd’hui / demain), « Ce que votre nouveau site apportera à Bralina » (six apports).
- Aucune génération (0 crédit) : photos réelles et composition HTML.
- Les descriptions « Aujourd’hui » sont des hypothèses déduites de l’absence de boutique en ligne : à faire confirmer par Diego.
- Page 19 CLOWN.ART : ajout de la photo produit `img/clown-produits.jpg`, reprise du site Contrast (`contrast-site-v5/impulsion/assets/clown-produits.jpg`). Pas de génération.
- Retour Diego (15.12) : « bug lorsqu'on met des mockups avec des filtres noirs par-dessous, partout » ; demander text-wrap et une mise en page soignée. Enregistré.
  - Cause : les ombres floues (box-shadow) des navigateurs et téléphones sont rendues en rectangles gris par le moteur PDF d'Apple (Aperçu), pas par Chrome. Ombres supprimées, remplacées par un filet de 1 px.
  - text-wrap : balance sur les titres, pretty sur les textes.
  - Navigateurs des maquettes (p. 12 à 15) recadrés dans la page (ils débordaient à droite et coupaient produits et photos).
  - Contrôle désormais fait avec le moteur d'Apple (sips), en plus de poppler.

## v7 · 15.12.2026 — plus d'explication, pages de texte
- Retour Diego sur v6 : « ne pas avoir peur » des grandes pages de texte comme dans les références, expliquer davantage ce qu'on a compris et ce que le site apporte, s'inspirer du travail de Codex. Enregistré.
- Source du texte : analyse Codex du 15.12.2026 (session `~/.codex/sessions/2026/12/15/rollout-2026-12-15T13-46-49-…`), sections « Ce que nous avons compris » 01–05, « Notre proposition » 01–08 et conclusion commerciale, adaptées.
- 6 pages ajoutées (32 pages) : « Un potentiel commercial encore inexploité » (texte seul), « Une organisation qui doit suivre votre croissance » (image gen-commande + texte), ouverture « Faire de votre site internet un outil qui développe le chiffre d’affaires de Bralina » (déclaration), « Vendre davantage à vos clients actuels » (image gen-club + texte, option CHF 1’500.–), « Mesurer ce que votre site vous rapporte » (texte + indicateurs), « Un investissement pour les prochaines années de Bralina » (déclaration sur gen-fils).
- Textes enrichis : p. 07 (ambition, présence en ligne), p. 09 (sponsoring → opportunité commerciale), boutique (devis conservé pour les projets complexes).
- Aucune génération (0 crédit) : images du lot du 15.12 réutilisées.

## V8 — 15.12.2026 (brief V8 de Diego, 33 pages)

- Fichier : `Proposition_Bralina_Apercu_v8.pdf` (sources `build.v8.py`, `v8.css`). La V7 n'a pas été modifiée.
- Fabrication : aucune génération, 0 crédit. Seuls des assets existants ont été réutilisés.
- Nouveaux assets réels, copiés dans `img/` :
  - `logo-masini.svg` (masini-groupe/assets) ;
  - `ref-masini-site.jpg` (capture réelle de la page Chanélaz) ;
  - `logo-clown.png` (logo officiel, version noire) ;
  - `ref-clown-carnet.jpg` (photo produit officielle « Clown carnet 4 ») ;
  - `logo-bissap.png` (212×104, à remplacer par un fichier vectoriel) ;
  - `ref-bissap.jpg` (photo de la canette fournie par la marque).
- Les images générées restent signalées comme « Image d'illustration » ou « Mise en situation illustrative ».
- Page 04 : aucune photo de bureau réelle n'existe. Elle est remplacée par un panneau typographique.
- Preuves retenues :
  - Contrast : « 50+ projets » (site en ligne) et « CHF 1 M+ de budget géré » (présentation de direction du 02.10.2026). Le ×3,2 médian est retiré, faute de calcul.
  - Masini : 10–15 → 30+ demandes par mois via le site, en 3 mois. Le « 4 h/semaine » est retiré, faute de mesure.
  - CLOWN.ART : chiffres agrégés seulement (120+ commandes, 6'000 €+ TTC, ≈ ×3 selon Meta), car l'accord du client n'a pas été trouvé.
  - Bissap : présenté de façon qualitative. Les chiffres 50+ points de vente, ROAS 4 et 1re position Google ne sont pas sourcés.
- Rendu Aperçu :
  - Apple affichait mal les vignettes en `background-image` de la page 16 (zoom, image retournée). Elles sont passées en `<img>` avec `object-fit`.
  - La classe `.sh` entrait en conflit avec la v3 ; renommée.
  - Les espaces fines (U+202F) avant `: ; ? ! %` sont maintenant réellement appliquées. Elles manquaient déjà dans la V7.
- Retour client : en attente.

## V9 · 15.12.2026 — transitions entre sections et logos clients

- Demande de Diego : rendre les changements de partie plus clairs (il n’avait pas compris que les études de cas étaient nos références) et ajouter « Ils nous font confiance » avec les logos du site Contrast.
- Six pages d’ouverture (02 à 07), fond noir : grand numéro, titre, une phrase sur ce que la partie apporte à Samuel, sommaire de la partie avec numéros de page calculés.
- Ouverture 05 : « Trois projets que nous avons réalisés », les trois références annoncées, bandeau clair « Ils nous font confiance » avec les 9 logos du bandeau du site (contrast-site-v5/assets/02-logo-*.png), passés en niveaux de gris (Qliq assombri) dans img/clients/.
- Pages de cas : repère « Nos références · projet N sur 3 ».
- Renvoi « (page 13) » devenu calculé (page 15).
- 39 pages, rendu Aperçu contrôlé page par page. Aucune génération, 0 crédit. V8 conservée.
- Retours client : en attente.

## V10 · 15.12.2026 — tutoiement et pages d'ouverture épurées

- Tutoiement de Samuel dans tout le document (112 passages revus un par un) ; maquettes du site laissées au vouvoiement.
- Page 2 : « Ton ambition pour Bralina. » remplace « Bonjour Samuel. » ; lieu, date et signature retirés. Conclusion : « Samuel, » et signature retirés, coordonnées conservées.
- Pages d'ouverture : sommaire de section retiré, seuls numéro, titre et phrase d'introduction restent. Bandeau « Ils nous font confiance » conservé.
- Rendu Aperçu contrôlé sur les 39 pages. Aucune génération, 0 crédit. V9 conservée.
- Ajout (même jour) en page 2 : encadré « Un milieu que je connais » — Diego a été vendeur deux ans dans un magasin de sport partenaire de Bralina (nom du magasin non cité, à confirmer).
- Retours Diego (même jour) : retrait de « je sais ce qu’il peut changer pour Bralina » (p. 2) et des trois lignes de source sous les références ; « Trois mois d’accompagnement offerts » et « Transformer un partenariat avec un club » déplacées juste après « Ce que comprend ton projet » (pages 35 et 36, section 07).
- Prix (Diego) : DA 2’500.–, configurateur 1’500.–, total 13’450.–, acomptes 2 × 6’725.–. PrestaShop retiré partout. Page « partenariat club » supprimée. 38 pages.
- Options regroupées sur la page du prix (boutique club duplicable CHF 1’500.–, maintenance CHF 1’200.–/an) ; connexion fournisseurs retirée (option et mention page 22) ; page Options supprimée. 37 pages.
- Maintenance : CHF 800.– par année, offerte avec un contrat mensuel de suivi marketing (Diego).
- Délai 6 semaines (titre, planning S1–S6, page conditions). Paragraphe « Non compris » retiré (Diego).
- Brouillon Gmail créé le 15.12.2026 (id r1186279029927809420, à info@bralina.ch, non envoyé) avec Proposition_Contrast_Bralina_envoi.pdf : même contenu que la v10, images recompressées (5,7 Mo, limite 10 Mo), contrôlé dans Aperçu.
