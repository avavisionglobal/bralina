# Proposition Contrast × Bralina — v3 (15.12.2026)
# DA reprise des trois documents retenus par Diego : Tribal Worldwide (couverture photo plein cadre,
# titres gras à point de couleur, « Watch it rise », pages projet avec maquettes), R/West (« One Agency »,
# équipe, coûts) et la méthodologie en cercles. Photos : atelier Bralina (bralina.ch) + lot Higgsfield
# visuels-2026-12-15 (fiche-de-lot.md). Textes, logos, chiffres et maquettes composés ici, jamais générés.
# Usage : ./render.sh  →  index.html puis Proposition_Bralina_Apercu.pdf
import math, re, pathlib

HERE = pathlib.Path(__file__).parent
CLIENT = "Bralina"
# v4 (15.12.2026) : palette neutre noir/blanc/gris, aucune couleur d’accent (retour Diego : « pas d’orange »)

# ---------- icônes (viewBox 32, traits) ----------
IC = {
 "strategie": '<circle cx="16" cy="16" r="11"/><path d="M20.5 11.5 L17.6 17.6 L11.5 20.5 L14.4 14.4 Z"/>',
 "messages": '<rect x="5" y="7" width="22" height="15" rx="3"/><path d="M11 22 L9 27 L16 22"/><path d="M10 12.5 H22 M10 16.5 H18"/>',
 "visuels": '<rect x="5" y="8" width="22" height="16" rx="2"/><path d="M14 12.5 L20 16 L14 19.5 Z"/>',
 "web": '<rect x="4" y="7" width="24" height="18" rx="2"/><path d="M4 12 H28"/><path d="M7 9.5 H7.2 M9.6 9.5 H9.8 M12.2 9.5 H12.4"/>',
 "ecommerce": '<path d="M7 12 H25 L23.5 27 H8.5 Z"/><path d="M12 12 V10 A4 4 0 0 1 20 10 V12"/>',
 "google": '<circle cx="14" cy="14" r="7.5"/><path d="M19.5 19.5 L26.5 26.5"/>',
 "meta": '<circle cx="16" cy="16" r="10.5"/><circle cx="16" cy="16" r="6"/><circle cx="16" cy="16" r="1.6"/>',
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
 "plume": '<path d="M6 26 L16.5 15.5"/><path d="M9 23 C9 14 15 6.5 26 6 C25.5 17 18 23 9 23 Z"/>',
 "cle": '<circle cx="11" cy="16" r="5.5"/><path d="M16.5 16 H27 M22.5 16 V20.5 M26 16 V19"/>',
 "personne": '<circle cx="16" cy="11" r="5"/><path d="M6.5 27 C7.5 20.5 11.5 18 16 18 C20.5 18 24.5 20.5 25.5 27"/>',
 "globe": '<circle cx="16" cy="16" r="11"/><path d="M5 16 H27 M16 5 C12 9 12 23 16 27 C20 23 20 9 16 5"/>',
 "panier": '<path d="M4 7 H8 L11 21 H24 L27 11 H9.5"/><circle cx="12.5" cy="25.5" r="1.6"/><circle cx="22.5" cy="25.5" r="1.6"/>',
 "carte": '<rect x="4" y="8" width="24" height="16" rx="2.5"/><path d="M4 13 H28 M8 19.5 H13"/>',
 "boite": '<path d="M5 10 L16 5 L27 10 V22 L16 27 L5 22 Z"/><path d="M5 10 L16 15 L27 10 M16 15 V27"/>',
}

def icon(name, x, y, size, color="#fff", sw=1.6):
    s = size / 32
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.4f})" fill="none" stroke="{color}" '
            f'stroke-width="{sw/s:.2f}" stroke-linecap="round" stroke-linejoin="round">{IC[name]}</g>')

def ico(name, size=36, color="#0A0A0A", sw=1.6):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}">{icon(name, 0, 0, size, color, sw)}</svg>'

# ---------- éléments communs (Tribal : marque en haut à gauche, filet + section en bas à gauche) ----------
SECTIONS = ["Qui nous sommes", "Ce que nous avons compris", "Notre proposition", "Notre méthode", "Investissement"]
SEC = {}

def dot(t):
    """Point final des titres en cuivre (signature Tribal, version Contrast)."""
    return re.sub(r"\.(\s*)$", r'<span class="dot">.</span>\1', t)

def mark(dark=False, left=120):
    return f'<img class="mark" src="img/{"logo-white" if dark else "logo"}.svg" style="left:{left}px">'

def foot(section, dark=False, left=120, right=120, num=True):
    n = '<span class="pg">§PG§</span>' if num else ""
    return (f'<div class="ft{" dk" if dark else ""}" style="left:{left}px;right:{right}px">'
            f'<div><i></i><span>{section}</span></div>{n}</div>')

def T(text, dark=False, size=None, style=""):
    fs = f"font-size:{size}px;" if size else ""
    return f'<h2 class="t{" dk" if dark else ""}" style="{fs}{style}">{dot(text)}</h2>'

pages = []
P = pages.append

# =====================================================================================
# 01 Couverture (Tribal « VIA Outlets » : photo plein cadre, titre gras, point de couleur)
P(f'''<section class="page ink">
  <div class="bleed" style="background-image:url(img/gen-machine.jpg);background-position:60% 50%"></div>
  <div class="veil-l"></div>
  {mark(True)}
  <h1 class="cover-t">{dot("Bralina.")}</h1>
  <p class="cover-s">Votre atelier, ouvert en ligne.</p>
  <div class="cover-meta">
    <div><span>Proposition commerciale</span><b>RE-[N°]</b></div>
    <div><span>Préparée pour</span><b>Samuel Braz, Bralina Sàrl</b></div>
    <div><span>Date</span><b>[JJ.MM.2026]</b></div>
  </div>
  {foot("Contrast × Bralina", dark=True, num=False)}
</section>''')

# 02 Lettre (Tribal p. 2)
P(f'''<section class="page">
  {mark()}
  {T("Bonjour Samuel.", style="position:absolute;left:120px;top:220px;width:700px")}
  <div class="letter" style="left:120px;top:400px;width:620px">
    <p>Vous nous avez décrit ce que vous attendez : un site où vos clients choisissent leurs vêtements, placent leur logo et commandent eux-mêmes, sans passer par un devis.</p>
    <p>Le savoir-faire est déjà là. Il manque une vitrine qui vend pendant que vous brodez.</p>
  </div>
  <div class="letter" style="left:880px;top:400px;width:620px">
    <p>Ce document reprend ce que nous avons compris, la solution que nous proposons et son budget. Une seule plateforme, qui vous appartient.</p>
    <p>Vous avez un seul interlocuteur, du premier atelier à la mise en ligne.</p>
    <img class="sig" src="img/signature-diego.svg">
    <div class="signame">Diego Penaloza Lopez<span>Fondateur, Contrast</span></div>
  </div>
  {foot("Lettre")}
</section>''')

# 03 Sommaire (R/West p. 2)
toc = "".join(f'<div class="toc-r"><span class="n">0{i+1}</span><span class="tt">{s}</span><span class="p">§SEC:{s}§</span></div>' for i, s in enumerate(SECTIONS))
P(f'''<section class="page">
  {mark()}
  {T("Au sommaire.", style="position:absolute;left:120px;top:220px")}
  <div class="toc3" style="left:880px;top:220px;width:920px">{toc}</div>
  {foot("Sommaire")}
</section>''')

# =====================================================================================
def divider(title, sub, img=None, pos="50% 50%"):
    bg = (f'<div class="bleed" style="background-image:url(img/{img});background-position:{pos}"></div><div class="veil-l"></div>'
          if img else "")
    return f'''<section class="page ink">
  {bg}{mark(True)}
  <div class="divb"><h2 class="hdiv3">{dot(title)}</h2>
  <p class="divsub">{sub}</p></div>
  {foot(title.rstrip("."), dark=True)}
</section>'''

# 04 Qui nous sommes (Tribal « About us. »)
SEC["Qui nous sommes"] = len(pages) + 1
P(divider("Qui nous sommes.", "Une agence marketing à Neuchâtel. Quatre pôles, une même équipe.", "kuia-plateau.jpg", "50% 55%"))

# 05 Une agence, quatre pôles (R/West « One Agency, Multiple Disciplines »)
NODES = [("Messages", "messages"), ("Visuels et vidéo", "visuels"), ("Sites web", "web"), ("Boutiques en ligne", "ecommerce"),
         ("Référencement", "seo"), ("Google Ads", "google"), ("Meta Ads", "meta"), ("Suivi des demandes", "suivi"),
         ("Mesure", "mesure"), ("Automatisations", "auto")]
def network(W=968, H=1016, cx=484, cy=500, R=320, nr=46):
    n = len(NODES); pts = []
    for i in range(n):
        a = math.radians(-90 + i * 360 / n); pts.append((cx + R * math.cos(a), cy + R * math.sin(a)))
    o = [f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="rgba(255,255,255,.14)"/>']
    for i in range(n):
        for st in (1, 3):
            (x1, y1), (x2, y2) = pts[i], pts[(i + st) % n]
            o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="rgba(255,255,255,.10)"/>')
        x, y = pts[i]
        o.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="rgba(255,255,255,.14)"/>')
    for i, (x, y) in enumerate(pts):
        lab, ic = NODES[i]
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{nr}" fill="#24272C" stroke="rgba(255,255,255,.45)" stroke-width="1.2"/>')
        o.append(icon(ic, x - 18, y - 18, 36, "#FFFFFF", 1.6))
        ty = y + nr + 28 if y >= cy - 5 else y - nr - 16
        o.append(f'<text x="{x:.1f}" y="{ty:.1f}" class="nl">{lab.upper()}</text>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="92" fill="#FFFFFF"/>')
    o.append(f'<text x="{cx}" y="{cy-4}" class="nc">Votre</text><text x="{cx}" y="{cy+26}" class="nc">projet</text>')
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" class="net3">' + "".join(o) + "</svg>"
P(f'''<section class="page">
  {mark()}
  {T("Une agence.<br>Quatre pôles.", style="position:absolute;left:120px;top:220px;width:700px")}
  <div class="body3" style="left:120px;top:480px;width:620px">
    <p>Création, web, acquisition et pilotage sous un même toit. Nous travaillons ensemble, du développement à la publicité, sur les mêmes chiffres.</p>
    <p>Chaque mission mobilise seulement les pôles utiles à votre objectif.</p>
  </div>
  <div class="slate" style="left:920px">{network()}</div>
  {foot("Qui nous sommes", right=1120)}
</section>''')

# 06 Ce que nous faisons bien (Tribal « Watch it rise »)
FORCES = [("personne", "Un seul interlocuteur", "Stratégie, design, développement et annonces dans la même équipe."),
          ("construire", "L’outil d’abord", "Nous équipons l’entreprise avant de dépenser en publicité."),
          ("mesure", "Des décisions chiffrées", "Chaque semaine, les chiffres décident de la suite."),
          ("cle", "Vous restez propriétaire", "Le site, les données et les accès sont à vous.")]
forces = "".join(f'<div class="fz">{ico(i, 30)}<div><b>{t}</b><span>{d}</span></div></div>' for i, t, d in FORCES)
NUMS = [("+30", "entreprises accompagnées en Suisse romande."), ("1,2 M", "de francs de publicité pilotés pour nos clients."),
        ("×3,2", "de ventes par franc investi en publicité, en médiane.")]
nums = "".join(f'<div class="bn"><span class="v">{a}</span><span class="c">{b}</span></div>' for a, b in NUMS)
P(f'''<section class="page">
  {mark()}
  {T("Ce que nous faisons bien.", style="position:absolute;left:120px;top:220px;width:660px")}
  <div class="forces3" style="left:120px;top:470px;width:640px">{forces}</div>
  <div class="panel3" style="left:920px"><div class="bns">{nums}</div>
    <p class="src">Chiffres cumulés au 7 août 2026.</p></div>
  {foot("Qui nous sommes", right=1120)}
</section>''')

# 07 Équipe (R/West « Meet our team »)
TEAM = [("diego", "Diego Penaloza Lopez", "Stratégie et acquisition", "Votre interlocuteur, du cadrage à la mise en ligne.", True),
        ("nadia", "Nadia Strica", "Direction artistique", "Elle dessine l’univers du site et les maquettes.", False),
        ("adrien", "Adrien Buchs", "Développement", "Il construit la boutique et le configurateur.", False)]
team = "".join(f'''<div class="pp"><div class="ph3" style="background-image:url(img/{img}.jpg)">{'<span class="tag3">Votre interlocuteur</span>' if lead else ''}</div>
  <b>{n}</b><span class="role">{r}</span><span class="d">{d}</span></div>''' for img, n, r, d, lead in TEAM)
P(f'''<section class="page">
  {mark()}
  {T("Une petite équipe.<br>Qui vous répond.", style="position:absolute;left:120px;top:220px;width:640px")}
  <div class="team3">{team}</div>
  {foot("Qui nous sommes")}
</section>''')

# 08 Pour Bralina (Tribal « For this project we will utilise »)
EL = [("Cr", "Création", [("Messages", "messages"), ("Visuels et vidéo", "visuels")], False),
      ("We", "Web", [("Site vitrine", "web"), ("Boutique en ligne", "ecommerce"), ("Configurateur", "construire")], True),
      ("Ac", "Acquisition", [("Référencement", "seo"), ("Fiche Google", "google"), ("Trois langues", "globe")], True),
      ("Pi", "Pilotage", [("Suivi des commandes", "suivi"), ("Mesure", "mesure")], False)]
def tile(sym, name, svc, on):
    lis = "".join(f'<li>{ico(i, 22, "#0A0A0A" if on else "#FFFFFF", 1.5)}<span>{l}</span></li>' for l, i in svc)
    return f'<div class="el3{"" if on else " off"}"><span class="sym">{sym}</span><b>{name}</b><ul>{lis}</ul></div>'
tiles = "".join(tile(*e) for e in EL)
P(f'''<section class="page ink">
  {mark(True)}
  <h2 class="hsel3">Pour Bralina, nous mobilisons le <u>Web</u> et l’<u>Acquisition</u><span class="dot">.</span></h2>
  <p class="divsub" style="position:absolute;left:120px;top:760px;width:720px;margin:0">Création et Pilotage restent disponibles plus tard, si vous le souhaitez.</p>
  <div class="els3">{tiles}</div>
  {foot("Qui nous sommes", dark=True)}
</section>''')

# =====================================================================================
# 09 Ce que nous avons compris (Tribal « Wren Kitchens. » : intercalaire photo)
SEC["Ce que nous avons compris"] = len(pages) + 1
P(divider("Ce que nous avons compris.", "Un atelier qui sait tout faire. Un site qui ne vend pas encore.", "gen-fils.jpg", "70% 50%"))

# 10 Votre atelier (Tribal « IA/Wireframes » : texte à gauche, photo à droite)
CONSTAT = [("Ce qui fonctionne", "Un atelier 100 % Swiss Made : broderie, impression, fanions, écussons. Des clubs, des entreprises et des artisans fidèles."),
           ("Ce qui bloque", "Chaque commande passe par un appel, un devis, l’envoi du logo et des allers-retours. Le site n’existe qu’en français."),
           ("Ce que nous en retenons", "Il manque l’outil, pas le savoir-faire : vos clients doivent pouvoir commander seuls.")]
cst = "".join(f'<div class="cs"><span class="k">{a}</span><p>{b}</p></div>' for a, b in CONSTAT)
P(f'''<section class="page">
  {mark()}
  {T("Le savoir-faire est là.", style="position:absolute;left:120px;top:220px;width:860px")}
  <div class="cs3" style="left:120px;top:420px;width:820px">{cst}</div>
  <div class="half-r" style="left:1100px;background-image:url(img/gen-mains.jpg);background-position:50% 40%"></div>
  {foot("Ce que nous avons compris", right=940)}
</section>''')

# 11 Trois objectifs
GOALS = [("panier", "Vendre en ligne, sans devis", "Le client choisit l’article, la couleur, les tailles et paie en ligne. Le prix baisse avec la quantité.", "Commandes en ligne par mois"),
         ("cible", "Laisser le client personnaliser", "Il place son logo, voit son prix et valide l’aperçu. La commande arrive complète à l’atelier.", "Devis traités à la main"),
         ("globe", "Ouvrir de nouveaux marchés", "La Suisse alémanique commande dans sa langue. Chaque club peut avoir sa boutique.", "Commandes en allemand")]
goals = "".join(f'''<div class="g3"><div class="gi">{ico(i, 44, "#0A0A0A", 1.5)}</div><span class="gn">0{k+1}</span><b>{t}</b><p>{d}</p>
  <div class="kp"><span>Indicateur suivi</span>{kp}</div></div>''' for k, (i, t, d, kp) in enumerate(GOALS))
P(f'''<section class="page">
  {mark()}
  {T("Trois objectifs.", style="position:absolute;left:120px;top:220px")}
  <div class="goals3">{goals}</div>
  {foot("Ce que nous avons compris")}
</section>''')

# =====================================================================================
# 12 Notre proposition (intercalaire photo)
SEC["Notre proposition"] = len(pages) + 1
P(divider("Notre proposition.", "Un seul site pour présenter, vendre et personnaliser.", "gen-aiguille.jpg", "70% 50%"))

# --- maquettes du futur site (composées en HTML, maquettes indicatives) ---
def browser(left, top, w, h, inner, url="bralina.ch"):
    return (f'<div class="brw" style="left:{left}px;top:{top}px;width:{w}px;height:{h}px">'
            f'<div class="bb"><i></i><i></i><i></i><span class="url">{url}</span></div><div class="bc">{inner}</div></div>')

SITE_NAV = ('<div class="sn"><b class="lg">BRALINA</b><span>Boutique</span><span>Personnaliser</span><span>Clubs</span>'
            '<span>Entreprises</span><span>L’atelier</span><em>FR · DE · EN</em>' + ico("panier", 22, "#0A0A0A", 1.6) + '</div>')
CARDS = [("bralina-ecussons.jpg", "Clubs de sport"), ("bralina-beg.jpg", "Entreprises"),
         ("bralina-pompiers.jpg", "Sociétés et amicales"), ("bralina-servette.jpg", "Fanions et écussons")]
home = (SITE_NAV +
        '<div class="sh"><div class="sht"><span class="ey">Broderie · Impression · Swiss Made</span>'
        '<h3>Vos couleurs, brodées en Suisse.</h3><p>Choisissez l’article, placez votre logo, voyez votre prix. Nous produisons à l’atelier.</p>'
        '<div class="btns"><span class="b1">Personnaliser un article</span><span class="b2">Boutique de club</span></div></div>'
        '<div class="shi" style="background-image:url(img/gen-club.jpg)"></div></div>'
        '<div class="scards">' + "".join(f'<div><i style="background-image:url(img/{im})"></i><span>{t}</span></div>' for im, t in CARDS) + '</div>')
phone = ('<div class="phn"><div class="pc"><div class="pt"><b class="lg">BRALINA</b>' + ico("panier", 18, "#0A0A0A", 1.6) + '</div>'
         '<i class="pim" style="background-image:url(img/bralina-pompiers.jpg)"></i>'
         '<div class="pb"><span class="ey">T-shirt · coton bio</span><b>T-shirt brodé</b>'
         '<div class="sw"><i style="background:#C8102E"></i><i style="background:#1F2A44"></i><i style="background:#0A0A0A"></i><i style="background:#F2F2F2"></i></div>'
         '<div class="tiers"><span>1–9</span><span class="on">10–24</span><span>25+</span></div>'
         '<span class="b1">Personnaliser</span></div></div></div>')

FCT = [("web", "Présenter", "Savoir-faire, clientèles, réalisations."), ("ecommerce", "Vendre", "Prix dégressifs, carte, TWINT, facture."),
       ("construire", "Personnaliser", "Logo placé, prix en direct, aperçu validé.")]
fct = "".join(f'<div class="fc">{ico(i, 30)}<div><b>{t}</b><span>{d}</span></div></div>' for i, t, d in FCT)
# 13 Le site (Tribal « Helping VIA Outlets… » : texte à gauche, maquette qui déborde à droite)
P(f'''<section class="page">
  {mark()}
  {T("Un seul site.<br>Trois fonctions.", style="position:absolute;left:120px;top:220px;width:640px")}
  <div class="fcs" style="left:120px;top:470px;width:560px">{fct}</div>
  <p class="note3" style="left:120px;top:840px;width:560px">Une boutique PrestaShop qui vous appartient : pas d’abonnement de plateforme, pas de commission sur vos ventes.</p>
  {browser(820, 170, 1240, 760, home)}
  <div style="position:absolute;left:740px;top:520px">{phone}</div>
  <span class="mq" style="left:820px;top:950px">Maquette indicative</span>
  {foot("Notre proposition", right=1200)}
</section>''')

# 14 Parcours client (photo de commande prête à droite)
PATH = [("google", "Il vous trouve", "Sur Google, en français, en allemand ou en anglais."),
        ("ecommerce", "Il choisit", "Article, couleur, tailles et quantité."),
        ("construire", "Il personnalise", "Il dépose son logo et voit son prix."),
        ("carte", "Il valide et paie", "Carte, TWINT ou facture."),
        ("boite", "Vous produisez", "Tailles, fichier du logo et aperçu validé arrivent ensemble.")]
path = "".join(f'<div class="st"><span class="sn3">0{k+1}</span>{ico(i, 30)}<div><b>{t}</b><span>{d}</span></div></div>' for k, (i, t, d) in enumerate(PATH))
P(f'''<section class="page">
  {mark()}
  {T("Votre client fait tout.<br>Vous recevez la commande.", style="position:absolute;left:120px;top:220px;width:900px", size=64)}
  <div class="steps3" style="left:120px;top:450px;width:820px">{path}</div>
  <div class="half-r" style="left:1060px;background-image:url(img/gen-commande.jpg);background-position:62% 50%"></div>
  {foot("Notre proposition", right=980)}
</section>''')

# 15 Configurateur (maquette sur fond noir)
POLO = ('<svg viewBox="0 0 400 420" class="polo"><defs><clipPath id="cr"><circle cx="262" cy="190" r="30"/></clipPath></defs>'
        '<path d="M70 92 L150 48 Q200 78 250 48 L330 92 L392 176 L334 208 L322 170 L322 404 L78 404 L78 170 L66 208 L8 176 Z" fill="#1F2A44"/>'
        '<path d="M150 48 L200 108 L250 48" fill="none" stroke="#2E3B5C" stroke-width="10"/><path d="M200 108 V176" stroke="#2E3B5C" stroke-width="3"/>'
        '<circle cx="200" cy="130" r="4" fill="#3A4A70"/><circle cx="200" cy="156" r="4" fill="#3A4A70"/>'
        '<rect x="222" y="150" width="80" height="80" fill="none" stroke="#FFFFFF" stroke-width="1.6" stroke-dasharray="5 5"/>'
        '<image href="img/bralina-ecussons.jpg" x="222" y="150" width="80" height="80" preserveAspectRatio="xMidYMid slice" clip-path="url(#cr)"/></svg>')
cfg = (SITE_NAV + '<div class="cf"><div class="cfl">' + POLO + '<div class="hint">Poitrine gauche · 8 × 8 cm</div></div><div class="cfr">'
       '<span class="ey">Polo piqué · Marine</span><b class="pn">Polo brodé à votre logo</b>'
       '<div class="row"><span class="lab">Technique</span><span class="chip on">Broderie</span><span class="chip">Impression</span></div>'
       '<div class="row"><span class="lab">Emplacement</span><span class="chip on">Poitrine</span><span class="chip">Dos</span><span class="chip">Manche</span></div>'
       '<div class="row"><span class="lab">Tailles</span><span class="sz">S<b>2</b></span><span class="sz">M<b>6</b></span><span class="sz">L<b>8</b></span><span class="sz">XL<b>4</b></span></div>'
       '<div class="row"><span class="lab">Prix</span><div class="tiers"><span>1–9</span><span class="on">10–24</span><span>25+</span></div></div>'
       '<span class="b1">Valider l’aperçu</span></div></div>')
FEATS = [("cible", "Placement", "Zones définies par article."), ("prix", "Prix en direct", "Selon technique et quantité."),
         ("oeil", "Aperçu validé", "Moins d’allers-retours."), ("fichier", "Prêt pour l’atelier", "Le logo joint à la commande.")]
feats = "".join(f'<div class="ftc">{ico(i, 30, "#FFFFFF", 1.5)}<b>{t}</b><span>{d}</span></div>' for i, t, d in FEATS)
P(f'''<section class="page ink">
  {mark(True)}
  {T("Le logo sur le vêtement.<br>Le prix tout de suite.", dark=True, size=64, style="position:absolute;left:120px;top:220px;width:760px")}
  <div class="ftcs" style="left:120px;top:520px;width:640px">{feats}</div>
  {browser(860, 170, 1180, 740, cfg, "bralina.ch/personnaliser")}
  <span class="mq dk" style="left:860px;top:930px">Maquette indicative</span>
  {foot("Notre proposition", dark=True, right=1200)}
</section>''')

# 16 Option boutique de club (photo à gauche, texte à droite)
P(f'''<section class="page">
  <div class="half-l" style="width:900px;background-image:url(img/gen-club.jpg);background-position:62% 50%"></div>
  {mark(left=1000)}
  <span class="pill" style="position:absolute;left:1000px;top:200px">En option</span>
  {T("Une boutique<br>pour chaque club.", style="position:absolute;left:1000px;top:260px;width:800px")}
  <div class="body3" style="left:1000px;top:500px;width:700px">
    <p>Une page dédiée au club, publique ou protégée par un code. Les membres commandent eux-mêmes, avec leur nom et leur numéro.</p>
    <p>Le modèle se réutilise pour chaque nouveau club.</p>
  </div>
  <div class="price3" style="left:1000px;top:760px"><span class="v">CHF 1’500.–</span><span class="c">en plus du site, une fois</span></div>
  {foot("Notre proposition", left=1000)}
</section>''')

# =====================================================================================
# 17 Méthode (3e document : phases en cercles, boucle d’itération)
SEC["Notre méthode"] = len(pages) + 1
PH = [("Cadrer", "S1–S2", ["Atelier de cadrage", "Règles de prix", "Choix des collections"], "Vos catalogues et votre grille de prix."),
      ("Dessiner", "S3–S4", ["Direction artistique", "Maquettes ordinateur et mobile", "Deux séries de retours"], "Vos retours."),
      ("Construire", "S5–S10", ["Site et boutique", "Configurateur", "Traductions et référencement"], "Photos et relecture des textes."),
      ("Lancer", "S11–S12", ["Tests de commande", "Mise en ligne", "Formation"], "Une commande test.")]
cx0, gap, r = 230, 440, 108
svg = [f'<rect x="{cx0+gap-r-46}" y="40" width="{gap+2*r+92}" height="{2*r+120}" rx="{r+60}" fill="#EFEFEC" stroke="#BDBDBD" stroke-dasharray="6 7"/>',
       '<defs><marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="10" markerHeight="10" orient="auto"><path d="M1 1 L8 5 L1 9" fill="none" stroke="#0A0A0A" stroke-width="1.5"/></marker></defs>']
cy = 40 + r + 60
for k, (nm, wk, dl, you) in enumerate(PH):
    x = cx0 + k * gap
    if k < 3:
        svg.append(f'<line x1="{x+r+8}" y1="{cy}" x2="{x+gap-r-12}" y2="{cy}" stroke="#0A0A0A" stroke-width="1.4" marker-end="url(#ah)"/>')
    fill = "#0A0A0A" if k == 3 else "#FFFFFF"
    col = "#FFFFFF" if k == 3 else "#0A0A0A"
    svg.append(f'<circle cx="{x}" cy="{cy}" r="{r}" fill="{fill}" stroke="#0A0A0A" stroke-width="1.6"/>')
    svg.append(f'<text x="{x}" y="{cy-2}" class="pnm" fill="{col}">{nm}</text><text x="{x}" y="{cy+30}" class="pwk" fill="{col}">{wk}</text>')
mx = cx0 + gap * 1.5
svg.append(f'<path d="M{cx0+gap+40} {40+22} Q{mx} {40-34} {cx0+2*gap-40} {40+22}" fill="none" stroke="#0A0A0A" stroke-width="1.4" marker-end="url(#ah)"/>')
svg.append(f'<path d="M{cx0+2*gap-40} {cy+r+38} Q{mx} {cy+r+96} {cx0+gap+40} {cy+r+38}" fill="none" stroke="#0A0A0A" stroke-width="1.4" marker-end="url(#ah)"/>')
svg.append(f'<text x="{mx}" y="{40-30}" class="loopl">Validé avec vous à chaque étape</text>')
cols = "".join(f'''<div class="mc" style="left:{cx0 + k*gap - 170}px"><ul>{"".join(f"<li>{d}</li>" for d in dl)}</ul><p><b>De votre côté :</b> {you}</p></div>''' for k, (nm, wk, dl, you) in enumerate(PH))
P(f'''<section class="page">
  {mark()}
  {T("Notre méthode.", style="position:absolute;left:120px;top:200px")}
  <p class="lead3" style="position:absolute;left:880px;top:214px;width:880px">Quatre étapes, douze semaines. Rien ne passe à l’étape suivante sans votre accord.</p>
  <div class="meth" style="left:110px;top:340px"><svg width="1700" height="{2*r+180}" viewBox="0 -10 1700 {2*r+180}">{"".join(svg)}</svg>{cols}</div>
  {foot("Notre méthode")}
</section>''')

# 18 Calendrier
TASKS = [("Atelier de cadrage et règles de prix", 1, 2, 0), ("Direction artistique et maquettes", 3, 4, 0),
         ("Site vitrine et boutique", 5, 8, 1), ("Configurateur", 7, 10, 1), ("Traductions et référencement", 8, 10, 1),
         ("Tests en préproduction", 10, 11, 2), ("Mise en ligne et formation", 12, 12, 2)]
MILES = [(2, "Cadrage validé"), (4, "Maquettes validées"), (10, "Préproduction"), (12, "Mise en ligne")]
WEEKS = 12; gx, gw = 700, 1100; cw = gw / WEEKS
g = "".join(f'<div class="wk3" style="left:{gx + i*cw:.0f}px;width:{cw:.0f}px">S{i+1}</div>' for i in range(WEEKS))
g += "".join(f'<div class="vl3" style="left:{gx + i*cw:.0f}px"></div>' for i in range(WEEKS + 1))
for k, (t, s, e, p) in enumerate(TASKS):
    y = 420 + k * 64
    g += f'<div class="tl3" style="top:{y-4}px">{t}</div>'
    g += f'<div class="br3 p{p}" style="top:{y}px;left:{gx + (s-1)*cw + 4:.0f}px;width:{(e-s+1)*cw - 8:.0f}px"></div>'
ym = 420 + len(TASKS) * 64 + 10
for w, lab in MILES:
    g += f'<div class="ml3" style="left:{gx + w*cw - 11:.0f}px;top:{ym}px"></div><div class="mlt" style="left:{gx + w*cw - 90:.0f}px;top:{ym+34}px">{lab}</div>'
P(f'''<section class="page">
  {mark()}
  {T("Douze semaines.", style="position:absolute;left:120px;top:200px")}
  <p class="lead3" style="position:absolute;left:880px;top:214px;width:880px">De l’atelier de cadrage à la mise en ligne. Le calendrier démarre à la validation de l’offre.</p>
  {g}
  <div class="lg3" style="left:120px;top:{ym+4}px"><span><i class="p0"></i>Cadrer et dessiner</span><span><i class="p1"></i>Construire</span><span><i class="p2"></i>Lancer</span></div>
  {foot("Notre méthode")}
</section>''')

# 19 Référence (à choisir) — Tribal « case study »
P(f'''<section class="page ink">
  {mark(True)}
  <div class="divb" style="bottom:auto;top:380px"><span class="pill dk">Une référence</span><h2 class="hdiv3" style="margin-top:34px">[Projet client]<span class="dot">.</span></h2>
  <p class="divsub">[Le besoin du client, en une phrase.]</p></div>
  <div class="todo3">À compléter : le projet à présenter (portail FC Colombier, Aventori ou autre), ce que nous avons livré, le résultat, une capture ordinateur et mobile.</div>
  {foot("Notre méthode", dark=True)}
</section>''')

# =====================================================================================
# 20 Investissement (R/West « Estimated costs » + panneau noir Tribal)
SEC["Investissement"] = len(pages) + 1
COST = [("Cadrage et structure", "Atelier, arborescence, règles de prix", "500.–"),
        ("Design et maquettes", "Direction artistique, ordinateur et mobile", "1’500.–"),
        ("Site vitrine", "Savoir-faire, clientèles, réalisations, demande de devis", "1’500.–"),
        ("Boutique en ligne", "Catalogue, prix dégressifs, paiement, comptes clients", "4’500.–"),
        ("Configurateur", "Logo sur le produit, prix en direct, aperçu validé", "1’500.–"),
        ("Référencement et mesure", "Redirections, recherches locales, fiche Google", "1’000.–"),
        ("Langues", "Site, boutique et e-mails en allemand et en anglais", "1’000.–")]
rows = "".join(f'<div class="cr3"><span class="n">0{k+1}</span><span><b>{a}</b><em>{b}</em></span><span class="a">{m}</span></div>' for k, (a, b, m) in enumerate(COST))
P(f'''<section class="page">
  {mark()}
  {T("L’investissement.", style="position:absolute;left:120px;top:200px")}
  <div class="cost3" style="left:120px;top:360px;width:1000px"><div class="ch3"><span></span><span>Poste</span><span>CHF</span></div>{rows}</div>
  <div class="panel3" style="left:1240px;width:680px">
    <div class="tot"><span class="k">Total, prix fixe</span><span class="v">CHF 11’500.–</span><span class="c">Mise en ligne et formation comprises. Exonéré de TVA.</span></div>
    <div class="ex"><div><b>Boutique de club</b><span>En option</span><em>CHF 1’500.–</em></div>
      <div><b>Support et sécurité</b><span>Offert la première année</span><em>CHF 300.– / an</em></div></div>
  </div>
  {foot("Investissement", right=800)}
</section>''')

# 21 Conditions et prochaine étape
P(f'''<section class="page ink">
  <div class="half-r" style="left:1240px;background-image:url(img/bralina-ecusson-detail.jpg)"></div>
  {mark(True)}
  {T("Prochaine étape.", dark=True, style="position:absolute;left:120px;top:200px")}
  <div class="facts3" style="left:120px;top:380px;width:1000px">
    <div><span class="v">50 / 50</span><span class="c">CHF 5’750.– à la commande, CHF 5’750.– à la mise en ligne.</span></div>
    <div><span class="v">12</span><span class="c">semaines de réalisation.</span></div>
    <div><span class="v">CHF 300</span><span class="c">par an de support, dès la deuxième année.</span></div>
  </div>
  <div class="next3" style="left:120px;top:640px;width:1000px">
    <div><span>01</span>Vous validez l’offre.</div>
    <div><span>02</span>Nous fixons l’atelier de cadrage.</div>
    <div><span>03</span>Votre boutique est en ligne douze semaines plus tard.</div>
  </div>
  <p class="fine" style="left:120px;top:880px;width:1000px">Non compris : hébergement et nom de domaine, facturés à votre nom ; frais du prestataire de paiement (environ 2.9 % et CHF 0.30 par transaction par carte) ; modules payants éventuels ; photographie. Aucun travail supplémentaire sans votre accord écrit. Offre valable jusqu’au [JJ.MM.2027].</p>
  {foot("Investissement", dark=True, right=800)}
</section>''')

# 22 Merci (Tribal « Thank you. »)
P(f'''<section class="page ink">
  {mark(True)}
  <div class="divb" style="bottom:auto;top:300px"><h2 class="hdiv3">Merci<span class="dot">.</span></h2>
  <p class="divsub">Parlons-en de vive voix.</p></div>
  <div class="end3">
    <div class="who3"><img src="img/diego.jpg"><div><span class="k">Votre interlocuteur</span><b>Diego Penaloza Lopez</b><span>Fondateur, Contrast</span></div></div>
    <div><span class="k">Contact</span><b>+41 78 964 97 32</b><span>info@contrast-marketing.ch</span></div>
    <div><span class="k">Adresse</span><b>Rue de l’Hôpital 8a</b><span>2024 La Grande-Béroche</span></div>
    <div><span class="k">Web</span><b>contrast-marketing.ch</b></div>
  </div>
  {foot("Proposition RE-[N°] · Bralina Sàrl · Document confidentiel", dark=True, num=False)}
</section>''')

# ---------- assemblage ----------
TT = len(pages)
pages = [pg.replace("§PG§", f"{i+1:02d} / {TT}") for i, pg in enumerate(pages)]
pages = [re.sub(r"§SEC:([^§]+)§", lambda m: f"{SEC[m.group(1)]:02d}", pg) for pg in pages]
CSS = (HERE / "style.css").read_text() + "\n" + (HERE / "v3.css").read_text()
body = "\n".join(pages)
for ch in (":", ";", "?", "!", "%"):
    body = re.sub(r"(?<=[^\s>]) " + re.escape(ch), " " + ch, body)
body = body.replace("CHF ", "CHF ")
html = f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Contrast — Proposition commerciale · Bralina</title>
<style>{CSS}</style></head><body>{body}</body></html>'''
(HERE / "index.html").write_text(html)
print("ok", TT, "pages")
