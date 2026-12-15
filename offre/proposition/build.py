# Proposition Contrast × Bralina — v8 (15.12.2026) : 33 pages, brief V8 de Diego (persuasion commerciale, simulations, études de cas). : date, pages Bralina (réalisations, aujourd’hui/demain, apports), téléphone p10
# Texte : architecture V2 validée par Diego le 15.12.2026 (23 pages, forfait CHF 14’250.–).
# DA : v4 (palette neutre noir/blanc/gris, Space Mono pour les libellés, blocs arrondis), structure inspirée de
# Tribal Worldwide et R/West. Photos : atelier Bralina (bralina.ch), lot Higgsfield visuels-2026-12-15 (fiche-de-lot.md),
# bureau Kuia (gabarit 14.12). Textes, logos, chiffres, cartes et maquettes composés ici, jamais générés.
# Usage : ./render.sh  →  index.html puis Proposition_Bralina_Apercu.pdf
import math, re, json, pathlib

HERE = pathlib.Path(__file__).parent

# ---------- icônes (viewBox 32, traits) ----------
IC = {
 "messages": '<rect x="5" y="7" width="22" height="15" rx="3"/><path d="M11 22 L9 27 L16 22"/><path d="M10 12.5 H22 M10 16.5 H18"/>',
 "visuels": '<rect x="5" y="8" width="22" height="16" rx="2"/><path d="M14 12.5 L20 16 L14 19.5 Z"/>',
 "web": '<rect x="4" y="7" width="24" height="18" rx="2"/><path d="M4 12 H28"/><path d="M7 9.5 H7.2 M9.6 9.5 H9.8 M12.2 9.5 H12.4"/>',
 "ecommerce": '<path d="M7 12 H25 L23.5 27 H8.5 Z"/><path d="M12 12 V10 A4 4 0 0 1 20 10 V12"/>',
 "google": '<circle cx="14" cy="14" r="7.5"/><path d="M19.5 19.5 L26.5 26.5"/>',
 "seo": '<path d="M5 24 L12 17 L17 21 L27 11"/><path d="M21 11 H27 V17"/>',
 "suivi": '<path d="M6 8 H26 L18.5 17 V24 L13.5 26.5 V17 Z"/>',
 "mesure": '<path d="M5 26.5 H27"/><path d="M8.5 26 V19 M13.5 26 V12 M18.5 26 V15.5 M23.5 26 V8"/>',
 "auto": '<path d="M24.5 13.5 A8.8 8.8 0 0 0 9.2 10.6"/><path d="M7.5 18.5 A8.8 8.8 0 0 0 22.8 21.4"/><path d="M8.6 5.8 V10.8 H13.6"/><path d="M23.4 26.2 V21.2 H18.4"/>',
 "construire": '<rect x="5.5" y="18" width="9.5" height="8.5"/><rect x="17" y="18" width="9.5" height="8.5"/><rect x="11.25" y="7.5" width="9.5" height="8.5"/>',
 "check": '<path d="M7 16.5 L13 22.5 L25 10"/>',
 "cible": '<circle cx="16" cy="16" r="11"/><circle cx="16" cy="16" r="5"/><path d="M16 3 V8 M16 24 V29 M3 16 H8 M24 16 H29"/>',
 "prix": '<path d="M5 16.5 L15.5 6 H26 V16.5 L15.5 27 Z"/><circle cx="21" cy="11" r="1.6"/>',
 "oeil": '<path d="M3.5 16 C8 8.5 24 8.5 28.5 16 C24 23.5 8 23.5 3.5 16 Z"/><circle cx="16" cy="16" r="4"/>',
 "fichier": '<path d="M8 4.5 H19 L25 10.5 V27.5 H8 Z"/><path d="M19 4.5 V10.5 H25"/><path d="M12 17 H21 M12 21.5 H18"/>',
 "personne": '<circle cx="16" cy="11" r="5"/><path d="M6.5 27 C7.5 20.5 11.5 18 16 18 C20.5 18 24.5 20.5 25.5 27"/>',
 "globe": '<circle cx="16" cy="16" r="11"/><path d="M5 16 H27 M16 5 C12 9 12 23 16 27 C20 23 20 9 16 5"/>',
 "panier": '<path d="M4 7 H8 L11 21 H24 L27 11 H9.5"/><circle cx="12.5" cy="25.5" r="1.6"/><circle cx="22.5" cy="25.5" r="1.6"/>',
 "carte": '<rect x="4" y="8" width="24" height="16" rx="2.5"/><path d="M4 13 H28 M8 19.5 H13"/>',
 "boite": '<path d="M5 10 L16 5 L27 10 V22 L16 27 L5 22 Z"/><path d="M5 10 L16 15 L27 10 M16 15 V27"/>',
 "plume": '<path d="M6 26 L16.5 15.5"/><path d="M9 23 C9 14 15 6.5 26 6 C25.5 17 18 23 9 23 Z"/>',
 "camera": '<rect x="4" y="10" width="24" height="16" rx="2.5"/><path d="M11 10 L13 6.5 H19 L21 10"/><circle cx="16" cy="18" r="4.5"/>',
 "pinceau": '<path d="M19 5 L27 13 L15 25 L7 17 Z"/><path d="M11 21 L5 27"/>',
 "upload": '<path d="M16 21 V6 M10 12 L16 6 L22 12"/><path d="M6 20 V26 H26 V20"/>',
 "lien": '<path d="M13.5 18.5 L18.5 13.5"/><path d="M15 9.5 L18 6.5 A5 5 0 0 1 25.5 14 L22.5 17"/><path d="M17 22.5 L14 25.5 A5 5 0 0 1 6.5 18 L9.5 15"/>',
 "pin": '<path d="M16 28 C16 28 7 19.5 7 13 A9 9 0 0 1 25 13 C25 19.5 16 28 16 28 Z"/><circle cx="16" cy="13" r="3.2"/>',
 "rapport": '<rect x="6" y="4.5" width="20" height="23" rx="2"/><path d="M11 21 V17 M16 21 V12 M21 21 V15"/>',
 "bouclier": '<path d="M16 4 L26 8 V15 C26 21.5 21.5 26 16 28 C10.5 26 6 21.5 6 15 V8 Z"/><path d="M11.5 16 L15 19.5 L21 12.5"/>',
}

def icon(name, x, y, size, color="#fff", sw=1.6):
    s = size / 32
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.4f})" fill="none" stroke="{color}" '
            f'stroke-width="{sw/s:.2f}" stroke-linecap="round" stroke-linejoin="round">{IC[name]}</g>')

def ico(name, size=36, color="#0A0A0A", sw=1.6):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}">{icon(name, 0, 0, size, color, sw)}</svg>'

# ---------- éléments communs ----------
SECTIONS = ["Qui sommes-nous ?", "Ce que nous avons compris", "Notre proposition",
            "Votre développement commercial", "Notre méthode", "Votre investissement"]
SEC = {}

def mark(dark=False, left=120):
    return f'<img class="mark" src="img/{"logo-white" if dark else "logo"}.svg" style="left:{left}px">'

def foot(section, dark=False, left=120, right=120, num=True):
    n = '<span class="pg">§PG§</span>' if num else ""
    return (f'<div class="ft{" dk" if dark else ""}" style="left:{left}px;right:{right}px">'
            f'<div><i></i><span>{section}</span></div>{n}</div>')

def T(text, dark=False, size=None, style=""):
    fs = f"font-size:{size}px;" if size else ""
    return f'<h2 class="t{" dk" if dark else ""}" style="{fs}{style}">{text}</h2>'

def kick(n, label, left=120, top=150, dark=False):
    return f'<span class="kk{" dk" if dark else ""}" style="left:{left}px;top:{top}px"><b>{n}</b>{label}</span>'

def browser(left, top, w, h, inner, url="bralina.ch"):
    return (f'<div class="brw" style="left:{left}px;top:{top}px;width:{w}px;height:{h}px">'
            f'<div class="bb"><i></i><i></i><i></i><span class="url">{url}</span></div><div class="bc">{inner}</div></div>')

pages = []
P = pages.append

# ---------- maquettes : vêtements dessinés (aucune photo produit inventée) ----------
def garment(kind, color, w=170):
    dark = color in ("#111111", "#1F2A44", "#2E4A3B", "#B3202A", "#5B5F66")
    line = "rgba(255,255,255,.18)" if dark else "rgba(0,0,0,.14)"
    st = ' stroke="rgba(0,0,0,.12)" stroke-width="1.5"' if color == "#F4F4F2" else ""
    if kind == "tshirt":
        b = f'<path d="M62 40 L86 28 Q100 40 114 28 L138 40 L168 74 L149 89 L141 78 L141 176 L59 176 L59 78 L51 89 L32 74 Z" fill="{color}"{st}/>'
    elif kind == "polo":
        b = (f'<path d="M62 40 L86 28 Q100 40 114 28 L138 40 L168 74 L149 89 L141 78 L141 176 L59 176 L59 78 L51 89 L32 74 Z" fill="{color}"{st}/>'
             f'<path d="M86 28 L100 50 L114 28" fill="none" stroke="{line}" stroke-width="5"/><path d="M100 50 V74" stroke="{line}" stroke-width="2"/>')
    elif kind == "sweat":
        b = (f'<path d="M64 38 L87 28 Q100 37 113 28 L136 38 L158 68 L170 158 L152 162 L141 92 L141 178 L59 178 L59 92 L48 162 L30 158 L42 68 Z" fill="{color}"{st}/>'
             f'<path d="M59 170 H141 M87 28 Q100 42 113 28" fill="none" stroke="{line}" stroke-width="3"/>')
    elif kind == "veste":
        b = (f'<path d="M64 36 L86 26 L100 34 L114 26 L136 36 L158 68 L170 158 L152 162 L141 92 L141 178 L59 178 L59 92 L48 162 L30 158 L42 68 Z" fill="{color}"{st}/>'
             f'<path d="M100 34 V178 M86 26 L90 14 H110 L114 26" fill="none" stroke="{line}" stroke-width="3"/><path d="M68 118 H90 M110 118 H132" stroke="{line}" stroke-width="2.5"/>')
    elif kind == "casquette":
        b = (f'<path d="M48 122 Q50 70 100 66 Q150 70 152 122 Z" fill="{color}"{st}/>'
             f'<path d="M38 122 Q100 110 178 130 Q152 146 58 136 Z" fill="{color}" opacity=".85"/><circle cx="100" cy="67" r="4" fill="{line}"/>')
    else:  # gilet
        b = (f'<path d="M70 32 L88 26 L100 40 L112 26 L130 32 L134 70 L142 80 L142 178 L58 178 L58 80 L66 70 Z" fill="{color}"{st}/>'
             f'<path d="M100 40 V178" stroke="{line}" stroke-width="3"/>')
    return f'<svg viewBox="0 0 200 200" width="{w}" height="{w}">{b}</svg>'

LOGO_B = '<img class="lgb" src="img/logo-bralina.png">'
SITE_NAV = ('<div class="sn">' + LOGO_B + '<span>Boutique</span><span>Personnaliser</span><span>Clubs</span>'
            '<span>Entreprises</span><span>Réalisations</span><em>FR · DE · EN</em>' + ico("panier", 22, "#0A0A0A", 1.6) + '</div>')
SW = ["#1F2A44", "#111111", "#F4F4F2", "#B3202A", "#2E4A3B", "#5B5F66"]
def swatches(cols, size=14):
    return '<span class="sws">' + "".join(f'<i style="background:{c};width:{size}px;height:{size}px"></i>' for c in cols) + '</span>'


# ---------- gabarits éditoriaux (pages de texte, image + texte, déclaration) ----------
def edito(sec_n, sec, title, lead, paras, pull=None, tsize=70, cols=True):
    body = "".join(f"<p>{x}</p>" for x in paras)
    pl = f'<p class="pull7" style="left:120px;bottom:170px;width:620px">{pull}</p>' if pull else ""
    return f"""<section class="page">
  {mark()}
  {kick(sec_n, sec)}
  {T(title, size=tsize, style="position:absolute;left:120px;top:200px;width:700px")}
  {pl}
  <div class="ed7" style="left:900px;top:210px;width:900px"><p class="lead7">{lead}</p><div class="{"c2" if cols else "c1"}">{body}</div></div>
  {foot(sec)}
</section>"""

def imgtext(sec_n, sec, img, title, paras, items=None, pull=None, bp="50% 50%", tsize=62, dark=False):
    body = "".join(f"<p>{x}</p>" for x in paras)
    li = ""
    if items:
        li = '<div class="it7">' + "".join(f'<div>{ico("check", 20, "#FFFFFF" if dark else "#0A0A0A", 1.8)}<span>{x}</span></div>' for x in items) + "</div>"
    pl = f'<p class="pull7 in">{pull}</p>' if pull else ""
    return f"""<section class="page{" ink" if dark else ""}">
  <div class="half-l" style="width:820px;background-image:url(img/{img});background-position:{bp}"></div>
  {mark(dark, left=960)}
  {kick(sec_n, sec, left=960, dark=dark)}
  <div class="it7w{" dk" if dark else ""}" style="left:960px;top:200px;width:840px">
    {T(title, dark=dark, size=tsize)}
    <div class="bd7">{body}</div>{li}{pl}
  </div>
  {foot(sec, dark=dark, left=960)}
</section>"""

def statement(sec_n, sec, title, big, paras, dark=True, img=None):
    body = "".join(f"<p>{x}</p>" for x in paras)
    bg = f'<div class="bleed" style="background-image:url(img/{img})"></div><div class="veil7"></div>' if img else ""
    return f"""<section class="page{" ink" if dark else ""}">
  {bg}
  {mark(dark)}
  {kick(sec_n, sec, dark=dark)}
  <span class="kick{" dk" if dark else ""}" style="left:120px;top:250px">{title}</span>
  <p class="big7{" dk" if dark else ""}">{big}</p>
  <div class="st7{" dk" if dark else ""}">{body}</div>
  {foot(sec, dark=dark)}
</section>"""


# ---------- v9 : pages d'ouverture de section (transition claire entre les parties) ----------
CLIENTS = [("masini", "Masini Groupe", 78), ("zuttion", "Zuttion Solution", 50), ("qliq", "Qliq", 62), ("michel-wolf", "Michel Wolf SA", 74),
           ("eli10", "eli10", 46), ("burkinature", "Burkinature", 74), ("clown", "CLOWN.ART", 64), ("bissap", "Bissap Drink", 52), ("nuee", "Nuée", 40)]
def opener(n, sec, title, lead, items, refs=False):
    start = len(pages) + 1
    lst = "".join(f'<div><span class="i">{k+1:02d}</span><span class="x">{t}</span><span class="p">{start + o:02d}</span></div>'
                  for k, (t, o) in enumerate(items))
    top = {3: 600, 4: 560, 5: 480}[len(items)]
    if not refs:
        return f"""<section class="page ink sx">
  {mark(True)}
  <span class="nb9">{n}</span>
  {T(title, dark=True, size=88, style=f"position:absolute;left:120px;top:{top}px;width:760px")}
  <div class="rt" style="left:1000px;top:{top+4}px;width:800px"><p class="lead">{lead}</p><div class="lst">{lst}</div></div>
  {foot(sec, dark=True)}
</section>"""
    logos = "".join(f'<img src="img/clients/{f}.png" alt="{a}" style="height:{h}px">' for f, a, h in CLIENTS)
    return f"""<section class="page ink sx">
  {mark(True)}
  <span class="nb9 sm">{n}</span>
  {T(title, dark=True, size=80, style="position:absolute;left:120px;top:376px;width:800px")}
  <div class="rt" style="left:1000px;top:380px;width:800px"><p class="lead">{lead}</p><div class="lst">{lst}</div></div>
  <div class="band9"><span class="kick" style="left:120px;top:44px">Ils nous font confiance</span><div class="lg9">{logos}</div></div>
  {foot(sec)}
</section>"""


# ---------- données à compléter par les preuves vérifiées (voir fiche-de-lot) ----------
# Chiffres d'agence : seulement ceux affichés publiquement ou présentés en direction (02.10.2026).
# Le ×3,2 « médian » de v7 est retiré : aucun calcul ne le soutient. Pas de photo de bureau réelle : panneau typographique.
NUMS = [("50+", "projets menés à bien pour des entreprises et des marques"),
        ("1 M+", "de francs de budget publicitaire géré sur Meta et Google"),
        ("4", "expertises réunies : création, web, acquisition et pilotage")]
nums = "".join(f'<div><span class="v">{a}</span><span class="c">{b}</span></div>' for a, b in NUMS)
CONTRAST_PAGE = f'''<section class="page">
  {mark()}
  {kick("02", "Qui sommes-nous ?")}
  {T("Une agence de marketing<br>à Neuchâtel.", size=62, style="position:absolute;left:120px;top:200px;width:840px")}
  <div class="body3" style="left:120px;top:370px;width:720px">
    <p>Contrast accompagne les entreprises dans leur développement commercial : création, site internet, boutique en ligne et acquisition de nouveaux clients.</p>
    <p>Nous réunissons les compétences nécessaires pour construire une présence en ligne cohérente, la faire connaître et mesurer ce que rapportent vos investissements.</p>
    <p>Notre taille nous permet de travailler directement avec les dirigeants, sans intermédiaire, et de construire des solutions adaptées aux réalités de leur entreprise.</p>
  </div>
  <div class="half-r n04" style="left:980px">{nums}<span class="src4" style="left:72px;bottom:56px">Chiffres déclarés par Contrast · octobre 2026</span></div>
  {foot("Qui sommes-nous ?", right=1000)}
</section>'''

CASES = [
  dict(logo="img/logo-masini.svg", lh=58, sector="Construction et promotion immobilière · Cortaillod",
       title="Doubler les demandes reçues<br>par le site en trois mois.",
       blocks=[("Point de départ", "Un groupe familial de construction et de promotion actif depuis plus de 30 ans. Ses contacts arrivaient surtout par les portails immobiliers, sans site conçu pour générer des demandes ni suivi structuré."),
               ("Notre intervention", "Refonte du site pour faciliter la prise de contact, campagnes Meta pilotées en continu et outil de suivi des demandes, avec tri et relances automatisés."),
               ("Ce qui a changé", "Les demandes arrivent au même endroit, déjà triées. L’équipe sait quoi relancer et passe moins de temps à rassembler les informations.")],
       res=[("10–15", "demandes par mois reçues par le site, avant notre intervention"), ("30+", "demandes par mois reçues par le site, trois mois plus tard"), ("×2", "le volume de demandes du site a plus que doublé")],
       bralina="Une entreprise peut développer son volume de demandes tout en réduisant certaines tâches administratives grâce à une meilleure organisation digitale.",
       img="img/ref-masini-site.jpg", bp="50% 0%", cap='<span class="cap">Site Masini Groupe réalisé par Contrast</span>',
       src="Périmètre : demandes reçues uniquement par le site internet, hors portails immobiliers. Chiffres déclarés par Contrast."),
  dict(logo="img/logo-clown.png", lh=64, sector="Boutique en ligne · matériel de dessin",
       title="Transformer une communauté<br>en commandes en ligne.",
       blocks=[("Point de départ", "Une marque de matériel de dessin portée par un artiste suivi par une large communauté. L’enjeu : transformer cette audience en commandes sur la boutique."),
               ("Notre intervention", "Boutique Shopify retravaillée, campagnes Meta, e-mails et SMS. Pour l’opération de fin novembre : une campagne d’inscriptions, puis une campagne de ventes."),
               ("Ce que cela montre", "Une audience fidèle devient un canal de vente lorsqu’on lui donne une raison et un moment pour commander, avec une boutique prête à encaisser.")],
       res=[("120+", "commandes sur la boutique en moins de dix jours d’opération"), ("6’000 €+", "de ventes TTC, toutes sources confondues, livraison comprise"), ("≈ ×3", "ventes attribuées par Meta à la campagne de ventes, rapportées à son budget")],
       bralina="Vos clubs, vos clients et vos partenaires forment aussi une communauté. Une boutique et des actions bien placées dans l’année peuvent la transformer en commandes.",
       img="img/ref-clown-carnet.jpg", bp="0% 50%", cap='<span class="cap">Produits CLOWN.ART</span>',
       src="Opération du 26 novembre au 5 décembre 2026. Les ventes publicitaires font partie des ventes totales et ne s’y ajoutent pas. Chiffre d’affaires, et non bénéfice."),
  dict(logo="img/logo-bissap.png", lh=52, sector="Boisson · marque et boutique en ligne",
       title="Lancer une marque et la<br>rendre commandable en ligne.",
       blocks=[("Point de départ", "Une boisson à l’hibiscus à faire connaître : il fallait une marque reconnaissable et un moyen simple de commander, sans passer par un intermédiaire."),
               ("Notre intervention", "Positionnement, identité visuelle et motif graphique, site avec boutique en ligne, campagnes Meta et Google, référencement naturel."),
               ("Ce que cela montre", "Une identité forte, un site clair et un parcours d’achat simple travaillent ensemble : la marque se reconnaît, se trouve et se commande.")],
       res=[("Marque", "positionnement, identité visuelle et motif graphique"), ("Boutique", "commande en ligne directe, sans intermédiaire"), ("Visibilité", "campagnes Meta et Google, référencement naturel")],
       rv="wd",
       bralina="Comme pour Bissap Drink, votre site doit montrer qui vous êtes et permettre de passer commande directement, à toute heure.",
       img="img/ref-bissap.jpg", bp="50% 40%", cap='<span class="cap">Bissap Drink · photo de la marque</span>',
       src="Livrables réalisés par Contrast. Les résultats commerciaux de la marque ne sont pas présentés ici."),
]

# =====================================================================================
# V8 — 33 pages. Textes : brief de Diego du 15.12.2026 (V8), architecture V2, analyse Codex.
# =====================================================================================
SECTIONS = ["Qui sommes-nous ?", "Ce que nous avons compris", "Notre proposition",
            "Nos références", "Votre accompagnement", "Votre investissement"]

# 01 Couverture
P(f'''<section class="page ink">
  <div class="bleed" style="background-image:url(img/gen-machine.jpg);background-position:60% 50%"></div>
  <div class="veil-l"></div>
  {mark(True)}
  <h1 class="cover-t">Bralina.</h1>
  <p class="cover-s8">Développer vos ventes.<br>Simplifier votre quotidien.</p>
  <p class="cover-s2" style="top:700px">Site internet, boutique en ligne et personnalisation textile.</p>
  <div class="cover-meta" style="top:820px">
    <div><span>Proposition commerciale préparée pour</span><b>Samuel Braz</b></div>
    <div><span>Entreprise</span><b>Bralina Sàrl — Le Landeron</b></div>
    <div><span>Date</span><b>15 décembre 2026</b></div>
  </div>
  {foot("Contrast × Bralina", dark=True, num=False)}
</section>''')

# 02 Lettre
P(f'''<section class="page">
  {mark()}
  {kick("01", "Introduction")}
  {T("Bonjour Samuel.", style="position:absolute;left:120px;top:200px;width:700px")}
  <span class="kick" style="left:900px;top:228px">La Grande-Béroche, le 15 décembre 2026</span>
  <div class="letter l8" style="left:120px;top:350px;width:680px">
    <p>Lors de nos échanges, vous nous avez partagé une ambition claire. Vous souhaitez développer Bralina, renforcer votre présence à Neuchâtel et aller chercher de nouveaux clients dans d’autres régions de Suisse.</p>
    <p>Vous disposez déjà d’un atelier, d’un savoir-faire reconnu et d’un réseau que vous avez construit au fil des années.</p>
    <p>La prochaine étape consiste à donner davantage de portée à ce que vous avez développé.</p>
    <p>Comment permettre à de nouvelles entreprises de vous découvrir ? Comment faciliter les commandes de vos clients actuels ? Et comment accompagner cette croissance sans multiplier les tâches administratives pour votre équipe ?</p>
  </div>
  <div class="letter l8" style="left:900px;top:350px;width:680px">
    <p>Ce sont ces trois questions qui ont guidé notre réflexion.</p>
    <p>Nous avons imaginé une plateforme capable de devenir à la fois un nouveau canal de vente, une vitrine de votre expertise et un véritable outil de travail pour votre entreprise.</p>
    <p>Notre ambition est que cet investissement contribue durablement au chiffre d’affaires de Bralina et vous permette de consacrer davantage de temps à votre métier.</p>
    <img class="sig" src="img/signature-diego.svg">
    <div class="signame">Diego Penaloza Lopez<span>Fondateur, Contrast</span></div>
  </div>
  {foot("Introduction")}
</section>''')

# 03 Sommaire
P(f'''<section class="page">
  {mark()}
  {kick("01", "Introduction")}
  {T("Au programme.", style="position:absolute;left:120px;top:200px")}
  <div class="toc3" style="left:880px;top:200px;width:920px">§TOC§</div>
  {foot("Introduction")}
</section>''')

# =====================================================================================
# 04 Contrast
SEC["Qui sommes-nous ?"] = len(pages) + 1
P(opener("02", "Qui sommes-nous ?", "Qui sommes-nous ?", "Avant de parler de Bralina, nous vous présentons l’agence et les personnes qui travailleront avec vous sur ce projet.", [("L’agence et ses chiffres", 1), ("Quatre expertises réunies", 2), ("Vos interlocuteurs", 3)]))
P(CONTRAST_PAGE)

# 05 Nos expertises
EXP = [("Création", "plume", ["Identité visuelle", "Photographie et vidéo", "Communication"], False),
       ("Web", "web", ["Sites internet", "Boutiques en ligne", "Développement sur mesure"], True),
       ("Acquisition", "seo", ["Référencement naturel", "Campagnes publicitaires", "Stratégie marketing"], True),
       ("Pilotage", "mesure", ["Analyse des résultats", "Suivi commercial", "Automatisation"], False)]
def exptile(n, ic, items, on):
    col = "#FFFFFF" if on else "#0A0A0A"
    tag = '<span class="tagon">Mobilisé pour Bralina</span>' if on else ""
    lis = "".join(f"<li>{x}</li>" for x in items)
    return f'<div class="ex5{" on" if on else ""}"><div class="exh">{ico(ic, 40, col, 1.5)}{tag}</div><b>{n}</b><ul>{lis}</ul></div>'
P(f'''<section class="page">
  {mark()}
  {kick("02", "Qui sommes-nous ?")}
  {T("Une agence.<br>Quatre expertises.", style="position:absolute;left:120px;top:200px;width:760px")}
  <p class="stmt" style="left:120px;top:440px;width:640px">Pour Bralina, nous mobilisons surtout le web et l’acquisition de clients : construire la plateforme, puis la faire connaître.</p>
  <div class="exg">{"".join(exptile(*e) for e in EXP)}</div>
  {foot("Qui sommes-nous ?")}
</section>''')

# 06 Équipe
TEAM = [("diego", "Diego Penaloza Lopez", "Stratégie et développement commercial", "Votre interlocuteur principal, du cadrage du projet jusqu’au bilan des trois mois.", True),
        ("nadia", "Nadia Strica", "Direction artistique", "Univers graphique du site et confort de navigation de vos clients.", False),
        ("adrien", "Adrien Buchs", "Développement web", "Développement de la plateforme, de la boutique et du configurateur.", False)]
team = "".join(f'''<div class="pp"><div class="ph3" style="background-image:url(img/{img}.jpg)">{'<span class="tag3">Votre interlocuteur</span>' if lead else ''}</div>
  <b>{n}</b><span class="role">{r}</span><span class="d">{d}</span></div>''' for img, n, r, d, lead in TEAM)
P(f'''<section class="page">
  {mark()}
  {kick("02", "Qui sommes-nous ?")}
  {T("Des interlocuteurs<br>qui connaissent<br>votre projet.", style="position:absolute;left:120px;top:200px;width:700px")}
  <div class="team3">{team}</div>
  {foot("Qui sommes-nous ?")}
</section>''')

# =====================================================================================
# 07 Savoir-faire et ambitions
SEC["Ce que nous avons compris"] = len(pages) + 1
P(opener("03", "Ce que nous avons compris", "Ce que nous<br>avons compris.", "Ce que nous avons retenu de nos échanges : la force de votre atelier, ce qui limite aujourd’hui vos ventes et le temps que demande chaque commande.", [("Votre savoir-faire et vos réalisations", 1), ("Votre visibilité et votre potentiel", 3), ("Le temps passé sur chaque commande", 5), ("Trois objectifs pour Bralina", 8)]))
AMB = ["Renforcer votre présence dans le canton de Neuchâtel.", "Gagner des clients dans de nouvelles régions de Suisse.",
       "Donner à votre image le niveau de votre travail.", "Traiter davantage de commandes sans alourdir votre organisation."]
amb = "".join(f'<div class="ck">{ico("check", 24, "#0A0A0A", 1.8)}<span>{a}</span></div>' for a in AMB)
P(f'''<section class="page">
  {mark()}
  {kick("03", "Ce que nous avons compris")}
  {T("Un savoir-faire reconnu.<br>De nouvelles ambitions.", size=68, style="position:absolute;left:120px;top:200px;width:900px")}
  <div class="body3 sm" style="left:120px;top:390px;width:800px">
    <p>Entreprises, vêtements professionnels, clubs sportifs, associations, particuliers : au fil des années, Bralina s’est imposée dans la personnalisation textile grâce à son atelier et à la qualité de ses finitions.</p>
    <p>Votre réseau et vos partenariats vous apportent une clientèle fidèle. Votre ambition est maintenant d’aller plus loin, dans le canton comme dans le reste de la Suisse.</p>
    <p><b>Pour y parvenir, votre présence en ligne doit travailler pour vous, au même titre que votre réseau.</b></p>
  </div>
  <div class="cks" style="left:120px;top:720px;width:800px">{amb}</div>
  <div class="half-r" style="left:1080px;background-image:url(img/bralina-production.jpg);background-position:50% 50%"><span class="cap">L’atelier Bralina, au Landeron</span></div>
  {foot("Ce que nous avons compris", right=900)}
</section>''')

# 08 Réalisations
REFS = [("bralina-beg.jpg", "BEG SA · FC Coffrane", "Vêtements de travail et de club", "50% 50%"),
        ("bralina-ecussons.jpg", "FC Bassecourt", "Écussons brodés", "50% 50%"),
        ("bralina-pompiers.jpg", "Amicale des sapeurs-pompiers de Cologny", "T-shirts brodés", "50% 60%"),
        ("bralina-servette.jpg", "Servette FC Chênois Féminin", "Fanion du titre 2020/2021", "50% 40%")]
refs = "".join(f'<div class="rf"><i style="background-image:url(img/{im});background-position:{bp}"></i><span class="rfc"><b>{c}</b>{d}</span></div>' for im, c, d, bp in REFS)
SKL = ["Broderie", "Impression textile", "Sublimation", "Flocage", "Écussons", "Fanions"]
CLI = ["Entreprises", "Clubs sportifs", "Associations", "Particuliers"]
P(f'''<section class="page">
  {mark()}
  {kick("03", "Ce que nous avons compris")}
  {T("Votre travail<br>parle pour vous.", size=68, style="position:absolute;left:120px;top:200px;width:760px")}
  <div class="body3 sm" style="left:120px;top:390px;width:640px">
    <p>Les vêtements de BEG SA, les écussons du FC Bassecourt, le fanion du Servette FC Chênois Féminin : vos réalisations montrent la qualité de votre atelier mieux que n’importe quel discours.</p>
    <p><b>Ce sont elles qui convaincront vos futurs clients. Votre nouveau site les mettra au premier plan.</b></p>
  </div>
  <span class="kick" style="left:120px;top:690px">Vos savoir-faire</span>
  <div class="pls" style="left:120px;top:724px;width:680px">{"".join(f'<span class="pill">{x}</span>' for x in SKL)}</div>
  <span class="kick" style="left:120px;top:850px">Vos clients</span>
  <div class="pls" style="left:120px;top:884px;width:680px">{"".join(f'<span class="pill g">{x}</span>' for x in CLI)}</div>
  <div class="rfg">{refs}</div>
  {foot("Ce que nous avons compris", right=1080)}
</section>''')

# 09 Sponsoring et premier contact
phone9 = ('<div class="phn"><div class="pc"><div class="srch">' + ico("google", 18, "#5E5E5E", 1.8) + '<span>bralina</span></div>'
          '<div class="res"><span class="ru">bralina.ch</span><b>Bralina — Broderie et impression textile</b>'
          '<span class="rs">Broderie, impression textile, écussons et fanions. Le Landeron.</span></div>'
          '<div class="qm">?</div><span class="qmt">Que découvre-t-il<br>à ce moment-là ?</span></div></div>')
P(f'''<section class="page">
  {mark()}
  {kick("03", "Ce que nous avons compris")}
  {T("Vous avez déjà investi<br>pour être vu. Que se<br>passe-t-il ensuite ?", size=56, style="position:absolute;left:120px;top:200px;width:820px")}
  <div class="body3 sm s9" style="left:120px;top:418px;width:760px">
    <p>Chaque année, vous soutenez des clubs, des associations et des manifestations qui font connaître Bralina.</p>
    <p>Imaginez un chef d’entreprise qui aperçoit votre logo au bord d’un terrain de football. Il envisage justement de renouveler les vêtements de travail de ses collaborateurs. Quelques secondes plus tard, il recherche Bralina sur son téléphone.</p>
    <p>Il découvre votre entreprise, consulte vos réalisations et cherche à savoir si vous pouvez répondre à son besoin. <b>C’est à cet instant que peut commencer une nouvelle relation commerciale.</b></p>
    <p>Votre site doit lui permettre de comprendre immédiatement ce que vous proposez, de constater la qualité de votre travail et de vous transmettre son projet.</p>
    <p class="q9">Chaque investissement dans votre visibilité mérite une suite commerciale.</p>
  </div>
  <div class="half-r" style="left:960px;background-image:url(img/gen-terrain-bralina.jpg);background-position:44% 50%"><span class="cap">Mise en situation illustrative</span></div>
  <div style="position:absolute;left:1580px;top:390px;z-index:3;transform:scale(.92);transform-origin:0 0">{phone9}</div>
  {foot("Ce que nous avons compris", right=1000)}
</section>''')

# 10 Potentiel commercial inexploité
SEARCH = [("vêtements de travail brodés", "Neuchâtel"), ("maillots de club personnalisés", "Lausanne"),
          ("écussons brodés sur mesure", "Fribourg"), ("Arbeitskleidung besticken", "Bern"),
          ("Vereinsbekleidung bedrucken", "Biel/Bienne"), ("polos brodés entreprise", "La Chaux-de-Fonds")]
srch = "".join(f'<div>{ico("google", 18, "#5E5E5E", 1.8)}<span>{q}</span><em>{c}</em></div>' for q, c in SEARCH)
P(f'''<section class="page">
  {mark()}
  {kick("03", "Ce que nous avons compris")}
  {T("Un potentiel<br>commercial encore<br>inexploité.", size=70, style="position:absolute;left:120px;top:200px;width:700px")}
  <div class="srq" style="left:120px;top:500px;width:640px"><span class="kick" style="position:static">Exemples de recherches</span>{srch}</div>
  <div class="ed7" style="left:900px;top:210px;width:900px">
    <p class="lead7">Aujourd’hui, votre croissance repose surtout sur votre réseau et le bouche-à-oreille. C’est une force, mais elle dépend des personnes qui vous connaissent déjà.</p>
    <div class="c2">
      <p>Pendant ce temps, des entreprises, des clubs et des particuliers cherchent sur internet un atelier capable de broder, d’imprimer ou de personnaliser leurs textiles.</p>
      <p>Ils le font à Neuchâtel, mais aussi à Lausanne, à Fribourg, à Berne ou à Bienne, souvent en allemand dès que l’on passe la frontière linguistique. Ils comparent les sites qu’ils trouvent, puis contactent ceux qui leur inspirent confiance.</p>
      <p>Ces clients ne connaissent pas encore Bralina. Ils ne vous trouveront que si votre site apparaît sur leurs recherches, dans leur langue, avec des réalisations qui les rassurent.</p>
      <p><b>C’est le rôle du référencement et des versions allemande et anglaise prévus dans notre proposition.</b></p>
    </div>
  </div>
  {foot("Ce que nous avons compris")}
</section>''')

# 11 Le temps consacré à une commande
STEPS24 = ["Présenter les modèles.", "Communiquer les tarifs.", "Collecter les tailles.", "Récupérer le logo.", "Vérifier le fichier.",
           "Définir l’emplacement du marquage.", "Faire valider le visuel.", "Confirmer la commande.", "Organiser son suivi."]
st24 = "".join(f'<div><span class="n">{k+1:02d}</span><span>{x}</span></div>' for k, x in enumerate(STEPS24))
P(f'''<section class="page">
  <div class="half-l" style="width:760px;background-image:url(img/gen-commande.jpg);background-position:50% 50%"><span class="cap">Image d’illustration</span></div>
  {mark(left=900)}
  {kick("03", "Ce que nous avons compris", left=900)}
  <div class="it7w" style="left:900px;top:200px;width:900px">
    {T("Combien de temps consacrez-vous à une commande avant même de commencer à produire ?", size=50)}
    <div class="bd7"><p>Prenons une entreprise qui commande 24 polos brodés à son logo. Avant que la machine ne démarre, votre équipe intervient généralement à chacune de ces étapes, par téléphone ou par e-mail.</p></div>
    <div class="st24">{st24}</div>
    <p class="pull7 in">Une partie de ce travail peut désormais être réalisée directement par vos clients, au moment de leur commande.</p>
  </div>
  {foot("Ce que nous avons compris", left=900)}
</section>''')

# 12 Aujourd'hui / demain
AD = [("personne", "Une entreprise", "qui veut habiller ses équipes",
       "Elle découvre votre site, puis doit vous écrire ou vous appeler pour connaître les modèles disponibles et leur prix. Plusieurs échanges sont nécessaires avant le devis.",
       "Elle choisit ses polos, importe son logo, voit le prix selon la quantité et passe commande, ou demande un devis détaillé si son projet est particulier.", ""),
      ("cible", "Un club", "qui équipe ses joueurs",
       "Le responsable rassemble les tailles, les noms et les numéros de chacun, les transmet par e-mail, puis relance pour les paiements.",
       "Il commande les maillots en ligne avec les noms et les numéros, paie en une fois et suit l’avancement de sa commande.", "Avec la boutique de club en option, chaque membre commande et paie sa propre tenue."),
      ("construire", "L’atelier Bralina", "qui prépare la production",
       "Les informations arrivent par morceaux : tailles dans un e-mail, logo dans un autre, validation par téléphone. Il faut tout rassembler avant de produire.",
       "La commande arrive complète : tailles, logo, emplacement, aperçu et paiement. Votre équipe contrôle le fichier et le marquage, puis lance la production.", "")]
def adcol(ic, t, st, a, d, n):
    nt = f'<p class="adn">{n}</p>' if n else ""
    return (f'<div class="ad"><div class="adh">{ico(ic, 36, "#0A0A0A", 1.5)}<div><b>{t}</b><span>{st}</span></div></div>'
            f'<div class="ada"><span class="adl">Aujourd’hui</span><p>{a}</p></div>'
            f'<div class="add"><span class="adl">Demain, avec votre nouvelle plateforme</span><p>{d}</p>{nt}</div></div>')
P(f'''<section class="page">
  {mark()}
  {kick("03", "Ce que nous avons compris")}
  {T("Ce qui change pour vos clients<br>et pour votre atelier.", size=64, style="position:absolute;left:120px;top:200px;width:1200px")}
  <div class="ads">{"".join(adcol(*a) for a in AD)}</div>
  {foot("Ce que nous avons compris")}
</section>''')

# 13 Simulation du temps économisé (15 minutes par commande)
SIM_PG = len(pages) + 1
SIM = [(30, "7 h 30", 90), (50, "12 h 30", 150), (100, "25 heures", 300), (150, "37 h 30", 450)]
for c, m, a in SIM:
    assert c * 15 * 12 / 60 == a
sim = "".join(f'''<div class="sr{" on" if c == 100 else ""}"><span class="c">{c}<em>commandes par mois</em></span>
  <span class="m">{m}<em>gagnées par mois</em></span><div class="bar"><i style="width:{a/450*100:.1f}%"></i></div><span class="a">{a} h<em>par an</em></span></div>''' for c, m, a in SIM)
P(f'''<section class="page">
  {mark()}
  {kick("03", "Ce que nous avons compris")}
  {T("Et si chaque commande<br>vous faisait gagner<br>15 minutes ?", size=64, style="position:absolute;left:120px;top:200px;width:760px")}
  <div class="body3 sm" style="left:120px;top:440px;width:660px">
    <p>Imaginons qu’une commande passée sur votre nouvelle plateforme fasse économiser à votre équipe quinze minutes d’échanges et de traitement administratif.</p>
    <p>Voici ce que cela représenterait à l’échelle d’une année.</p>
  </div>
  <div class="hl13" style="left:120px;top:650px;width:700px"><span class="v">300 heures<br>par année.</span>
    <span class="c">L’équivalent de plus de 37 journées de travail de huit heures, pour 100 commandes mensuelles.</span></div>
  <div class="sim" style="left:920px;top:210px;width:880px"><div class="shd"><span>Volume</span><span>Par mois</span><span>Temps gagné sur une année</span></div>{sim}</div>
  <p class="stmt" style="left:920px;top:690px;width:880px;font-size:24px">Du temps que votre équipe peut consacrer à la production, à de nouveaux clients et aux projets les plus importants.</p>
  <p class="disc" style="left:920px;top:870px;width:880px">Simulation indicative basée sur une économie hypothétique de 15 minutes par commande. Le gain réel dépendra de vos volumes et de votre organisation actuelle.</p>
  {foot("Ce que nous avons compris")}
</section>''')

# 14 Trois objectifs
GOALS = [("personne", "Acquérir de nouveaux clients", "Être trouvé par les entreprises, les clubs et les particuliers qui ne vous connaissent pas encore, à Neuchâtel et dans les autres régions de Suisse."),
         ("panier", "Développer votre chiffre d’affaires", "Ouvrir un canal de vente disponible jour et nuit, et vendre davantage à vos clients actuels, notamment aux membres de vos clubs partenaires."),
         ("auto", "Simplifier votre organisation", "Recevoir des commandes complètes, réduire les échanges répétitifs et traiter un volume plus important sans alourdir votre équipe.")]
goals = "".join(f'''<div class="g3"><div class="gi">{ico(i, 44, "#0A0A0A", 1.5)}</div><span class="gn">0{k+1}</span><b>{t}</b><p>{d}</p></div>''' for k, (i, t, d) in enumerate(GOALS))
P(f'''<section class="page">
  {mark()}
  {kick("03", "Ce que nous avons compris")}
  {T("Trois objectifs pour<br>votre développement.", style="position:absolute;left:120px;top:200px;width:1200px")}
  <div class="goals3" style="top:470px">{goals}</div>
  {foot("Ce que nous avons compris")}
</section>''')

# =====================================================================================
# 15 La plateforme
SEC["Notre proposition"] = len(pages) + 1
P(opener("04", "Notre proposition", "Notre<br>proposition.", "La plateforme que nous proposons de construire pour Bralina, et ce qu’elle change concrètement pour vos clients, vos partenaires et votre équipe.", [("Une plateforme, trois usages", 1), ("La vitrine et la boutique en ligne", 2), ("Le configurateur textile", 4), ("Toute la Suisse et vos clubs", 6), ("La mesure des résultats", 8)]))
CARDS = [("bralina-ecussons.jpg", "Clubs sportifs"), ("bralina-beg.jpg", "Entreprises"),
         ("bralina-pompiers.jpg", "Associations"), ("bralina-servette.jpg", "Fanions et écussons")]
home = (SITE_NAV +
        '<div class="sh"><div class="sht"><span class="ey">Broderie · Impression · Swiss Made</span>'
        '<h3>Vos couleurs, brodées en Suisse.</h3><p>Choisissez l’article, placez votre logo, voyez votre prix. Nous produisons à l’atelier.</p>'
        '<div class="btns"><span class="b1">Personnaliser un article</span><span class="b2">Demander un devis</span></div></div>'
        '<div class="shi" style="background-image:url(img/gen-club.jpg)"></div></div>'
        '<div class="scards">' + "".join(f'<div><i style="background-image:url(img/{im});background-size:cover;background-position:center"></i><span>{t}</span></div>' for im, t in CARDS) + '</div>')
phone = ('<div class="phn"><div class="pc"><div class="pt">' + LOGO_B + ico("panier", 18, "#0A0A0A", 1.6) + '</div>'
         '<i class="pim" style="background-image:url(img/bralina-pompiers.jpg)"></i>'
         '<div class="pb"><span class="ey">T-shirt · coton bio</span><b>T-shirt brodé</b>'
         + swatches(["#B3202A", "#1F2A44", "#111111", "#F4F4F2"], 22) +
         '<div class="tiers"><span>1–9</span><span class="on">10–24</span><span>25+</span></div>'
         '<span class="b1">Personnaliser</span></div></div></div>')
FCT = [("web", "Site vitrine", "Présenter votre atelier et rassurer vos futurs clients."),
       ("ecommerce", "Boutique en ligne", "Vendre vos articles directement sur internet."),
       ("construire", "Configurateur textile", "Laisser vos clients placer leur logo et voir leur prix."),
       ("rapport", "Espace de gestion", "Suivre commandes, clients et fichiers au même endroit.")]
fct = "".join(f'<div class="fc">{ico(i, 30)}<div><b>{t}</b><span>{d}</span></div></div>' for i, t, d in FCT)
P(f'''<section class="page">
  {mark()}
  {kick("04", "Notre proposition")}
  {T("Un seul outil pour<br>vendre, personnaliser<br>et gérer vos commandes.", size=56, style="position:absolute;left:120px;top:200px;width:700px")}
  <p class="lead3" style="position:absolute;left:120px;top:395px;width:620px;font-size:20px">Votre plateforme accompagne vos clients de leur première recherche jusqu’à la commande, et donne à votre équipe les moyens de traiter l’activité qu’elle génère.</p>
  <div class="fcs" style="left:120px;top:530px;width:600px">{fct}</div>
  <p class="note3" style="left:120px;top:900px;width:600px">Sur ordinateur, tablette et téléphone, en français, en allemand et en anglais.</p>
  {browser(800, 170, 1088, 740, home)}
  <div style="position:absolute;left:1610px;top:470px;z-index:3;transform:scale(.86);transform-origin:0 0">{phone}</div>
  <span class="mq" style="left:1180px;top:935px">Maquette indicative</span>
  {foot("Notre proposition", right=1200)}
</section>''')

# 16 Site vitrine
REAL = [("bralina-beg.jpg", "BEG SA — vêtements de travail"), ("bralina-ecussons.jpg", "Écussons de club"),
        ("bralina-pompiers.jpg", "T-shirts d’amicale"), ("bralina-servette.jpg", "Fanion brodé"),
        ("bralina-production.jpg", "Broderie en production"), ("bralina-ecusson-detail.jpg", "Finitions")]
realis = (SITE_NAV + '<div class="rl"><span class="ey">Réalisations</span><h3>Nos réalisations.</h3>'
          '<div class="chips"><span class="chip on">Tout</span><span class="chip">Entreprises</span><span class="chip">Clubs sportifs</span>'
          '<span class="chip">Associations</span><span class="chip">Particuliers</span></div>'
          '<div class="rg">' + "".join(f'<div><i style="overflow:hidden"><img src="img/{im}" style="display:block;width:100%;height:100%;object-fit:cover;object-position:{"50% 80%" if "pompiers" in im else "50% 50%"}"></i><span>{t}</span></div>' for im, t in REAL) + '</div></div>')
VIT = [("camera", "Vos réalisations", "De vraies références clients, classées par type de client : entreprises, clubs, associations."),
       ("construire", "Votre atelier", "Vos machines et votre production au Landeron : la preuve que tout est fait chez vous."),
       ("pinceau", "Vos techniques", "Broderie, impression, sublimation, flocage : ce qui convient à chaque projet."),
       ("fichier", "Votre demande de devis", "Un formulaire qui recueille d’emblée les quantités, les délais et le logo.")]
vit = "".join(f'<div class="vb">{ico(i, 30)}<b>{t}</b><span>{d}</span></div>' for i, t, d in VIT)
P(f'''<section class="page">
  {mark()}
  {kick("04", "Notre proposition")}
  {T("Une vitrine qui rassure<br>avant le premier appel.", size=62, style="position:absolute;left:120px;top:200px;width:820px")}
  <p class="lead3" style="position:absolute;left:120px;top:370px;width:740px;font-size:21px">Un nouveau prospect se fait une opinion en quelques secondes. Avant même de vous contacter, il doit voir ce que vous savez faire, pour qui, et comment vous confier son projet.</p>
  <div class="vbs" style="left:120px;top:540px;width:760px">{vit}</div>
  {browser(960, 170, 928, 740, realis, "bralina.ch/realisations")}
  <span class="mq" style="left:960px;top:935px">Maquette indicative</span>
  {foot("Notre proposition", right=1000)}
</section>''')

# 17 Boutique
PRODS = [("polo", "#1F2A44", "Polo piqué", SW[:4]), ("veste", "#111111", "Veste softshell", ["#111111", "#1F2A44", "#5B5F66"]),
         ("tshirt", "#F4F4F2", "T-shirt coton bio", SW), ("sweat", "#5B5F66", "Sweat col rond", ["#5B5F66", "#111111", "#1F2A44", "#2E4A3B"]),
         ("gilet", "#2E4A3B", "Gilet de travail", ["#2E4A3B", "#111111", "#5B5F66"]), ("casquette", "#B3202A", "Casquette brodée", ["#B3202A", "#111111", "#1F2A44", "#F4F4F2"])]
grid = "".join(f'<div class="pr"><div class="prv">{garment(k, c, 150)}</div><b>{n}</b>{swatches(cs, 12)}<span class="pt2">Prix dégressif dès 10 pièces</span></div>' for k, c, n, cs in PRODS)
shop = (SITE_NAV + '<div class="shp"><div class="flt"><span class="ey">Filtres</span>'
        '<div class="fg"><b>Catégorie</b><span class="on">Vêtements de travail</span><span>Clubs et sport</span><span>Accessoires</span></div>'
        '<div class="fg"><b>Marque</b><span>Toutes les marques</span></div>'
        '<div class="fg"><b>Couleur</b>' + swatches(SW, 16) + '</div>'
        '<div class="fg"><b>Taille</b><div class="szs"><i>S</i><i>M</i><i>L</i><i>XL</i></div></div></div>'
        '<div class="pgd"><span class="ey">Boutique · Vêtements de travail</span><h3>Vêtements de travail</h3>'
        '<div class="prs">' + grid + '</div></div></div>')
FEAT = ["Catalogue par catégories et par marques.", "Filtres par couleur, taille et usage.", "Tarifs dégressifs selon les quantités.",
        "Paiement par carte ou TWINT.", "Comptes clients et historique des achats.", "Demande de devis pour les projets particuliers."]
feat = "".join(f'<div class="ck sm">{ico("check", 20, "#0A0A0A", 1.8)}<span>{a}</span></div>' for a in FEAT)
P(f'''<section class="page">
  {mark()}
  {kick("04", "Notre proposition")}
  {T("Vos clients peuvent<br>commander, même lorsque<br>votre atelier est fermé.", size=52, style="position:absolute;left:120px;top:200px;width:780px")}
  <div class="body3 sm s17" style="left:120px;top:385px;width:760px">
    <p>Un responsable de club prépare la commande de ses équipes le dimanche soir. Un chef d’entreprise sélectionne ses vêtements de travail après sa journée. Un particulier personnalise un article depuis son téléphone.</p>
    <p>Les commandes courantes se font en autonomie. Votre équipe garde la relation et le conseil pour les projets qui demandent votre expertise.</p>
  </div>
  <div class="cks two" style="left:120px;top:630px;width:780px">{feat}</div>
  <p class="pull7" style="left:120px;top:850px;width:760px;font-size:24px">Vous augmentez votre capacité à recevoir des commandes sans étendre vos horaires d’ouverture.</p>
  {browser(940, 170, 948, 740, shop, "bralina.ch/boutique/vetements-de-travail")}
  <span class="mq" style="left:940px;top:935px">Maquette indicative · articles dessinés · boutique PrestaShop</span>
  {foot("Notre proposition", right=1000)}
</section>''')

# 18 Configurateur — commande fictive « Menuiserie Durand » : 24 polos (S 4, M 8, L 8, XL 4), prix fictifs
SIZES = [("S", 4), ("M", 8), ("L", 8), ("XL", 4)]
QTY = sum(q for _, q in SIZES); assert QTY == 24
UNIT = 39  # CHF fictif par polo brodé, palier 10–24
TOTAL = QTY * UNIT; assert TOTAL == 936
LOGO_D = ('<g transform="translate(232 150)"><rect width="52" height="52" rx="8" fill="#F2F2F2"/>'
          '<path d="M15 13 H24 Q38 13 38 26 Q38 39 24 39 H15 Z" fill="none" stroke="#1F2A44" stroke-width="4.5"/></g>')
POLO = ('<svg viewBox="0 0 400 420" class="polo">'
        '<path d="M70 92 L150 48 Q200 78 250 48 L330 92 L392 176 L334 208 L322 170 L322 404 L78 404 L78 170 L66 208 L8 176 Z" fill="#1F2A44"/>'
        '<path d="M150 48 L200 108 L250 48" fill="none" stroke="#2E3B5C" stroke-width="10"/><path d="M200 108 V176" stroke="#2E3B5C" stroke-width="3"/>'
        '<circle cx="200" cy="130" r="4" fill="#3A4A70"/><circle cx="200" cy="156" r="4" fill="#3A4A70"/>'
        '<rect x="222" y="140" width="72" height="104" fill="none" stroke="#FFFFFF" stroke-width="1.6" stroke-dasharray="5 5"/>'
        + LOGO_D + '<text x="258" y="226" text-anchor="middle" font-family="Figtree" font-size="10" font-weight="700" letter-spacing="1.6" fill="#F2F2F2">DURAND</text></svg>')
def mk(n): return f'<span class="mk">{n}</span>'
cfg = (SITE_NAV + '<div class="cf"><div class="cfl">' + mk(3) + POLO + '<div class="hint">Aperçu · poitrine gauche · 8 × 8 cm</div></div><div class="cfr">'
       '<div class="cft">' + mk(1) + '<div><span class="ey">Polo piqué · Marine</span><b class="pn">Polo brodé à votre logo</b></div></div>'
       '<div class="row">' + mk(2) + '<span class="lab">Logo</span><span class="upl">' + ico("upload", 16, "#0A0A0A", 1.8) + 'logo-durand.svg</span></div>'
       '<div class="row"><span class="lab">Technique</span><span class="chip on">Broderie</span><span class="chip">Impression</span></div>'
       '<div class="row"><span class="lab">Emplacement</span><span class="chip on">Poitrine</span><span class="chip">Dos</span><span class="chip">Manche</span></div>'
       '<div class="row"><span class="lab">Tailles</span>' + "".join(f'<span class="sz">{s}<b>{q}</b></span>' for s, q in SIZES) + f'<span class="qt">{QTY} pièces</span></div>'
       f'<div class="row"><span class="lab">Prix</span><div class="tiers"><span>1–9</span><span class="on">10–24</span><span>25+</span></div><span class="live">CHF {UNIT}.– / pièce</span></div>'
       f'<div class="tot8">' + mk(4) + f'<div><span>Total brodé · {QTY} pièces</span><b>CHF {TOTAL}.–</b></div><span class="b1">Valider l’aperçu</span></div>'
       '</div></div>')
STEPS = [("ecommerce", "Choisir", "Le vêtement, sa couleur et les quantités par taille."),
         ("upload", "Personnaliser", "Importer un logo, ajouter un texte, un nom ou un numéro."),
         ("oeil", "Visualiser", "Voir le marquage sur le vêtement et le prix, mis à jour en direct."),
         ("check", "Commander", "Valider l’aperçu et payer. Votre atelier contrôle le fichier avant production.")]
steps = "".join(f'<div class="stp"><span class="sn3">0{k+1}</span>{ico(i, 28, "#FFFFFF", 1.5)}<div><b>{t}</b><span>{d}</span></div></div>' for k, (i, t, d) in enumerate(STEPS))
P(f'''<section class="page ink">
  {mark(True)}
  {kick("04", "Notre proposition", dark=True)}
  {T("Vos clients personnalisent.<br>Votre équipe reçoit une<br>commande structurée.", dark=True, size=52, style="position:absolute;left:120px;top:200px;width:700px")}
  <div class="stps" style="left:120px;top:420px;width:640px">{steps}</div>
  <p class="note3 dk" style="left:120px;top:840px;width:640px">Votre équipe reçoit la commande avec le logo, l’emplacement, les tailles et l’aperçu validé : tout ce qu’il faut pour contrôler et préparer la production.</p>
  {browser(840, 170, 1048, 740, cfg, "bralina.ch/personnaliser")}
  <span class="mq dk" style="left:840px;top:935px">Maquette indicative · logo, données et tarifs fictifs</span>
  {foot("Notre proposition", dark=True, right=1200)}
</section>''')

# 19 Espace de gestion
ORD = [("B-1048", "Menuiserie Durand", f"{QTY} polos brodés", "Logo à valider", "w"),
       ("B-1047", "FC Les Prés", "38 maillots, noms et numéros", "En production", "p"),
       ("B-1046", "Amicale des pompiers", "40 T-shirts", "Prêt à expédier", "r"),
       ("B-1045", "Fiduciaire Morel", "12 vestes softshell", "Expédiée", "d")]
orows = "".join(f'<div class="or{" sel" if a == "B-1048" else ""}"><span class="on2">{a}</span><b>{b}</b><span>{c}</span><span class="stt {s}">{d}</span></div>' for a, b, c, d, s in ORD)
MENU = [("rapport", "Tableau de bord"), ("panier", "Commandes"), ("prix", "Produits"), ("personne", "Clients"),
        ("boite", "Stocks"), ("fichier", "Documents"), ("auto", "Automatisations")]
menu = "".join(f'<span class="{"on" if l == "Commandes" else ""}">{ico(i, 16, "#0A0A0A", 1.6)}{l}</span>' for i, l in MENU)
det = (f'<div class="odet"><div><span class="ey">Commande B-1048 · Menuiserie Durand</span><b>{QTY} polos piqués marine · broderie poitrine</b></div>'
       '<div class="odz">' + "".join(f'<span>{s}<b>{q}</b></span>' for s, q in SIZES) + '</div>'
       '<div class="odf">' + ico("fichier", 16, "#0A0A0A", 1.6) + f'logo-durand.svg · aperçu validé · payé CHF {TOTAL}.–</div></div>')
admin = ('<div class="adm"><div class="asd">' + LOGO_B + '<div class="amn">' + menu + '</div></div><div class="amain">'
         '<span class="ey">Espace de gestion</span><h3>Commandes</h3>'
         '<div class="otb"><div class="oh"><span>N°</span><span>Client</span><span>Articles</span><span>Statut</span></div>' + orows + '</div>' + det + '</div></div>')
CMP = [("Rechercher un logo dans ses e-mails", "Retrouver le fichier dans la commande"),
       ("Regrouper les tailles à la main", "Lire directement les quantités par taille"),
       ("Recalculer les tarifs", "Appliquer les règles de prix définies"),
       ("Confirmer chaque commande", "Envoyer une confirmation automatique"),
       ("Répondre aux demandes de suivi", "Informer le client de l’avancement"),
       ("Rechercher un ancien achat", "Ouvrir l’historique du client")]
cmp_ = "".join(f'<div><span class="a">{a}</span><span class="ar">→</span><span class="b">{b}</span></div>' for a, b in CMP)
P(f'''<section class="page">
  {mark()}
  {kick("04", "Notre proposition")}
  {T("Moins d’e-mails.<br>Plus de temps pour<br>votre atelier.", size=56, style="position:absolute;left:120px;top:200px;width:800px")}
  <div class="cmp19" style="left:120px;top:420px;width:800px"><div class="h"><span>Aujourd’hui</span><span></span><span>Avec la nouvelle plateforme</span></div>{cmp_}</div>
  <p class="stmt" style="left:120px;top:812px;width:800px;font-size:22px">L’objectif : permettre à Bralina de traiter davantage de commandes avec une organisation plus efficace.</p>
  <p class="note3" style="left:120px;top:900px;width:800px;font-size:15px">La connexion automatique aux catalogues et aux stocks de vos fournisseurs reste une option, soumise à une étude technique.</p>
  {browser(990, 170, 898, 740, admin, "bralina.ch/admin")}
  <span class="mq" style="left:990px;top:935px">Maquette indicative · données fictives</span>
  {foot("Notre proposition", right=960)}
</section>''')

# 20 Développement géographique (data/ch-cantons.geojson, Code for Germany « click_that_hood »)
LANG = {"Genève": "fr", "Vaud": "fr", "Neuchâtel": "ne", "Jura": "fr", "Fribourg": "bi", "Valais": "bi", "Bern": "bi",
        "Graubünden": "bi", "Ticino": "it"}
FILL = {"ne": "#0A0A0A", "fr": "#6B6B68", "bi": "#A9A9A5", "de": "#D3D3CE", "it": "#E9E9E5"}
def chmap(W=960):
    geo = json.loads((HERE / "data/ch-cantons.geojson").read_text())
    lon0, lat0 = 5.94, 47.82
    cx = math.cos(math.radians(46.8))
    k = W / ((10.50 - lon0) * cx)
    pr = lambda lo, la: ((lo - lon0) * cx * k, (lat0 - la) * k)
    out = []
    for f in geo["features"]:
        nm = f["properties"]["name"]; d = ""
        for poly in f["geometry"]["coordinates"]:
            for ring in poly:
                d += "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in (pr(*p[:2]) for p in ring)) + " Z "
        out.append(f'<path d="{d}" fill="{FILL[LANG.get(nm, "de")]}" stroke="#FAFAF8" stroke-width="1.4" stroke-linejoin="round"/>')
    H = (lat0 - 45.80) * k
    ne = pr(6.93, 46.99)
    CITIES = [("Genève", 6.14, 46.20), ("Lausanne", 6.63, 46.52), ("Fribourg", 7.16, 46.80), ("Berne", 7.45, 46.95),
              ("Bâle", 7.59, 47.56), ("Zurich", 8.54, 47.37), ("Lucerne", 8.31, 47.05), ("Saint-Gall", 9.38, 47.42),
              ("Sion", 7.36, 46.23), ("Lugano", 8.95, 46.00)]
    for n, lo, la in CITIES:
        x, y = pr(lo, la)
        out.append(f'<line x1="{ne[0]:.1f}" y1="{ne[1]:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="#0A0A0A" stroke-width="1.2" stroke-dasharray="3 5" opacity=".55"/>')
    for n, lo, la in CITIES:
        x, y = pr(lo, la)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#FFFFFF" stroke="#0A0A0A" stroke-width="1.6"/>'
                   f'<text x="{x:.1f}" y="{y-14:.1f}" class="cty">{n}</text>')
    out.append(f'<circle cx="{ne[0]:.1f}" cy="{ne[1]:.1f}" r="22" fill="none" stroke="#0A0A0A" stroke-width="1.4"/>'
               f'<circle cx="{ne[0]:.1f}" cy="{ne[1]:.1f}" r="10" fill="#FFFFFF" stroke="#0A0A0A" stroke-width="3"/>'
               f'<path d="M{ne[0]-16:.1f} {ne[1]-16:.1f} L{ne[0]-70:.1f} {ne[1]-90:.1f} H8" fill="none" stroke="#0A0A0A" stroke-width="1.2"/>'
               f'<text x="8" y="{ne[1]-100:.1f}" class="ctyb">Neuchâtel</text>'
               f'<text x="8" y="{ne[1]-70:.1f}" class="ctys">Point de départ</text>')
    return f'<svg width="{W}" height="{H:.0f}" viewBox="0 0 {W} {H:.0f}" class="chm">' + "".join(out) + "</svg>"
LEG = [("ne", "Canton de Neuchâtel"), ("fr", "Francophone"), ("bi", "Bilingue ou trilingue"), ("de", "Germanophone"), ("it", "Italophone")]
leg = '<span class="lt">Régions linguistiques de Suisse</span>' + "".join(f'<span><i style="background:{FILL[k]}"></i>{l}</span>' for k, l in LEG)
GEO = [("globe", "Trois langues incluses", "Français, allemand et anglais : le site, la boutique et les e-mails de commande."),
       ("google", "Une visibilité dans chaque région", "Des pages de prestations et de produits préparées pour les recherches locales, en français comme en allemand."),
       ("pin", "De nouveaux marchés", "Une entreprise bernoise ou un club zurichois peut découvrir Bralina, comprendre votre offre et commander dans sa langue.")]
geo = "".join(f'<div class="fc">{ico(i, 30)}<div><b>{t}</b><span>{d}</span></div></div>' for i, t, d in GEO)
P(f'''<section class="page">
  {mark()}
  {kick("04", "Notre proposition")}
  {T("De Neuchâtel<br>à toute la Suisse.", style="position:absolute;left:120px;top:200px;width:760px")}
  <div class="body3 sm" style="left:120px;top:400px;width:660px">
    <p>La Suisse alémanique représente la majorité du marché suisse. Un site uniquement en français vous en ferme l’accès.</p>
    <p>Votre plateforme est conçue pour que Bralina soit trouvée et comprise au-delà de la frontière linguistique.</p>
  </div>
  <div class="fcs" style="left:120px;top:600px;width:660px">{geo}</div>
  <div class="mapw" style="left:880px;top:200px">{chmap(940)}<div class="leg">{leg}</div></div>
  {foot("Notre proposition")}
</section>''')

# 21 Boutiques de clubs (option)
QA = [("Un nouveau joueur rejoint le club en cours de saison ?", "Il commande sa tenue."),
      ("Un membre veut une veste supplémentaire ?", "Il retrouve la collection de son club en ligne."),
      ("Une famille renouvelle l’équipement de ses enfants ?", "Elle commande directement depuis la boutique.")]
qa = "".join(f'<div><span class="q">{q}</span><span class="r">{r}</span></div>' for q, r in QA)
P(f'''<section class="page">
  <div class="half-l" style="width:700px;background-image:url(img/gen-club.jpg);background-position:40% 50%"><span class="cap">Image d’illustration</span></div>
  {mark(left=840)}
  {kick("04", "Notre proposition", left=840)}
  <div class="it7w" style="left:840px;top:200px;width:960px">
    {T("Transformer un partenariat<br>avec un club en ventes récurrentes.", size=50)}
    <span class="pill" style="margin-top:22px;align-self:flex-start">Option · CHF 1’500.–</span>
    <div class="bd7 b21"><p>Aujourd’hui, lorsqu’un club veut équiper ses membres, une personne doit centraliser les commandes, collecter les tailles et organiser les paiements.</p>
    <p>Avec une boutique dédiée aux couleurs du club, chaque membre commande directement ses équipements auprès de Bralina.</p></div>
    <div class="qa21">{qa}</div>
    <div class="bd7 b21"><p><b>Vous créez une relation commerciale avec chaque membre du club, tout au long de l’année.</b> La même logique pourra être étudiée pour les entreprises qui équipent régulièrement de nouveaux collaborateurs.</p></div>
  </div>
  {foot("Notre proposition", left=840)}
</section>''')

# 22 Mesure
KPI = [("Nouveaux clients", "Les clients qui commandent pour la première fois."), ("Demandes de devis", "Le nombre de demandes reçues par le site."),
       ("Commandes", "Les commandes passées en ligne, mois après mois."), ("Chiffre d’affaires", "Les ventes réalisées par la boutique."),
       ("Régions", "La provenance géographique de vos clients."), ("Produits", "Les articles les plus commandés."),
       ("Fidélité", "Les clients qui recommandent.")]
kpi = "".join(f'<div>{ico("mesure", 22, "#0A0A0A", 1.6)}<span><b>{k}</b>{d}</span></div>' for k, d in KPI)
P(f'''<section class="page">
  {mark()}
  {kick("04", "Notre proposition")}
  {T("Mesurer ce que<br>votre site<br>vous rapporte.", size=70, style="position:absolute;left:120px;top:200px;width:700px")}
  <p class="pull7" style="left:120px;bottom:170px;width:620px">Un site internet est un investissement. Vous devez pouvoir en suivre le retour.</p>
  <div class="ed7" style="left:900px;top:210px;width:900px">
    <p class="lead7">Dès la mise en ligne, un tableau de bord simple vous montre ce que la plateforme apporte à Bralina.</p>
    <div class="kp7 k8">{kpi}</div>
    <div class="c1"><p>Ces indicateurs montrent les tendances : ce qui fonctionne, les régions qui répondent, les produits à mettre en avant. Une partie des ventes reste difficile à rattacher à une action précise, par exemple lorsqu’un client vous a vu au bord d’un terrain avant de commander. Nous l’indiquerons toujours clairement.</p></div>
  </div>
  {foot("Notre proposition")}
</section>''')

# =====================================================================================
# 23–25 Études de cas
SEC["Nos références"] = len(pages) + 1
P(opener("05", "Nos références", "Trois projets que<br>nous avons réalisés.", "Avant de vous demander votre confiance, voici ce que nous avons déjà construit pour d’autres entreprises. Chacun de ces projets répond à un enjeu que l’on retrouve chez Bralina.", [("Masini Groupe · plus de demandes grâce au site", 1), ("CLOWN.ART · une boutique en ligne qui vend", 2), ("Bissap Drink · une marque lancée et commandable en ligne", 3)], refs=True))
def case(d, i=1):
    res = "".join(f'<div><span class="v">{v}</span><span class="c">{c}</span></div>' for v, c in d["res"])
    blk = "".join(f'<div><span class="kick" style="position:static">{k}</span><p>{t}</p></div>' for k, t in d["blocks"])
    logo = f'<img class="clogo" src="{d["logo"]}" style="height:{d.get("lh", 44)}px">' if d.get("logo") else ""
    return f'''<section class="page">
  {mark()}
  {kick("05", f"Nos références · projet {i} sur 3")}
  <div class="csh" style="left:120px;top:190px;width:900px">{logo}<span class="pill g">{d["sector"]}</span></div>
  {T(d["title"], size=50, style="position:absolute;left:120px;top:270px;width:900px")}
  <div class="cblk" style="left:120px;top:430px;width:900px">{blk}</div>
  <div class="cres {d.get("rv", "")}" style="left:120px;top:{d.get("rtop", 660)}px;width:900px">{res}</div>
  <p class="cbr" style="left:120px;top:{d.get("btop", 792)}px;width:900px"><span>Pour Bralina</span>{d["bralina"]}</p>
  <div class="half-r" style="left:1080px;background-image:url({d["img"]});background-position:{d.get("bp", "50% 0%")};background-color:#EDEDEA">{d.get("cap", "")}</div>
  <p class="csrc" style="left:120px;top:{d.get("stop", 918)}px;width:900px">{d["src"]}</p>
  {foot("Nos références", right=880)}
</section>'''
for i, d in enumerate(CASES, 1):
    P(case(d, i))

# 26 Trois mois offerts
SEC["Votre accompagnement"] = len(pages) + 1
P(opener("06", "Votre accompagnement", "Votre<br>accompagnement.", "Comment nous travaillons avec vous : la méthode, le calendrier de réalisation et les trois mois qui suivent la mise en ligne.", [("Trois mois d’accompagnement offerts", 1), ("Un projet construit avec vous", 2), ("Douze semaines de réalisation", 3)]))
ACC = ["Une stratégie de lancement adaptée à votre clientèle.", "Les premières actions de communication auprès de vos clients et partenaires.",
       "L’analyse des visites, des demandes et des commandes.", "Des recommandations concrètes pour améliorer vos ventes.", "Un bilan complet après trois mois."]
acc = "".join(f'<div class="ck">{ico("check", 22, "#0A0A0A", 1.8)}<span>{a}</span></div>' for a in ACC)
P(f'''<section class="page">
  {mark()}
  {kick("06", "Votre accompagnement")}
  {T("Trois mois<br>d’accompagnement offerts.", size=64, style="position:absolute;left:120px;top:200px;width:900px")}
  <p class="lead3" style="position:absolute;left:120px;top:370px;width:760px;font-size:22px">Un site ne vend pas seul le jour de sa mise en ligne. Nous restons à vos côtés pour qu’il trouve rapidement ses premiers clients.</p>
  <span class="kick" style="left:120px;top:500px">Ce qui est compris</span>
  <div class="cks" style="left:120px;top:535px;width:760px">{acc}</div>
  <p class="note3" style="left:120px;top:870px;width:760px">La stratégie de lancement et le suivi marketing sont offerts. Les dépenses publicitaires et la gestion de campagnes payantes restent facultatives et font l’objet d’un accord séparé.</p>
  <div class="panel3" style="left:1080px">
    <div class="big3"><span class="v">3</span><span class="c">mois de suivi marketing offerts</span></div>
    <div class="ex" style="top:620px"><div><b>Stratégie de lancement</b><em>Offerte</em></div>
      <div><b>Suivi marketing</b><em>3 mois offerts</em></div><div><b>Bilan</b><em>À trois mois</em></div></div>
  </div>
  {foot("Votre accompagnement", right=880)}
</section>''')

# 27 Méthode
PH = [("Comprendre<br>et structurer", "Vos besoins, vos collections, vos tarifs et le fonctionnement commercial de la boutique."),
      ("Concevoir", "L’identité visuelle du site et les maquettes des pages principales, soumises à votre validation."),
      ("Développer", "Le site vitrine, la boutique, le configurateur et votre espace de gestion."),
      ("Tester<br>et lancer", "Parcours de commande, paiements, personnalisation et traductions. Formation de votre équipe, puis mise en ligne."),
      ("Accompagner", "La stratégie de lancement et le suivi des premiers résultats, pendant trois mois.")]
cx0, gap, r = 160, 335, 96
svg = ['<defs><marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="10" markerHeight="10" orient="auto"><path d="M1 1 L8 5 L1 9" fill="none" stroke="#0A0A0A" stroke-width="1.5"/></marker></defs>']
cy = r + 10
for k, (nm, d) in enumerate(PH):
    x = cx0 + k * gap
    if k < 4:
        dash = ' stroke-dasharray="5 6"' if k == 3 else ""
        svg.append(f'<line x1="{x+r+8}" y1="{cy}" x2="{x+gap-r-12}" y2="{cy}" stroke="#0A0A0A" stroke-width="1.4"{dash} marker-end="url(#ah)"/>')
    fill, col = ("#0A0A0A", "#FFFFFF") if k == 4 else ("#FFFFFF", "#0A0A0A")
    svg.append(f'<circle cx="{x}" cy="{cy}" r="{r}" fill="{fill}" stroke="#0A0A0A" stroke-width="1.6"/>')
    lines = nm.split("<br>")
    y0 = cy - (len(lines) - 1) * 15 + 14
    svg.append(f'<text x="{x}" y="{cy-36}" class="pwk" fill="{col}">0{k+1}</text>')
    for j, ln in enumerate(lines):
        svg.append(f'<text x="{x}" y="{y0 + j*30}" class="pnm" fill="{col}">{ln}</text>')
cols = "".join(f'<div class="mc5" style="left:{cx0 + k*gap - 140}px"><p>{d}</p></div>' for k, (nm, d) in enumerate(PH))
P(f'''<section class="page">
  {mark()}
  {kick("06", "Votre accompagnement")}
  {T("Un projet construit<br>avec vous.", style="position:absolute;left:120px;top:200px;width:900px")}
  <div class="meth" style="left:120px;top:440px"><svg width="1700" height="{2*r+20}" viewBox="0 0 1700 {2*r+20}">{"".join(svg)}</svg>{cols}</div>
  <span class="mlab" style="left:{120+cx0+4*gap-140}px;top:404px">Après la mise en ligne</span>
  {foot("Votre accompagnement")}
</section>''')

# 28 Calendrier
TASKS = [("Cadrage et organisation", 1, 2, 0), ("Design et validation des maquettes", 3, 4, 0),
         ("Développement du site vitrine", 5, 7, 1), ("Développement de la boutique", 5, 9, 1),
         ("Intégration du configurateur", 7, 10, 1), ("Traductions et référencement", 9, 11, 1),
         ("Tests et formation", 11, 11, 2), ("Mise en ligne", 12, 12, 2), ("Accompagnement marketing offert", 13, 15, 3)]
COLS = [f"S{i}" for i in range(1, 13)] + ["M1", "M2", "M3"]
gx, cw, GAPX = 740, 70, 24
colx = lambda i: gx + i * cw + (GAPX if i >= 12 else 0)
g = f'<div class="after" style="left:{colx(12)}px;width:{3*cw}px"></div><span class="afl" style="left:{colx(12)}px;width:{3*cw}px">Après la mise en ligne</span>'
for i, c in enumerate(COLS):
    g += f'<div class="wk3" style="left:{colx(i):.0f}px;width:{cw}px">{c}</div>'
for i in range(13):
    g += f'<div class="vl3" style="left:{gx + i*cw:.0f}px"></div>'
for k, (t, s, e, p) in enumerate(TASKS):
    y = 410 + k * 52
    g += f'<div class="tl3" style="top:{y-3}px">{t}</div>'
    g += f'<div class="br3 p{p}" style="top:{y}px;left:{colx(s-1) + 4:.0f}px;width:{(e-s+1)*cw - 8:.0f}px"></div>'
ym = 410 + len(TASKS) * 52 + 4
for w, lab in [(4, "Maquettes validées"), (12, "Mise en ligne"), (15, "Bilan à 3 mois")]:
    xx = colx(w - 1) + cw
    g += f'<div class="ml3" style="left:{xx - 11:.0f}px;top:{ym}px"></div><div class="mlt" style="left:{xx - 90:.0f}px;top:{ym+28}px">{lab}</div>'
P(f'''<section class="page">
  {mark()}
  {kick("06", "Votre accompagnement")}
  {T("Douze semaines pour<br>donner vie à votre projet.", size=64, style="position:absolute;left:120px;top:200px;width:900px")}
  <p class="lead3" style="position:absolute;left:1100px;top:214px;width:700px;font-size:20px">Le calendrier définitif sera fixé au démarrage, selon la disponibilité de vos contenus et des données de vos fournisseurs. Les trois mois d’accompagnement commencent à la mise en ligne.</p>
  {g}
  <div class="lg3 h" style="left:120px;top:{ym+4}px"><span><i class="p0"></i>Cadrer et concevoir</span><span><i class="p1"></i>Développer</span><span><i class="p2"></i>Tester et lancer</span><span><i class="p3"></i>Accompagner</span></div>
  {foot("Votre accompagnement")}
</section>''')

# =====================================================================================
# 29 Potentiel économique (hypothèses)
SEC["Votre investissement"] = len(pages) + 1
P(opener("07", "Votre investissement", "Votre<br>investissement.", "Ce que la plateforme peut représenter pour Bralina, ce que comprend le projet et son prix, poste par poste.", [("Le potentiel de votre investissement", 1), ("Ce que comprend votre projet", 2), ("Options et maintenance", 3), ("Prix et conditions", 4)]))
BASKET = 300
SCN = [(n, n * BASKET * 12) for n in (5, 10, 15, 20)]
assert [v for _, v in SCN] == [18000, 36000, 54000, 72000]
def chf(v): return f"{v:,}".replace(",", "’")
HMAX = 440
bars = "".join(f'''<div class="bc{" on" if n == 10 else ""}"><span class="bv">CHF {chf(v)}.–</span><i style="height:{v/72000*HMAX:.0f}px"></i>
  <span class="bl"><b>{n} commandes</b>par mois × CHF {BASKET}.–</span></div>''' for n, v in SCN)
P(f'''<section class="page">
  {mark()}
  {kick("07", "Votre investissement")}
  {T("Quel potentiel pour<br>votre investissement ?", size=62, style="position:absolute;left:120px;top:200px;width:800px")}
  <div class="body3 sm" style="left:120px;top:380px;width:680px">
    <p>L’intérêt de votre plateforme se mesure à ce qu’elle apporte à votre chiffre d’affaires et au temps qu’elle fait gagner à votre équipe.</p>
    <p>Prenons quelques scénarios, avec un panier moyen hypothétique de CHF 300.– par commande.</p>
  </div>
  <div class="hl29" style="left:120px;top:590px;width:700px"><span class="k">Scénario intermédiaire</span><span class="v">CHF 36’000.–</span>
    <span class="c">de chiffre d’affaires annuel supplémentaire, avec 10 commandes de plus par mois.</span>
    <span class="c2">À ajouter aux 300 heures par an qu’économiseraient 100 commandes mensuelles traitées en ligne (page {SIM_PG}).</span></div>
  <div class="bars29" style="left:940px;top:200px;width:860px;height:610px"><span class="kick" style="position:absolute;left:0;top:0">Chiffre d’affaires annuel supplémentaire</span>{bars}</div>
  <p class="disc" style="left:940px;top:905px;width:860px">Simulations indicatives. Les volumes de commandes, le panier moyen et les économies de temps sont des hypothèses à adapter aux données réelles de Bralina. Le chiffre d’affaires ne correspond pas au bénéfice.</p>
  {foot("Votre investissement")}
</section>''')

# 30 Détail de l'offre
COST = [("Cadrage et architecture", "Organisation du catalogue, parcours et règles commerciales", "750.–"),
        ("Direction artistique et expérience utilisateur", "Univers graphique et maquettes personnalisées", "1’800.–"),
        ("Création du site vitrine", "Atelier, techniques, réalisations et demande de devis", "1’500.–"),
        ("Développement de la boutique e-commerce PrestaShop", "Catalogue, paiements, comptes clients et administration", "4’500.–"),
        ("Intégration et adaptation du configurateur textile", "Logo, emplacement, aperçu et calcul du prix", "3’000.–"),
        ("Référencement et mesure des performances", "Pages optimisées pour Google et tableau de bord", "1’200.–"),
        ("Déploiement multilingue", "Français, allemand et anglais", "1’500.–")]
assert sum(int(m.replace("’", "").replace(".–", "")) for _, _, m in COST) == 14250
crows = "".join(f'<div class="cr3"><span class="n">0{k+1}</span><span><b>{a}</b><em>{b}</em></span><span class="a">{m}</span></div>' for k, (a, b, m) in enumerate(COST))
crows += '<div class="cr3 tt"><span></span><span><b>Investissement total</b></span><span class="a">14’250.–</span></div>'
INC = ["Tests et mise en production.", "Formation de votre équipe.", "Guide d’utilisation.",
       "Stratégie marketing de lancement offerte.", "Trois mois d’accompagnement marketing offerts."]
inc = "".join(f'<div>{ico("check", 20, "#FFFFFF", 1.8)}<span>{a}</span></div>' for a in INC)
P(f'''<section class="page">
  {mark()}
  {kick("07", "Votre investissement")}
  {T("Ce que comprend votre projet.", size=60, style="position:absolute;left:120px;top:200px;width:1100px")}
  <div class="cost3" style="left:120px;top:310px;width:1000px"><div class="ch3"><span>N°</span><span>Prestation</span><span>CHF</span></div>{crows}</div>
  <div class="panel3" style="left:1240px">
    <div class="tot"><span class="k">Investissement total</span><span class="v">CHF 14’250.–</span></div>
    <div class="inc" style="top:400px"><span class="k">Également compris</span>{inc}</div>
    <p class="pn30">Le configurateur repose sur l’intégration et l’adaptation d’une solution existante, dont la faisabilité sera confirmée avant la signature. Le catalogue initial comprend les collections choisies lors du cadrage, à partir des données fournisseurs exploitables.</p>
  </div>
  {foot("Votre investissement", right=800)}
</section>''')

# 31 Options et maintenance
EVO = [("Boutique dédiée aux clubs", "CHF 1’500.– · option", "Une boutique aux couleurs d’un club partenaire : chaque membre y commande et paie ses équipements, avec son nom et son numéro.",
        "Un modèle réutilisable pour vos prochains partenariats sportifs.", None),
       ("Connexion aux fournisseurs", "Sur devis · selon faisabilité", "Mise à jour automatique des produits, des tarifs et des disponibilités depuis les catalogues de vos fournisseurs, lorsque ceux-ci le permettent.", "Une étude technique précède toute offre.", None),
       ("Maintenance et assistance", "CHF 1’200.– par année", "", "", ["Mises à jour de PrestaShop et des modules.", "Correctifs de sécurité.", "Contrôle des sauvegardes.",
        "Surveillance du fonctionnement de la boutique.", "Assistance pour les questions d’utilisation et les anomalies.", "Hors nouveaux développements, facturés sur devis."])]
EVI = ["construire", "lien", "bouclier"]
def evo(k, t, pz, d, d2, lst):
    body = f'<p>{d}</p>' if d else ""
    body += f'<p class="d2">{d2}</p>' if d2 else ""
    if lst:
        body += '<div class="evl">' + "".join(f'<div>{ico("check", 18, "#0A0A0A", 1.8)}<span>{x}</span></div>' for x in lst) + "</div>"
    return f'<div class="ev"><div class="evh">{ico(EVI[k], 40, "#0A0A0A", 1.4)}<span class="gn">0{k+1}</span></div><b>{t}</b><span class="pz">{pz}</span>{body}</div>'
P(f'''<section class="page">
  {mark()}
  {kick("07", "Votre investissement")}
  {T("Options et maintenance.", size=64, style="position:absolute;left:120px;top:200px;width:1000px")}
  <p class="lead3" style="position:absolute;left:1100px;top:214px;width:700px;font-size:21px">Ces postes ne font pas partie du forfait de CHF 14’250.–. Vous pourrez les ajouter au lancement ou plus tard, selon vos besoins.</p>
  <div class="evs" style="top:380px">{"".join(evo(k, *e) for k, e in enumerate(EVO))}</div>
  {foot("Votre investissement")}
</section>''')

# 32 Conditions
P(f'''<section class="page ink">
  <div class="half-r" style="left:1300px;background-image:url(img/bralina-ecusson-detail.jpg)"></div>
  {mark(True)}
  {kick("07", "Votre investissement", dark=True)}
  {T("Votre investissement.", dark=True, size=44, style="position:absolute;left:120px;top:200px")}
  <div class="hero22"><span class="v">CHF 14’250.–</span><span class="c">Pour la réalisation de votre plateforme complète. Montant hors TVA.</span></div>
  <div class="facts3" style="left:120px;top:500px;width:1060px">
    <div><span class="v">50 %</span><b>À la commande</b><span class="c">CHF 7’125.–</span></div>
    <div><span class="v">50 %</span><b>À la mise en ligne</b><span class="c">CHF 7’125.–</span></div>
    <div><span class="v">12 semaines</span><b>Délai prévisionnel</b><span class="c">Dès le démarrage</span></div>
  </div>
  <span class="kick dk" style="left:120px;top:705px">Les prochaines étapes</span>
  <div class="next3" style="left:120px;top:735px;width:1060px">
    <div><span>01</span>Validation de la proposition commerciale.</div>
    <div><span>02</span>Atelier de cadrage et confirmation du configurateur.</div>
    <div><span>03</span>Démarrage de la réalisation de votre plateforme.</div>
  </div>
  <p class="fine" style="left:120px;top:905px;width:1060px">Non compris : hébergement, nom de domaine, frais de transaction, licences payantes éventuelles, production photographique et développements complémentaires. PrestaShop ne prélève aucune commission sur vos ventes ; les prestataires de paiement (carte, TWINT) appliquent leurs propres frais. Aucun travail supplémentaire n’est engagé sans votre accord.</p>
  {foot("Votre investissement", dark=True, right=740, num=True)}
</section>''')

# 33 Conclusion
P(f'''<section class="page ink">
  <div class="bleed" style="background-image:url(img/gen-aiguille.jpg);background-position:70% 50%"></div>
  <div class="veil33"></div>
  {mark(True)}
  {T("Votre savoir-faire a construit<br>la réputation de Bralina.", dark=True, size=64, style="position:absolute;left:120px;top:200px;width:1200px")}
  <p class="sub33">Donnons-lui les moyens d’aller plus loin.</p>
  <div class="body33" style="left:120px;top:440px;width:780px">
    <p>Samuel,</p>
    <p>Vous avez consacré des années à développer votre entreprise, à construire votre réseau et à gagner la confiance de vos clients.</p>
    <p>Votre prochaine étape consiste à rendre ce savoir-faire accessible à davantage d’entreprises, de clubs et de particuliers, dans toute la Suisse.</p>
    <p>Nous souhaitons vous permettre de recevoir de nouvelles commandes, de faciliter celles de vos partenaires actuels et de libérer du temps pour votre équipe. C’est dans cette perspective que nous avons conçu cette proposition.</p>
    <p><b>Un investissement dans la croissance de Bralina, dans son organisation et dans les prochaines années de son développement.</b></p>
  </div>
  <div class="end33">
    <div><img class="sig" src="img/signature-diego.svg"><div class="signame">Diego Penaloza Lopez<span>Fondateur, Contrast</span></div></div>
    <div class="ct"><span>+41 78 964 97 32</span><span>info@contrast-marketing.ch</span><span>contrast-marketing.ch</span></div>
  </div>
  {foot("Contrast × Bralina", dark=True, num=False)}
</section>''')

# ---------- assemblage ----------
TT = len(pages)
assert TT == 39, TT
toc = "".join(f'<div class="toc-r"><span class="n">0{i+2}</span><span class="tt">{s}</span><span class="p">{SEC[s]:02d}</span></div>' for i, s in enumerate(SECTIONS))
pages = [pg.replace("§TOC§", toc).replace("§PG§", f"{i+1:02d} / {TT}") for i, pg in enumerate(pages)]
CSS = "\n".join((HERE / f).read_text() for f in ("style.css", "v3.css", "v5.css", "v8.css", "v9.css"))
body = "\n".join(pages)
for ch in (":", ";", "?", "!", "%"):
    body = re.sub(r"(?<=[^\s>]) " + re.escape(ch), "\u202f" + ch, body)
body = body.replace("CHF ", "CHF\u00a0")
html = f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Contrast — Proposition commerciale · Bralina</title>
<style>{CSS}</style></head><body>{body}</body></html>'''
(HERE / "index.html").write_text(html)
print("ok", TT, "pages")
