# Proposition Contrast × Bralina — générée à partir du gabarit d'offre Contrast
# (~/brandiamemory/CONTRAST/SOURCES-DESIGN/gabarit-offre/pdf-v1, 14.12.2026).
# Usage : ./render.sh  →  index.html puis Proposition_Bralina_Apercu.pdf
import re, pathlib

HERE = pathlib.Path(__file__).parent
CLIENT = "Bralina"
TOTAL = "§TT§"  # calculé à la fin

# ---------- icônes (reprises du gabarit, viewBox 32) ----------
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
 "check": '<rect x="4.5" y="4.5" width="23" height="23" rx="2"/><path d="M10 16.5 L14 20.5 L22 12"/>',
 "fleche": '<path d="M9 23 L23 9"/><path d="M12 9 H23 V20"/>',
 "cible": '<circle cx="16" cy="16" r="11"/><circle cx="16" cy="16" r="5"/><path d="M16 3 V8 M16 24 V29 M3 16 H8 M24 16 H29"/>',
 "prix": '<path d="M5 16.5 L15.5 6 H26 V16.5 L15.5 27 Z"/><circle cx="21" cy="11" r="1.6"/>',
 "oeil": '<path d="M3.5 16 C8 8.5 24 8.5 28.5 16 C24 23.5 8 23.5 3.5 16 Z"/><circle cx="16" cy="16" r="4"/>',
 "meta": '<circle cx="16" cy="16" r="10.5"/><circle cx="16" cy="16" r="6"/><circle cx="16" cy="16" r="1.6"/>',
 "strategie": '<circle cx="16" cy="16" r="11"/><path d="M20.5 11.5 L17.6 17.6 L11.5 20.5 L14.4 14.4 Z"/>',
 "plume": '<path d="M6 26 L16.5 15.5"/><path d="M9 23 C9 14 15 6.5 26 6 C25.5 17 18 23 9 23 Z"/>',
 "cle": '<circle cx="11" cy="16" r="5.5"/><path d="M16.5 16 H27 M22.5 16 V20.5 M26 16 V19"/>',
 "fichier": '<path d="M8 4.5 H19 L25 10.5 V27.5 H8 Z"/><path d="M19 4.5 V10.5 H25"/><path d="M12 17 H21 M12 21.5 H18"/>',
}

def icon(name, x, y, size, color="#fff", sw=1.6):
    s = size / 32
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.4f})" fill="none" stroke="{color}" '
            f'stroke-width="{sw/s:.2f}" stroke-linecap="round" stroke-linejoin="round">{IC[name]}</g>')

def icon_svg(name, size=40, color="#0A0A0A", sw=1.6):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}">{icon(name, 0, 0, size, color, sw)}</svg>'

# ---------- éléments communs ----------
SECTIONS = ["Qui nous sommes", "Ce que nous avons compris", "Notre proposition", "Notre approche", "Investissement"]
SEC = {}  # section → première page

def foot(n, dark=False, section="", split=None):
    if split:
        return (f'<div class="foot{" dk" if dark else ""}" style="right:{1920-split+64}px"><span>Contrast × {CLIENT}</span>'
                f'<span>§PG§ / {TOTAL}</span></div>')
    return (f'<div class="foot{" dk" if dark else ""}"><span>Contrast × {CLIENT}</span>'
            f'<span>{section}</span><span>§PG§ / {TOTAL}</span></div>')

def top(label, dark=False):
    return f'<div class="toplab{" dk" if dark else ""}">{label}</div>'

def h2(a, b, cls="h2", style=""):
    return f'<h2 class="{cls}" style="{style}">{a}<br><span class="g">{b}</span></h2>'

pages = []
P = pages.append

# ---------- 01 Couverture ----------
POLES = [
 ("Création", "Contenus", "Les messages et visuels publicitaires qui donnent envie de vous choisir.", "creation", False,
  [("Messages", "messages"), ("Visuels et vidéo", "visuels")]),
 ("Web", "Sites web et e-commerce", "Votre site vitrine, votre boutique en ligne et le configurateur.", "web", True,
  [("Site vitrine", "web"), ("Boutique en ligne", "ecommerce"), ("Configurateur", "construire")]),
 ("Acquisition", "Référencement", "Être trouvé sur Google quand on cherche un brodeur ou un équipement de club dans la région.", "acquisition", True,
  [("Référencement local", "seo"), ("Fiche Google", "google")]),
 ("Pilotage", "Suivi et mesure", "Disponible plus tard, pour mesurer vos ventes et automatiser le suivi.", "pilotage", False,
  [("Suivi des commandes", "suivi"), ("Mesure", "mesure"), ("Automatisations", "auto")]),
]
scope = "".join(f'<span class="{"on" if on else ""}">{"●" if on else "○"} {name}</span>' for (name, sub, desc, img, on, svc) in POLES)
P(f'''<section class="page ink">
  <img src="img/bralina-ecussons.jpg" style="position:absolute;left:1240px;top:0;width:680px;height:1080px;object-fit:cover;object-position:50% 50%">
  <img class="logo" src="img/logo-white.svg" style="left:112px;top:96px;width:210px">
  <div class="mono dk" style="position:absolute;left:112px;top:330px">Proposition commerciale · RE-[N°]</div>
  <h1 class="h1" style="position:absolute;left:104px;top:380px;width:1080px">{CLIENT}.</h1>
  <p class="cover-lead" style="position:absolute;left:112px;top:570px;width:1060px">Votre atelier, ouvert en ligne.</p>
  <p class="cover-sub" style="position:absolute;left:112px;top:650px;width:900px">Un site vitrine, une boutique en ligne et un configurateur pour vos textiles personnalisés.</p>
  <div class="scope" style="position:absolute;left:112px;top:790px;width:1016px"><span class="mono dk">Périmètre</span>{scope}</div>
  <div class="coverrow" style="right:792px;gap:72px">
    <div><span class="mono dk">Préparé pour</span><span>Samuel Braz, Bralina Sàrl</span></div>
    <div><span class="mono dk">Par</span><span>Diego Penaloza Lopez</span></div>
    <div><span class="mono dk">Date</span><span>[JJ.MM.2026]</span></div>
  </div>
</section>''')

# ---------- 02 Lettre ----------
P(f'''<section class="page">
  {top("Lettre")}
  <h2 class="h2" style="position:absolute;left:112px;top:200px;width:620px">Contrast × <br><span class="g">{CLIENT}.</span></h2>
  <div class="cols2" style="position:absolute;left:880px;top:208px;width:928px">
    <div>
      <p class="body">Bonjour Samuel,</p>
      <p class="body">Vous nous avez décrit ce que vous attendez : un site où vos clients choisissent leurs vêtements, placent leur logo et commandent eux-mêmes, sans passer par un devis.</p>
      <p class="body">Le savoir-faire est déjà là : l’atelier, les machines, les catalogues et les clubs qui vous font confiance. Ce qui manque, c’est une vitrine qui vend pendant que vous brodez.</p>
    </div>
    <div>
      <p class="body">Ce document reprend ce que nous avons compris, la solution que nous proposons et ce qu’elle représente en temps et en budget. Une seule plateforme, qui vous appartient : pas d’abonnement, pas de commission sur vos ventes.</p>
      <p class="body">Vous avez un seul interlocuteur, du premier atelier à la mise en ligne.</p>
      <div class="sign"><span class="signame">Diego Penaloza Lopez</span><span class="mono">Fondateur, Contrast</span></div>
    </div>
  </div>
  {foot(2)}
</section>''')

# ---------- 03 Sommaire ----------
rows = "".join(
    f'<div class="toc-row"><span class="mono">{i+1:02d}</span><span class="toc-t">{s}</span><span class="mono">§SEC:{s}§</span></div>'
    for i, s in enumerate(SECTIONS))
P(f'''<section class="page">
  {top("Sommaire")}
  {h2("Ce que vous trouverez", "dans ce document.")}
  <div class="toc" style="position:absolute;left:880px;top:200px;width:928px">{rows}</div>
  {foot(3)}
</section>''')

# ---------- 04–09 Qui nous sommes (structure Tribal / R/West, version Contrast) ----------
# Les quatre pôles en « éléments » (Tribal : Our Practices), la boucle des synergies,
# nos points forts et nos chiffres (Tribal : Watch it rise), l'équipe (R/West), puis les pôles mobilisés.
import math
EL = [  # symbole, pôle, méthode, services (libellé, icône), mobilisé pour Bralina
 ("Cr", "Création", "Attirer", [("Messages", "messages"), ("Visuels et vidéo", "visuels"), ("Identité", "plume")], False),
 ("We", "Web", "Convertir", [("Sites vitrines", "web"), ("Boutiques en ligne", "ecommerce"), ("Outils sur mesure", "construire")], True),
 ("Ac", "Acquisition", "Attirer", [("Référencement", "seo"), ("Campagnes Google", "google"), ("Campagnes Meta", "meta")], True),
 ("Pi", "Pilotage", "Mesurer", [("Suivi des demandes", "suivi"), ("Mesure des ventes", "mesure"), ("Automatisations", "auto")], False),
]
def el_tile(sym, name, meth, svc, on, dim=False, compact=False):
    lis = "".join(f'<li>{icon_svg(ic, 22, "#FFFFFF", 1.5)}<span>{lab}</span></li>' for lab, ic in svc)
    cls = "el" + (" dim" if dim else "") + (" cp" if compact else "")
    return (f'<div class="{cls}"><div class="el-top"><span class="sym">{sym}</span><span class="mono dk">{meth}</span></div>'
            f'<div class="el-name">{name}</div><ul class="el-svc">{lis}</ul></div>')

# 04 Intercalaire
SEC["Qui nous sommes"] = len(pages) + 1
n0 = len(pages) + 1
dv = [(n0 + 1, "Quatre pôles"), (n0 + 2, "Comment ils travaillent ensemble"), (n0 + 3, "Ce que nous faisons bien"),
      (n0 + 4, "L’équipe"), (n0 + 5, "Les pôles mobilisés pour Bralina")]
dvrows = "".join(f'<div class="dv-row"><span class="mono dk">{n:02d}</span><span>{t}</span></div>' for n, t in dv)
P(f'''<section class="page ink">
  {top("Section 01", dark=True)}
  <div class="mono dk" style="position:absolute;left:112px;top:470px">01 / 05</div>
  <h2 class="hdiv" style="position:absolute;left:104px;top:520px;width:1000px">Qui nous sommes.</h2>
  <p class="lead dk" style="position:absolute;left:112px;top:680px;width:820px">Une agence marketing à Neuchâtel.<br>Quatre pôles, une même équipe.</p>
  <div class="dv" style="position:absolute;left:1240px;top:470px;width:568px"><span class="mono dk">Dans cette section</span>{dvrows}</div>
  {foot(0, dark=True, section="Qui nous sommes")}
</section>''')

# 05 Quatre pôles (éléments)
tiles = "".join(el_tile(*e) for e in EL)
P(f'''<section class="page ink">
  {top("01 · Qui nous sommes", dark=True)}
  <h2 class="h2 dk" style="position:absolute;left:112px;top:200px;width:720px">Quatre pôles.<br><span class="g">Une seule équipe.</span></h2>
  <p class="lead dk" style="position:absolute;left:112px;top:470px;width:640px">Chaque pôle peut travailler seul. Ensemble, ils couvrent tout le chemin, de la première recherche à la vente.</p>
  <div class="els" style="left:960px;top:200px;width:848px">{tiles}</div>
  {foot(0, dark=True, section="Qui nous sommes")}
</section>''')

# 06 Synergies : la boucle Attirer → Convertir → Mesurer
def loop_svg(W=1040, H=1080, cx=520, cy=540, R=290, nr=62):
    order = [(-90, 0), (0, 2), (90, 1), (180, 3)]   # Création, Acquisition, Web, Pilotage
    flows = ["Les visuels deviennent|des annonces.", "Les annonces amènent|les clients sur le site.",
             "Chaque commande|est mesurée.", "Les chiffres orientent|les prochains contenus."]
    pt = lambda ang, r=R: (cx + r * math.cos(math.radians(ang)), cy + r * math.sin(math.radians(ang)))
    o = ['<defs><marker id="ar" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse">'
         '<path d="M1 1 L8 5 L1 9" fill="none" stroke="#FFFFFF" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>']
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R*0.62:.0f}" fill="none" stroke="rgba(255,255,255,.10)" stroke-dasharray="2 8"/>')
    d = math.degrees((nr + 14) / R)
    for k in range(4):
        a1 = order[k][0] + d; a2 = order[(k + 1) % 4][0] - d
        if a2 <= a1: a2 += 360
        (x1, y1), (x2, y2) = pt(a1), pt(a2)
        o.append(f'<path d="M{x1:.1f} {y1:.1f} A{R} {R} 0 0 1 {x2:.1f} {y2:.1f}" fill="none" stroke="rgba(255,255,255,.55)" stroke-width="1.4" marker-end="url(#ar)"/>')
        lx, ly = pt(order[k][0] + 45, R + 34)
        anchor = "start" if lx > cx else "end"
        l1, l2 = flows[k].split("|")
        y0 = ly - 26 if ly < cy else ly + 8
        o.append(f'<text x="{lx:.0f}" y="{y0:.0f}" class="fl" text-anchor="{anchor}">{l1}</text>')
        o.append(f'<text x="{lx:.0f}" y="{y0+26:.0f}" class="fl" text-anchor="{anchor}">{l2}</text>')
    for ang, idx in order:
        sym, name, meth, svc, on = EL[idx]
        x, y = pt(ang)
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{nr}" fill="#141414" stroke="rgba(255,255,255,.7)" stroke-width="1.3"/>')
        o.append(f'<text x="{x:.1f}" y="{y+15:.1f}" class="ls">{sym}</text>')
        if ang == -90:   tx, ty, an = x, y - nr - 46, "middle"
        elif ang == 90:  tx, ty, an = x, y + nr + 40, "middle"
        elif ang == 0:   tx, ty, an = x + nr + 22, y - 4, "start"
        else:            tx, ty, an = x - nr - 22, y - 4, "end"
        o.append(f'<text x="{tx:.0f}" y="{ty:.0f}" class="ln" text-anchor="{an}">{name}</text>')
        o.append(f'<text x="{tx:.0f}" y="{ty+24:.0f}" class="lm" text-anchor="{an}">{meth.upper()}</text>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="112" fill="#FFFFFF"/>')
    o.append(f'<text x="{cx}" y="{cy-4}" class="lc">Vos</text><text x="{cx}" y="{cy+30}" class="lc">ventes</text>')
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" class="loop">' + "".join(o) + "</svg>"
P(f'''<section class="page">
  {top("01 · Qui nous sommes")}
  {h2("Chaque pôle", "nourrit le suivant.", style="width:700px")}
  <div style="position:absolute;left:112px;top:470px;width:600px">
    <p class="lead" style="font-size:30px">Attirer, convertir, mesurer.<br>Puis recommencer, en mieux.</p>
    <p class="small" style="margin-top:28px">C’est l’avantage d’une seule équipe : rien ne se perd entre le graphiste, le développeur et celui qui gère les annonces.</p>
  </div>
  <div class="panel" style="left:880px;width:1040px">{loop_svg()}</div>
  {foot(0, split=880)}
</section>''')

# 07 Ce que nous faisons bien (Tribal « Watch it rise »)
FORCES = [
 ("strategie", "Un seul interlocuteur", "Stratégie, design, développement et annonces dans la même équipe."),
 ("construire", "L’outil d’abord", "Nous équipons l’entreprise avant de dépenser en publicité."),
 ("mesure", "Des décisions chiffrées", "Chaque semaine, les chiffres décident de la suite."),
 ("cle", "Vous restez propriétaire", "Le site, les données et les accès sont à vous."),
]
forces = "".join(f'<div class="force">{icon_svg(ic, 34, "#0A0A0A", 1.5)}<div><div class="ft2">{t}</div><p class="small" style="margin:6px 0 0">{d}</p></div></div>' for ic, t, d in FORCES)
CHIFFRES = [("+30", "entreprises accompagnées en Suisse romande."),
            ("1,2 M", "de francs de budget publicitaire pilotés pour nos clients."),
            ("×3,2", "de ventes pour chaque franc investi en publicité, en médiane.")]
ch = "".join(f'<div class="num"><span class="nb" style="min-width:330px">{a}</span><span class="nd">{b}</span></div>' for a, b in CHIFFRES)
P(f'''<section class="page">
  {top("01 · Qui nous sommes")}
  {h2("Ce que nous", "faisons bien.", style="width:700px")}
  <div class="forces" style="position:absolute;left:112px;top:440px;width:660px">{forces}</div>
  <div class="panel pad" style="left:880px;width:1040px;padding-top:250px">{ch}
    <p class="small dk" style="margin-top:28px;font-size:15px">Chiffres cumulés au 7 août 2026.</p></div>
  {foot(0, split=880)}
</section>''')

# 08 Équipe (R/West « Meet our team »)
TEAM = [
 ("diego", "Diego Penaloza Lopez", "Stratégie et acquisition", "Votre interlocuteur du cadrage à la mise en ligne. Il pilote le référencement.", True),
 ("nadia", "Nadia Strica", "Direction artistique", "Elle dessine l’univers du site, les maquettes et les pages produits.", False),
 ("adrien", "Adrien Buchs", "Développement", "Il construit la boutique, le configurateur et les liaisons avec l’atelier.", False),
]
team = "".join(f'''<div class="person"><div class="ph" style="background-image:url(img/{img}.jpg)">{'<span class="tag mono">Votre interlocuteur</span>' if lead else ''}</div>
  <div class="pn">{name}</div><div class="mono" style="margin-top:8px">{role}</div><p class="small" style="margin-top:14px">{d}</p></div>''' for img, name, role, d, lead in TEAM)
P(f'''<section class="page">
  {top("01 · Qui nous sommes")}
  {h2("Une petite équipe.", "Qui vous répond.", style="width:700px")}
  <div class="team">{team}</div>
  {foot(0, section="Qui nous sommes")}
</section>''')

# 09 Pour Bralina : deux pôles (Tribal « For this project we will utilise »)
tiles2 = "".join(el_tile(*e, dim=not e[4], compact=True) for e in EL)
P(f'''<section class="page ink">
  {top("01 · Qui nous sommes", dark=True)}
  <h2 class="hsel" style="position:absolute;left:112px;top:200px;width:880px">Pour Bralina, nous mobilisons le <u>Web</u> et l’<u>Acquisition</u>.</h2>
  <div class="selrows" style="position:absolute;left:112px;top:640px;width:820px">
    <div><span class="sym-s">We</span><span>Site vitrine, boutique en ligne et configurateur.</span></div>
    <div><span class="sym-s">Ac</span><span>Être trouvé sur Google, en trois langues.</span></div>
  </div>
  <p class="small dk" style="position:absolute;left:112px;top:850px;width:760px;margin:0">Création et Pilotage restent disponibles plus tard, si vous le souhaitez.</p>
  <div class="els" style="left:1100px;top:200px;width:708px">{tiles2}</div>
  {foot(0, dark=True, section="Qui nous sommes")}
</section>''')

# ---------- 05 Bralina aujourd'hui ----------
SEC["Ce que nous avons compris"] = len(pages) + 1
CONSTAT = [
 ("Ce qui fonctionne", "Un atelier 100 % Swiss Made", "Broderie, impression, fanions et écussons, sur un parc de machines de dernière génération. Des clubs, des entreprises et des artisans qui vous confient leur image. Onze catalogues de marques reconnues : Craft, Clique, ProJob, Tenson…"),
 ("Ce qui bloque", "Un site qui présente, mais ne vend pas", "Chaque commande commence par un appel ou un e-mail, puis un devis, l’envoi du logo, le choix des tailles et la validation. Le site n’existe qu’en français."),
 ("Ce que nous en retenons", "Il manque l’outil, pas le savoir-faire", "Vos clients doivent pouvoir commander seuls, à toute heure."),
]
cst = "".join(f'<div class="row3{" last" if i == 2 else ""}"><span class="mono">{a}</span><div><div class="rt">{b}</div><p class="body">{c}</p></div></div>'
              for i, (a, b, c) in enumerate(CONSTAT))
P(f'''<section class="page">
  {top("02 · Ce que nous avons compris")}
  {h2("Votre atelier.", "Ce qu’il fait déjà bien.", style="width:720px")}
  <div class="duo" style="left:112px;top:470px;width:680px;height:430px">
    <div style="background-image:url(img/bralina-beg.jpg)"></div>
    <div style="background-image:url(img/bralina-pompiers.jpg)"></div>
  </div>
  <div class="rows" style="position:absolute;left:880px;top:200px;width:928px">{cst}</div>
  {foot(5, section="Ce que nous avons compris")}
</section>''')

# ---------- 06 Objectifs ----------
GOALS = [
 ("01", "Vendre en ligne, sans devis", "Le client choisit l’article, la couleur, les tailles et la quantité. Le prix baisse avec la quantité. Il paie en ligne.", "Commandes en ligne par mois"),
 ("02", "Laisser le client personnaliser seul", "Il place son logo, voit son prix et valide l’aperçu. La commande arrive complète à l’atelier, avec le fichier du logo.", "Devis traités à la main"),
 ("03", "Ouvrir de nouveaux marchés", "La Suisse alémanique commande dans sa langue. Chaque club peut avoir sa propre boutique.", "Commandes en allemand, boutiques de clubs"),
]
goals = "".join(f'''<div class="goal"><span class="mono">Objectif {n}</span>
  <div><div class="gt">{t}</div><p class="small">{d}</p></div>
  <div class="kpi"><span class="mono">Indicateur</span><span>{k}</span></div></div>''' for n, t, d, k in GOALS)
P(f'''<section class="page">
  {top("02 · Ce que nous avons compris")}
  {h2("Ce que le nouveau site", "doit vous apporter.", style="width:720px")}
  <div style="position:absolute;left:112px;top:470px;width:600px">
    <p class="body">Trois objectifs. Pour chacun, l’indicateur que nous suivrons après la mise en ligne.</p>
  </div>
  <div class="goals" style="position:absolute;left:880px;top:200px;width:928px">{goals}</div>
  {foot(6, section="Ce que nous avons compris")}
</section>''')

# ---------- 07 Ce que vous pouvez en attendre ----------
NUMS = [("24 h/24", "Votre boutique prend les commandes le soir et le week-end, sans attendre un devis."),
        ("0 %", "de commission sur vos ventes. La boutique est à vous, sans abonnement de plateforme."),
        ("3 langues", "Français, anglais et allemand. La Suisse alémanique commande dans sa langue.")]
nums = "".join(f'<div class="num"><span class="nb">{a}</span><span class="nd">{b}</span></div>' for a, b in NUMS)
P(f'''<section class="page">
  {top("02 · Ce que nous avons compris")}
  {h2("Ce que vous pouvez", "en attendre.")}
  <div style="position:absolute;left:112px;top:470px;width:600px">
    <p class="body">Et un outil qui se reproduit : chaque nouveau club peut avoir sa boutique, sur le même modèle.</p>
    <p class="small">Hors frais du prestataire de paiement.</p>
  </div>
  <div class="panel pad" style="left:880px;width:1040px;padding-top:200px">{nums}</div>
  {foot(7, split=880)}
</section>''')

# ---------- 08 Un seul site ----------
SEC["Notre proposition"] = len(pages) + 1
FONCTIONS = [
 ("01 · Présenter", "Site vitrine", "Vos savoir-faire, vos clientèles, vos marques et vos réalisations. Une demande de devis avec envoi du logo."),
 ("02 · Vendre", "Boutique en ligne", "Vos collections en ligne, avec des prix dégressifs par quantité. Paiement par carte, TWINT ou facture."),
 ("03 · Personnaliser", "Configurateur", "Le client place son logo, voit son prix et valide son aperçu avant de commander."),
]
fct = "".join(f'<div class="row3"><span class="mono">{a}</span><div><div class="rt">{b}</div><p class="body">{c}</p></div></div>' for a, b, c in FONCTIONS)
P(f'''<section class="page">
  {top("03 · Notre proposition")}
  {h2("Un seul site.", "Trois fonctions.")}
  <div style="position:absolute;left:112px;top:470px;width:620px">
    <p class="body"><b style="font-weight:500;color:#0A0A0A">Une plateforme, pas cinq.</b> Le site que vous nous avez montré fonctionne avec plusieurs systèmes séparés. Le vôtre n’en aura qu’un : un seul accès, une seule base de clients, un seul endroit pour vos produits et vos commandes.</p>
    <p class="body"><b style="font-weight:500;color:#0A0A0A">Elle vous appartient.</b> La boutique repose sur PrestaShop, un logiciel libre conçu pour le commerce en ligne. Le code, les données, les comptes clients et l’historique des commandes sont à vous. Pas d’abonnement de plateforme, pas de commission sur vos ventes.</p>
  </div>
  <div class="rows" style="position:absolute;left:880px;top:200px;width:928px">{fct}</div>
  {foot(8, section="Notre proposition")}
</section>''')

# ---------- 09 Parcours client ----------
PATH = [
 ("01", "Il vous trouve", "Sur Google, en cherchant un brodeur ou un équipement de club, en français, en allemand ou en anglais."),
 ("02", "Il choisit", "L’article, la couleur, les tailles et la quantité. Le prix baisse avec la quantité."),
 ("03", "Il personnalise", "Il dépose son logo, le place sur le vêtement, choisit la technique et voit son prix."),
 ("04", "Il valide et paie", "Il approuve l’aperçu, puis paie par carte, TWINT ou facture."),
 ("05", "Vous produisez", "La commande arrive complète : quantités par taille, fichier du logo, aperçu validé. Facture et bon de livraison prêts."),
]
path = "".join(f'<div class="{"last" if i == 4 else ""}"><span class="mono dk">{n}</span><b>{t}</b><span>{d}</span></div>' for i, (n, t, d) in enumerate(PATH))
P(f'''<section class="page ink">
  <img src="img/bralina-servette.jpg" style="position:absolute;left:1240px;top:0;width:680px;height:1080px;object-fit:cover;object-position:50% 40%">
  {top("03 · Notre proposition", dark=True)}
  <h2 class="h2 dk" style="position:absolute;left:112px;top:180px;width:1060px">Votre client fait tout.<br><span class="g">Vous recevez la commande.</span></h2>
  <div class="path" style="position:absolute;left:112px;top:430px;width:1040px">{path}</div>
  {foot(9, dark=True, split=1240)}
</section>''')

# ---------- 10 Configurateur ----------
FEATS = [
 ("cible", "Placement", "Des zones définies par type d’article : poitrine, dos, manche, casquette."),
 ("prix", "Prix en direct", "Calculé selon la technique, la taille du marquage et la quantité."),
 ("oeil", "Aperçu validé", "Le client approuve le rendu avant de commander. Moins d’allers-retours, moins d’erreurs."),
 ("fichier", "Prêt pour l’atelier", "Le fichier du logo est joint à chaque commande."),
]
feats = "".join(f'<div class="feat"><div class="pico">{icon_svg(ic, 40, "#FFFFFF")}</div><div><div class="ft">{t}</div><p>{d}</p></div></div>' for ic, t, d in FEATS)
P(f'''<section class="page">
  {top("03 · Notre proposition")}
  {h2("Le logo sur le vêtement.", "Le prix tout de suite.", style="width:720px")}
  <div style="position:absolute;left:112px;top:470px;width:600px">
    <p class="body">Le cœur de la boutique : votre client prépare lui-même sa commande personnalisée, comme il le ferait avec vous à l’atelier.</p>
    <p class="small">Le configurateur place un logo et un texte sur des zones définies. Il ne remplace pas un logiciel de création graphique.</p>
  </div>
  <div class="panel pad" style="left:880px;width:1040px;padding-top:180px">{feats}</div>
  {foot(10, split=880)}
</section>''')

# ---------- 11 Quatre étapes ----------
SEC["Notre approche"] = len(pages) + 1
PHASES = [
 ("01 · Cadrer", "Semaines 1–2", "Atelier de cadrage, arborescence, règles de prix (paliers par quantité, tarifs de marquage), choix des collections.", "Les catalogues retenus, votre grille de prix, votre logo."),
 ("02 · Dessiner", "Semaines 3–4", "Direction artistique et maquettes sur ordinateur et téléphone : accueil, page savoir-faire, catégorie, fiche produit, panier.", "Vos retours, en deux séries."),
 ("03 · Construire", "Semaines 5–10", "Site vitrine, boutique, catalogue, configurateur, traductions et référencement.", "Photos de réalisations, relecture des textes."),
 ("04 · Lancer", "Semaines 11–12", "Tests de commande, de paiement et des e-mails. Mise en ligne, redirection de l’ancien site, formation, corrections le premier mois.", "Une commande test et une demi-journée de formation."),
]
ph = "".join(f'<div class="prow"><div><div class="pt">{a}</div><div class="mono" style="margin-top:10px">{w}</div></div><p class="body">{c}</p><p class="you">{y}</p></div>' for a, w, c, y in PHASES)
P(f'''<section class="page">
  {top("04 · Notre approche")}
  <h2 class="h2" style="position:absolute;left:112px;top:150px;width:1500px">Quatre étapes.<br><span class="g">Une validation à chacune.</span></h2>
  <div style="position:absolute;left:112px;top:400px;width:1696px">
    <div class="phead mono"><span>Étape</span><span>Ce que fait Contrast</span><span>Ce que nous attendons de Bralina</span></div>
    {ph}
  </div>
  {foot(11, section="Notre approche")}
</section>''')

# ---------- 12 Calendrier ----------
TASKS = [
 ("Atelier de cadrage et règles de prix", 1, 2, 0), ("Direction artistique et maquettes", 3, 4, 0),
 ("Site vitrine et boutique", 5, 8, 1), ("Configurateur", 7, 10, 1), ("Traductions et référencement", 8, 10, 1),
 ("Tests en préproduction", 10, 11, 2), ("Mise en ligne et formation", 12, 12, 2),
]
MILES = [(2, "Cadrage validé"), (4, "Maquettes validées"), (10, "Préproduction"), (12, "Mise en ligne")]
WEEKS = 12; gx, gw = 640, 1168; cw = gw / WEEKS
head = "".join(f'<div class="wk mono" style="left:{gx + i*cw:.0f}px;width:{cw:.0f}px">S{i+1}</div>' for i in range(WEEKS))
grid = "".join(f'<div class="vl" style="left:{gx + i*cw:.0f}px"></div>' for i in range(WEEKS + 1))
bars = ""
for r, (t, s, e, p) in enumerate(TASKS):
    y = 340 + r * 66
    bars += f'<div class="tl body" style="top:{y-6}px">{t}</div>'
    bars += f'<div class="bar p{p}" style="top:{y}px;left:{gx + (s-1)*cw + 4:.0f}px;width:{(e-s+1)*cw - 8:.0f}px"></div>'
ym = 340 + len(TASKS) * 66
bars += f'<div class="tl body" style="top:{ym-6}px;color:#0A0A0A">Jalons</div>'
for w, lab in MILES:
    bars += f'<div class="mile" style="left:{gx + w*cw - 13:.0f}px;top:{ym+3}px"></div>'
legend = ('<div class="legend mono" style="left:640px;top:880px"><span><i class="p0"></i>Cadrer et dessiner</span><span><i class="p1"></i>Construire</span><span><i class="p2"></i>Lancer</span></div>'
          '<div class="mono" style="position:absolute;left:640px;top:930px;color:#0A0A0A">' + " · ".join(f"◆ S{w} {lab}" for w, lab in MILES) + '</div>')
P(f'''<section class="page">
  {top("04 · Notre approche")}
  <h2 class="h2" style="position:absolute;left:112px;top:120px;width:1600px">Douze semaines,<br><span class="g">de l’atelier à la mise en ligne.</span></h2>
  {grid}{head}{bars}{legend}
  <p class="small" style="position:absolute;left:112px;top:880px;width:460px;margin:0">Le calendrier démarre à la validation de l’offre et à la réception des contenus.</p>
  {foot(12, section="Notre approche")}
</section>''')

# ---------- 13 Référence (à choisir) ----------
P(f'''<section class="page ink">
  {top("04 · Notre approche", dark=True)}
  <div class="mono dk" style="position:absolute;left:112px;top:420px">Référence · [Secteur]</div>
  <h1 class="h1" style="position:absolute;left:104px;top:460px;font-size:130px">[Projet client].</h1>
  <p class="lead dk" style="position:absolute;left:112px;top:620px;width:980px">[Le besoin du client, en une phrase.]</p>
  <div class="todo" style="position:absolute;left:1240px;top:420px;width:568px">Page à compléter : le projet à présenter reste à choisir (portail FC Colombier, Aventori ou autre). Ce que nous avons livré en trois points, le résultat en une phrase, une capture ordinateur et téléphone.</div>
  {foot(13, dark=True, section="Une référence")}
</section>''')

# ---------- 14 Investissement ----------
SEC["Investissement"] = len(pages) + 1
COST = [
 ("01", "Cadrage et structure", "Atelier, arborescence, règles de prix", "500.–"),
 ("02", "Design et maquettes", "Direction artistique, maquettes ordinateur et téléphone", "1’500.–"),
 ("03", "Site vitrine", "Savoir-faire, clientèles, marques, réalisations, demande de devis", "1’500.–"),
 ("04", "Boutique en ligne", "Catalogue, prix dégressifs, paiement en ligne, comptes clients, factures", "4’500.–"),
 ("05", "Référencement et mesure", "Redirections, recherches locales, fiche Google, suivi des commandes", "1’000.–"),
 ("06", "Configurateur et personnalisation", "Logo sur le produit, prix en direct, aperçu validé", "1’500.–"),
 ("07", "Langues", "Site, boutique et e-mails en anglais et en allemand", "1’000.–"),
]
crow = "".join(f'<div class="crow"><span class="mono">{n}</span><span><b>{a}</b><br><span class="g">{b}</span></span><span class="amt">CHF {m}</span></div>' for n, a, b, m in COST)
P(f'''<section class="page">
  {top("05 · Investissement")}
  {h2("L’investissement.", "Un prix fixe.", style="width:720px")}
  <div style="position:absolute;left:112px;top:470px;width:640px">
    <div class="opt" style="margin-top:0"><div class="ot"><span>En option · Boutique de club</span><span>CHF 1’500.–</span></div>
      <p class="small">Une boutique dédiée au club, publique ou protégée par un code d’accès. Les membres commandent individuellement, avec le flocage du nom et du numéro. Le modèle est réutilisable pour vos autres clubs.</p></div>
    <div class="opt"><div class="ot"><span>Support et sécurité</span><span>CHF 300.– / an</span></div>
      <p class="small">Mises à jour de sécurité, sauvegardes quotidiennes, surveillance du site et support par e-mail. Compris la première année.</p></div>
  </div>
  <div class="costs b" style="position:absolute;left:880px;top:170px;width:928px">
    <div class="chead mono"><span>Poste</span><span>Contenu</span><span style="text-align:right">Montant</span></div>
    {crow}
    <div class="ctot"><span>Total</span><span class="amt">CHF 11’500.–</span></div>
    <p class="small" style="margin-top:18px">Mise en ligne et formation comprises. Exonéré de la TVA.</p>
  </div>
  {foot(14, section="Investissement")}
</section>''')

# ---------- 15 Conditions et prochaine étape ----------
P(f'''<section class="page ink">
  <img src="img/bralina-ecusson-detail.jpg" style="position:absolute;left:1240px;top:0;width:680px;height:1080px;object-fit:cover;object-position:50% 50%">
  {top("05 · Investissement", dark=True)}
  <h2 class="h2 dk" style="position:absolute;left:112px;top:180px;width:1060px">Conditions.<br><span class="g">Et prochaine étape.</span></h2>
  <div class="facts" style="position:absolute;left:112px;top:420px;width:1040px">
    <div><span class="fb">50 / 50</span><span class="fd">CHF 5’750.– à la commande,<br>CHF 5’750.– à la mise en ligne.</span></div>
    <div><span class="fb">12</span><span class="fd">semaines de réalisation.</span></div>
    <div><span class="fb">CHF 300</span><span class="fd">par an pour le support,<br>dès la deuxième année.</span></div>
  </div>
  <div class="next" style="position:absolute;left:112px;top:640px;width:1040px">
    <div><span class="mono dk">01</span><span>Vous validez l’offre.</span></div>
    <div><span class="mono dk">02</span><span>Nous fixons l’atelier de cadrage.</span></div>
    <div><span class="mono dk">03</span><span>Votre boutique est en ligne douze semaines plus tard.</span></div>
  </div>
  <p class="small dk" style="position:absolute;left:112px;top:880px;width:1040px;font-size:15px;margin:0">Non compris : l’hébergement et le nom de domaine, facturés par l’hébergeur à votre nom ; les frais du prestataire de paiement, environ 2.9 % et CHF 0.30 par transaction par carte ; les modules payants éventuels ; la photographie. Aucun travail supplémentaire n’est facturé sans votre accord écrit préalable. Offre valable jusqu’au [JJ.MM.2027].</p>
  {foot(15, dark=True, split=1240)}
</section>''')

# ---------- 16 Merci ----------
P(f'''<section class="page ink">
  <img class="logo" src="img/logo-white.svg" style="left:112px;top:96px;width:210px">
  <h2 class="hdiv" style="position:absolute;left:104px;top:330px">Merci.</h2>
  <p class="lead dk" style="position:absolute;left:112px;top:490px;width:1200px">Parlons-en de vive voix.</p>
  <div class="endgrid">
    <div class="who"><img src="img/diego.jpg"><div><span class="mono dk">Votre interlocuteur</span><span>Diego Penaloza Lopez</span><span class="g">Fondateur, Contrast</span></div></div>
    <div><span class="mono dk">Contact</span><span>+41 78 964 97 32</span><span>info@contrast-marketing.ch</span></div>
    <div><span class="mono dk">Adresse</span><span>Rue de l’Hôpital 8a</span><span>2024 La Grande-Béroche</span></div>
    <div><span class="mono dk">Web</span><span>contrast-marketing.ch</span></div>
  </div>
  <div class="mono dk" style="position:absolute;left:112px;bottom:64px">Proposition RE-[N°] · Bralina Sàrl</div>
  <div class="mono dk" style="position:absolute;right:112px;bottom:64px">© Contrast 2026 · Document confidentiel</div>
</section>''')

pages = [pg.replace("§PG§", f"{i+1:02d}") for i, pg in enumerate(pages)]
pages = [pg.replace("§TT§", str(len(pages))) for pg in pages]
pages = [re.sub(r"§SEC:([^§]+)§", lambda m: f"{SEC[m.group(1)]:02d}", pg) for pg in pages]
pages = [re.sub(r"§AT:(\d+)§", lambda m: m.group(1).zfill(2), pg) for pg in pages]

CSS = (HERE / "style.css").read_text() + "\n" + (HERE / "bralina.css").read_text()
body = "\n".join(pages)
# typographie française : espaces fines insécables
for ch in (":", ";", "?", "!", "%"):
    body = re.sub(r"(?<=[^\s>]) " + re.escape(ch), " " + ch, body)
body = body.replace("CHF ", "CHF ").replace("24 h/24", "24 h/24")
html = f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Contrast — Proposition commerciale · Bralina</title>
<style>{CSS}</style></head><body>{body}</body></html>'''
(HERE / "index.html").write_text(html)
print("ok", len(pages), "pages")
