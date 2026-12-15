# Proposition Contrast × Bralina — v7 (15.12.2026) : pages de texte (compris, potentiel, organisation, clubs, mesure, résumé) d’après l’analyse Codex du 15.12 ; : date, pages Bralina (réalisations, aujourd’hui/demain, apports), téléphone p10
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

# =====================================================================================
# 01 Couverture
P(f'''<section class="page ink">
  <div class="bleed" style="background-image:url(img/gen-machine.jpg);background-position:60% 50%"></div>
  <div class="veil-l"></div>
  {mark(True)}
  <h1 class="cover-t">Bralina.</h1>
  <p class="cover-s">Une nouvelle étape pour votre développement.</p>
  <p class="cover-s2">Site internet, boutique en ligne et personnalisation textile.</p>
  <div class="cover-meta">
    <div><span>Proposition commerciale préparée pour</span><b>Samuel Braz</b></div>
    <div><span>Entreprise</span><b>Bralina Sàrl — Le Landeron</b></div>
    <div><span>Date</span><b>15 décembre 2026</b></div>
  </div>
  {foot("Contrast × Bralina", dark=True, num=False)}
</section>''')

# 02 Le mot de Diego
P(f'''<section class="page">
  {mark()}
  {kick("01", "Introduction")}
  {T("Bonjour Samuel.", style="position:absolute;left:120px;top:200px;width:700px")}
  <span class="kick" style="left:880px;top:228px">La Grande-Béroche, le 15 décembre 2026</span>
  <div class="letter" style="left:120px;top:400px;width:640px">
    <p>À la suite de nos échanges, nous avons pris le temps de comprendre votre activité, vos ambitions et les prochaines étapes que vous souhaitez franchir avec Bralina.</p>
    <p>Vous disposez aujourd’hui d’un véritable savoir-faire, d’un réseau solide et d’une clientèle établie. Votre souhait est désormais de poursuivre ce développement et de faire connaître votre entreprise dans de nouvelles régions.</p>
  </div>
  <div class="letter" style="left:880px;top:400px;width:640px">
    <p>Nous avons donc imaginé une plateforme capable de valoriser votre expertise, de développer vos ventes et de faciliter la gestion quotidienne de votre activité.</p>
    <p>Cette proposition vous présente notre vision du projet, les solutions envisagées et l’investissement nécessaire à leur réalisation.</p>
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
# 04 Présentation de Contrast
SEC["Qui sommes-nous ?"] = len(pages) + 1
NUMS = [("+30", "entreprises accompagnées en Suisse romande"), ("1,2 M", "de francs de publicité pilotés pour nos clients"),
        ("×3,2", "de ventes par franc investi en publicité, en médiane")]
nums = "".join(f'<div><span class="v">{a}</span><span class="c">{b}</span></div>' for a, b in NUMS)
P(f'''<section class="page">
  {mark()}
  {kick("02", "Qui sommes-nous ?")}
  {T("Une agence de marketing<br>à Neuchâtel.", size=62, style="position:absolute;left:120px;top:200px;width:840px")}
  <div class="body3" style="left:120px;top:370px;width:720px">
    <p>Contrast accompagne les entreprises dans leur développement commercial à travers la création, le digital et l’acquisition de nouveaux clients.</p>
    <p>Nous réunissons les compétences nécessaires pour construire une présence en ligne cohérente, développer votre visibilité et mesurer les résultats de vos investissements.</p>
    <p>Notre proximité nous permet de travailler directement avec les dirigeants et de construire des solutions adaptées aux réalités de leur entreprise.</p>
  </div>
  <div class="half-r" style="left:980px;background-image:url(img/kuia-plateau.jpg);background-position:50% 50%">
    <div class="nums4">{nums}</div><span class="src4">Chiffres cumulés au 7 août 2026</span>
  </div>
  {foot("Qui sommes-nous ?", right=1000)}
</section>''')

# 05 Nos expertises
EXP = [("Création", "plume", ["Identité visuelle", "Photographie et vidéo", "Communication"], False),
       ("Web", "web", ["Sites internet", "Boutiques e-commerce", "Développement sur mesure"], True),
       ("Acquisition", "seo", ["Référencement naturel", "Campagnes publicitaires", "Stratégie marketing"], True),
       ("Pilotage", "mesure", ["Analyse des performances", "Suivi commercial", "Automatisation"], False)]
def exptile(n, ic, items, on):
    col = "#FFFFFF" if on else "#0A0A0A"
    tag = '<span class="tagon">Mobilisé pour Bralina</span>' if on else ""
    lis = "".join(f"<li>{x}</li>" for x in items)
    return f'<div class="ex5{" on" if on else ""}"><div class="exh">{ico(ic, 40, col, 1.5)}{tag}</div><b>{n}</b><ul>{lis}</ul></div>'
P(f'''<section class="page">
  {mark()}
  {kick("02", "Qui sommes-nous ?")}
  {T("Une agence.<br>Quatre expertises.", style="position:absolute;left:120px;top:200px;width:760px")}
  <p class="stmt" style="left:120px;top:440px;width:640px">Pour Bralina, nous mobiliserons principalement nos compétences en développement web et en acquisition client.</p>
  <div class="exg">{"".join(exptile(*e) for e in EXP)}</div>
  {foot("Qui sommes-nous ?")}
</section>''')

# 06 Votre équipe
TEAM = [("diego", "Diego Penaloza Lopez", "Stratégie et développement commercial", "Votre interlocuteur principal, de la définition du projet jusqu’à son lancement.", True),
        ("nadia", "Nadia Strica", "Direction artistique", "Conception de l’univers graphique et de l’expérience utilisateur.", False),
        ("adrien", "Adrien Buchs", "Développement web", "Développement de la plateforme, de la boutique et des fonctionnalités de personnalisation.", False)]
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
# 07 Votre situation actuelle
SEC["Ce que nous avons compris"] = len(pages) + 1
AMB = ["Renforcer votre présence dans le canton de Neuchâtel.", "Développer votre clientèle dans de nouvelles régions.",
       "Moderniser votre image et vos outils commerciaux.", "Faciliter le traitement des demandes et des commandes."]
amb = "".join(f'<div class="ck">{ico("check", 24, "#0A0A0A", 1.8)}<span>{a}</span></div>' for a in AMB)
P(f'''<section class="page">
  {mark()}
  {kick("03", "Ce que nous avons compris")}
  {T("Un savoir-faire reconnu.<br>De nouvelles ambitions.", size=68, style="position:absolute;left:120px;top:200px;width:900px")}
  <div class="body3 sm" style="left:120px;top:390px;width:800px">
    <p>Au fil des années, Bralina a développé une expertise dans la personnalisation textile auprès des entreprises, des clubs sportifs, des associations et des particuliers.</p>
    <p>Votre savoir-faire, votre réseau et la qualité de vos réalisations constituent aujourd’hui de véritables forces commerciales.</p>
    <p><b>Votre ambition est désormais de poursuivre cette croissance, dans le canton de Neuchâtel et dans de nouvelles régions de Suisse. Pour y parvenir, votre présence en ligne doit prendre une plus grande place dans votre développement commercial.</b></p>
  </div>
  <div class="cks" style="left:120px;top:720px;width:800px">{amb}</div>
  <div class="half-r" style="left:1080px;background-image:url(img/bralina-production.jpg);background-position:50% 50%"><span class="cap">L’atelier Bralina, au Landeron</span></div>
  {foot("Ce que nous avons compris", right=900)}
</section>''')


# 07b Vos réalisations — photos réelles de bralina.ch, noms visibles sur les pièces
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
    <p>Des vêtements de BEG SA aux écussons du FC Bassecourt, en passant par le fanion du Servette FC Chênois Féminin, vos réalisations montrent la qualité de votre atelier mieux que n’importe quel discours.</p>
    <p><b>Ce sont elles qui convaincront vos futurs clients. Votre nouveau site les mettra au premier plan.</b></p>
  </div>
  <span class="kick" style="left:120px;top:690px">Vos savoir-faire</span>
  <div class="pls" style="left:120px;top:724px;width:680px">{"".join(f'<span class="pill">{x}</span>' for x in SKL)}</div>
  <span class="kick" style="left:120px;top:850px">Vos clients</span>
  <div class="pls" style="left:120px;top:884px;width:680px">{"".join(f'<span class="pill g">{x}</span>' for x in CLI)}</div>
  <div class="rfg">{refs}</div>
  {foot("Ce que nous avons compris", right=1080)}
</section>''')

# 08 Le constat
phone8 = ('<div class="phn"><div class="pc"><div class="srch">' + ico("google", 18, "#5E5E5E", 1.8) + '<span>bralina</span></div>'
          '<div class="res"><span class="ru">bralina.ch</span><b>Bralina — Broderie et impression textile</b>'
          '<span class="rs">Broderie, impression textile, écussons et fanions. Le Landeron.</span></div>'
          '<div class="qm">?</div><span class="qmt">Que découvre-t-il<br>à ce moment-là ?</span></div></div>')
P(f'''<section class="page">
  {mark()}
  {kick("03", "Ce que nous avons compris")}
  {T("Que se passe-t-il après<br>avoir vu votre logo ?", size=66, style="position:absolute;left:120px;top:200px;width:760px")}
  <div class="body3 sm" style="left:120px;top:390px;width:700px">
    <p>Imaginons un chef d’entreprise qui aperçoit le logo Bralina au bord d’un terrain de football.</p>
    <p>Intéressé par vos prestations, il sort son téléphone et recherche votre entreprise sur Google.</p>
    <p class="q">Que découvre-t-il à ce moment-là ?</p>
    <p>Votre site internet constitue souvent le premier contact avec un futur client. Il doit immédiatement refléter votre professionnalisme, présenter vos réalisations et permettre à cette personne de concrétiser son projet.</p>
    <p><b>Vous investissez déjà dans votre notoriété grâce à vos partenariats et à votre sponsoring. Chaque investissement dans votre visibilité devrait pouvoir se prolonger par une opportunité commerciale.</b></p>
  </div>
  <div class="half-r" style="left:900px;background-image:url(img/gen-terrain-bralina.jpg);background-position:48% 50%"></div>
  <div style="position:absolute;left:1560px;top:400px;z-index:3">{phone8}</div>
  {foot("Ce que nous avons compris", right=1080)}
</section>''')


# 08c Un potentiel commercial encore inexploité (page de texte)
P(edito("03", "Ce que nous avons compris", "Un potentiel<br>commercial encore<br>inexploité.",
  "Aujourd’hui, une grande partie de votre développement repose sur votre réseau, le bouche-à-oreille et les relations construites au fil des années.",
  ["C’est une force. C’est aussi une limite : votre croissance dépend des personnes qui vous connaissent déjà.",
   "Pendant ce temps, des entreprises, des clubs et des particuliers recherchent chaque jour sur internet un fournisseur capable de broder, d’imprimer ou de personnaliser leurs textiles.",
   "Ils tapent « vêtements de travail personnalisés », « maillots de club brodés » ou « écussons sur mesure », à Neuchâtel, à Berne ou à Lausanne. Ils comparent les sites qu’ils trouvent, puis contactent ceux qui leur inspirent confiance.",
   "Être visible sur ces recherches, et dans leur langue, vous permet d’aller chercher cette clientèle indépendamment de votre réseau actuel."],
  pull="Ces clients potentiels ne connaissent pas encore Bralina."))

# 08d Une organisation qui doit accompagner votre croissance (image + texte)
P(imgtext("03", "Ce que nous avons compris", "gen-commande.jpg", "Une organisation<br>qui doit suivre<br>votre croissance.",
  ["Aujourd’hui, le traitement des demandes et des commandes passe surtout par le téléphone et l’e-mail. Chaque commande mobilise votre équipe à plusieurs reprises.",
   "Avec davantage de clients, cette charge augmentera elle aussi. L’enjeu est de traiter plus de commandes tout en préservant la qualité de votre accompagnement et le temps consacré à votre métier."],
  items=["Envoyer les catalogues.", "Récupérer les logos dans le bon format.", "Rassembler les tailles et les quantités.",
         "Répondre aux demandes de prix.", "Faire valider les visuels.", "Informer le client de l’avancement."],
  bp="50% 50%", tsize=58))

# 08b Aujourd'hui / demain
AD = [("personne", "Une entreprise", "qui veut habiller ses équipes",
       "Elle découvre votre site, puis doit vous écrire ou vous appeler pour connaître les articles disponibles et leur prix.",
       "Elle choisit ses vestes, place son logo, voit le prix selon la quantité et commande ou demande un devis en quelques minutes.", ""),
      ("cible", "Un club", "qui équipe ses joueurs",
       "Le responsable rassemble les tailles, les noms et les numéros de chacun, puis vous transmet la liste.",
       "Il commande les maillots en ligne, avec les noms et les numéros, et suit l’avancement de sa commande.", "Avec la boutique de club en option, chaque membre commande et paie sa propre tenue."),
      ("construire", "Votre atelier", "qui reçoit la commande",
       "Chaque commande demande plusieurs échanges : tailles, fichier du logo, emplacement, validation du prix.",
       "La commande arrive complète, avec les tailles, le logo, l’emplacement, l’aperçu validé et le paiement. Elle part en production.", "")]
def adcol(ic, t, st, a, d, n):
    nt = f'<p class="adn">{n}</p>' if n else ""
    return (f'<div class="ad"><div class="adh">{ico(ic, 36, "#0A0A0A", 1.5)}<div><b>{t}</b><span>{st}</span></div></div>'
            f'<div class="ada"><span class="adl">Aujourd’hui</span><p>{a}</p></div>'
            f'<div class="add"><span class="adl">Demain, avec votre nouveau site</span><p>{d}</p>{nt}</div></div>')
P(f'''<section class="page">
  {mark()}
  {kick("03", "Ce que nous avons compris")}
  {T("Ce qui change pour vos clients<br>et pour votre atelier.", size=64, style="position:absolute;left:120px;top:200px;width:1200px")}
  <div class="ads">{"".join(adcol(*a) for a in AD)}</div>
  {foot("Ce que nous avons compris")}
</section>''')

# 09 Nos objectifs
GOALS = [("personne", "Acquérir de nouveaux clients", "Développer votre visibilité auprès des entreprises, des clubs et des particuliers, à Neuchâtel et dans les autres régions de Suisse."),
         ("panier", "Augmenter votre chiffre d’affaires", "Créer un nouveau canal de vente permettant à vos clients de découvrir, personnaliser et commander vos produits directement en ligne."),
         ("auto", "Simplifier votre organisation", "Réduire les échanges administratifs et centraliser les informations pour faciliter le traitement d’un volume croissant de commandes.")]
goals = "".join(f'''<div class="g3"><div class="gi">{ico(i, 44, "#0A0A0A", 1.5)}</div><span class="gn">0{k+1}</span><b>{t}</b><p>{d}</p></div>''' for k, (i, t, d) in enumerate(GOALS))
P(f'''<section class="page">
  {mark()}
  {kick("03", "Ce que nous avons compris")}
  {T("Trois objectifs pour<br>votre développement.", style="position:absolute;left:120px;top:200px;width:1200px")}
  <div class="goals3" style="top:470px">{goals}</div>
  {foot("Ce que nous avons compris")}
</section>''')

# =====================================================================================

# 10a Ouverture de la proposition (déclaration)
SEC["Notre proposition"] = len(pages) + 1
P(statement("04", "Notre proposition", "Notre conviction",
  "Faire de votre site internet un outil qui développe le chiffre d’affaires de Bralina.",
  ["Nous proposons de réunir au sein d’une même plateforme un site vitrine, une boutique en ligne, un outil de personnalisation textile et un espace de gestion.",
   "Cette plateforme accompagnera vos clients depuis leur première recherche sur internet jusqu’à la validation de leur commande. Elle permettra aussi à votre équipe de traiter facilement l’activité qu’elle génère."]))

# 10 La vision globale
CARDS = [("bralina-ecussons.jpg", "Clubs sportifs"), ("bralina-beg.jpg", "Entreprises"),
         ("bralina-pompiers.jpg", "Associations"), ("bralina-servette.jpg", "Fanions et écussons")]
home = (SITE_NAV +
        '<div class="sh"><div class="sht"><span class="ey">Broderie · Impression · Swiss Made</span>'
        '<h3>Vos couleurs, brodées en Suisse.</h3><p>Choisissez l’article, placez votre logo, voyez votre prix. Nous produisons à l’atelier.</p>'
        '<div class="btns"><span class="b1">Personnaliser un article</span><span class="b2">Demander un devis</span></div></div>'
        '<div class="shi" style="background-image:url(img/gen-club.jpg)"></div></div>'
        '<div class="scards">' + "".join(f'<div><i style="background-image:url(img/{im})"></i><span>{t}</span></div>' for im, t in CARDS) + '</div>')
phone = ('<div class="phn"><div class="pc"><div class="pt">' + LOGO_B + ico("panier", 18, "#0A0A0A", 1.6) + '</div>'
         '<i class="pim" style="background-image:url(img/bralina-pompiers.jpg)"></i>'
         '<div class="pb"><span class="ey">T-shirt · coton bio</span><b>T-shirt brodé</b>'
         + swatches(["#B3202A", "#1F2A44", "#111111", "#F4F4F2"], 22) +
         '<div class="tiers"><span>1–9</span><span class="on">10–24</span><span>25+</span></div>'
         '<span class="b1">Personnaliser</span></div></div></div>')
FCT = [("web", "Site vitrine", "Présenter votre entreprise et rassurer vos futurs clients."),
       ("ecommerce", "Boutique en ligne", "Commercialiser vos produits directement sur internet."),
       ("construire", "Configurateur textile", "Permettre à vos clients de personnaliser leurs articles."),
       ("rapport", "Espace de gestion", "Centraliser et simplifier le traitement de votre activité.")]
fct = "".join(f'<div class="fc">{ico(i, 30)}<div><b>{t}</b><span>{d}</span></div></div>' for i, t, d in FCT)
P(f'''<section class="page">
  {mark()}
  {kick("04", "Notre proposition")}
  {T("Une plateforme pour<br>développer Bralina.", style="position:absolute;left:120px;top:200px;width:700px", size=68)}
  <p class="lead3" style="position:absolute;left:120px;top:370px;width:600px;font-size:22px">Nous proposons de réunir quatre fonctionnalités complémentaires au sein d’une même plateforme.</p>
  <div class="fcs" style="left:120px;top:480px;width:600px">{fct}</div>
  <p class="note3" style="left:120px;top:880px;width:600px">Une plateforme accessible sur ordinateur, tablette et smartphone, disponible en français, en allemand et en anglais.</p>
  {browser(800, 170, 1088, 740, home)}
  <div style="position:absolute;left:740px;top:470px;z-index:3;transform:scale(.86);transform-origin:0 0">{phone}</div>
  <span class="mq" style="left:1180px;top:935px">Maquette indicative</span>
  {foot("Notre proposition", right=1200)}
</section>''')

# 11 Le site vitrine
REAL = [("bralina-beg.jpg", "BEG SA — vêtements de travail"), ("bralina-ecussons.jpg", "Écussons de club"),
        ("bralina-pompiers.jpg", "T-shirts d’amicale"), ("bralina-servette.jpg", "Fanion brodé"),
        ("bralina-production.jpg", "Broderie en production"), ("bralina-ecusson-detail.jpg", "Finitions")]
realis = (SITE_NAV + '<div class="rl"><span class="ey">Réalisations</span><h3>Nos réalisations.</h3>'
          '<div class="chips"><span class="chip on">Tout</span><span class="chip">Entreprises</span><span class="chip">Clubs sportifs</span>'
          '<span class="chip">Associations</span><span class="chip">Particuliers</span></div>'
          '<div class="rg">' + "".join(f'<div><i style="background-image:url(img/{im})"></i><span>{t}</span></div>' for im, t in REAL) + '</div></div>')
VIT = [("pinceau", "Vos savoir-faire", "Broderie, impression textile, sublimation, flocage, écussons et fanions."),
       ("personne", "Vos clientèles", "Entreprises, vêtements de travail, clubs sportifs, associations et particuliers."),
       ("camera", "Vos réalisations", "Présentation de vos projets, de vos équipements et de la qualité de vos finitions."),
       ("fichier", "Vos demandes commerciales", "Un formulaire permettant de transmettre directement les informations nécessaires à l’établissement d’un devis.")]
vit = "".join(f'<div class="vb">{ico(i, 30)}<b>{t}</b><span>{d}</span></div>' for i, t, d in VIT)
P(f'''<section class="page">
  {mark()}
  {kick("04", "Notre proposition")}
  {T("Une vitrine à la hauteur<br>de votre travail.", size=66, style="position:absolute;left:120px;top:200px;width:860px")}
  <p class="lead3" style="position:absolute;left:120px;top:370px;width:740px;font-size:22px">Votre nouveau site internet présentera l’étendue de votre expertise et permettra à chaque visiteur de trouver rapidement la solution correspondant à son besoin.</p>
  <div class="vbs" style="left:120px;top:540px;width:760px">{vit}</div>
  {browser(960, 170, 928, 740, realis, "bralina.ch/realisations")}
  <span class="mq" style="left:960px;top:935px">Maquette indicative</span>
  {foot("Notre proposition", right=1000)}
</section>''')

# 12 La boutique e-commerce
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
FEAT = ["Catalogue de produits et de marques.", "Recherche et filtres personnalisés.", "Sélection des tailles, couleurs et quantités.",
        "Tarifs dégressifs selon les volumes.", "Panier et paiement en ligne.", "Comptes clients et historique des commandes."]
feat = "".join(f'<div class="ck sm">{ico("check", 20, "#0A0A0A", 1.8)}<span>{a}</span></div>' for a in FEAT)
P(f'''<section class="page">
  {mark()}
  {kick("04", "Notre proposition")}
  {T("Votre entreprise,<br>accessible 24h/24.", style="position:absolute;left:120px;top:200px;width:760px", size=68)}
  <div class="body3 sm" style="left:120px;top:380px;width:700px">
    <p>Vos clients pourront découvrir vos collections, sélectionner leurs articles et passer commande directement depuis votre site internet.</p>
    <p>Pour les projets plus complexes, une demande de devis détaillée restera disponible. Vous vendez directement les articles courants et gardez une approche personnalisée pour les projets à forte valeur.</p>
  </div>
  <div class="cks two" style="left:120px;top:620px;width:760px">{feat}</div>
  <p class="note3" style="left:120px;top:860px;width:700px">La boutique sera développée sous PrestaShop, une solution e-commerce qui vous permettra de conserver la maîtrise de votre plateforme et de vos données.</p>
  {browser(940, 170, 948, 740, shop, "bralina.ch/boutique/vetements-de-travail")}
  <span class="mq" style="left:940px;top:935px">Maquette indicative · articles dessinés</span>
  {foot("Notre proposition", right=1000)}
</section>''')

# 13 Le configurateur (logo fictif « Durand », composé ici)
LOGO_D = ('<g transform="translate(232 150)"><rect width="52" height="52" rx="8" fill="#F2F2F2"/>'
          '<path d="M15 13 H24 Q38 13 38 26 Q38 39 24 39 H15 Z" fill="none" stroke="#1F2A44" stroke-width="4.5"/></g>')
POLO = ('<svg viewBox="0 0 400 420" class="polo">'
        '<path d="M70 92 L150 48 Q200 78 250 48 L330 92 L392 176 L334 208 L322 170 L322 404 L78 404 L78 170 L66 208 L8 176 Z" fill="#1F2A44"/>'
        '<path d="M150 48 L200 108 L250 48" fill="none" stroke="#2E3B5C" stroke-width="10"/><path d="M200 108 V176" stroke="#2E3B5C" stroke-width="3"/>'
        '<circle cx="200" cy="130" r="4" fill="#3A4A70"/><circle cx="200" cy="156" r="4" fill="#3A4A70"/>'
        '<rect x="222" y="140" width="72" height="104" fill="none" stroke="#FFFFFF" stroke-width="1.6" stroke-dasharray="5 5"/>'
        + LOGO_D + '<text x="258" y="226" text-anchor="middle" font-family="Figtree" font-size="10" font-weight="700" letter-spacing="1.6" fill="#F2F2F2">DURAND</text></svg>')
cfg = (SITE_NAV + '<div class="cf"><div class="cfl">' + POLO + '<div class="hint">Poitrine gauche · 8 × 8 cm</div></div><div class="cfr">'
       '<span class="ey">Polo piqué · Marine</span><b class="pn">Polo brodé à votre logo</b>'
       '<div class="row"><span class="lab">Logo</span><span class="upl">' + ico("upload", 16, "#0A0A0A", 1.8) + 'logo-durand.svg</span></div>'
       '<div class="row"><span class="lab">Technique</span><span class="chip on">Broderie</span><span class="chip">Impression</span></div>'
       '<div class="row"><span class="lab">Emplacement</span><span class="chip on">Poitrine</span><span class="chip">Dos</span><span class="chip">Manche</span></div>'
       '<div class="row"><span class="lab">Texte au dos</span><span class="chip on">Nom + numéro</span></div>'
       '<div class="row"><span class="lab">Tailles</span><span class="sz">S<b>2</b></span><span class="sz">M<b>6</b></span><span class="sz">L<b>8</b></span><span class="sz">XL<b>4</b></span></div>'
       '<div class="row"><span class="lab">Prix</span><div class="tiers"><span>1–9</span><span class="on">10–24</span><span>25+</span></div><span class="live">Mis à jour en direct</span></div>'
       '<span class="b1">Valider l’aperçu</span></div></div>')
STEPS = [("ecommerce", "Choisir", "Sélectionner un vêtement, sa couleur et ses quantités."),
         ("upload", "Personnaliser", "Importer un logo, ajouter un texte, un nom ou un numéro."),
         ("oeil", "Visualiser", "Positionner le marquage et consulter le prix correspondant."),
         ("check", "Commander", "Valider l’aperçu et finaliser la commande.")]
steps = "".join(f'<div class="stp"><span class="sn3">0{k+1}</span>{ico(i, 28, "#FFFFFF", 1.5)}<div><b>{t}</b><span>{d}</span></div></div>' for k, (i, t, d) in enumerate(STEPS))
P(f'''<section class="page ink">
  {mark(True)}
  {kick("04", "Notre proposition", dark=True)}
  {T("Votre logo. Votre vêtement.<br>Votre création.", dark=True, size=60, style="position:absolute;left:120px;top:200px;width:800px")}
  <p class="lead3 dk" style="position:absolute;left:120px;top:350px;width:640px;font-size:21px">Vos clients pourront personnaliser leurs produits directement en ligne et visualiser le résultat avant de passer commande.</p>
  <div class="stps" style="left:120px;top:470px;width:640px">{steps}</div>
  <p class="note3 dk" style="left:120px;top:870px;width:640px">Votre équipe recevra les informations et les fichiers nécessaires au contrôle du visuel et à la préparation de la production.</p>
  {browser(840, 170, 1048, 740, cfg, "bralina.ch/personnaliser")}
  <span class="mq dk" style="left:840px;top:935px">Maquette indicative · logo fictif</span>
  {foot("Notre proposition", dark=True, right=1200)}
</section>''')

# 14 L'espace de gestion
ORD = [("B-1048", "Menuiserie Durand", "24 polos brodés", "Logo à valider", "w"),
       ("B-1047", "FC Les Prés", "38 maillots, noms et numéros", "En production", "p"),
       ("B-1046", "Amicale des pompiers", "40 T-shirts", "Prêt à expédier", "r"),
       ("B-1045", "Fiduciaire Morel", "12 vestes softshell", "Expédiée", "d"),
       ("B-1044", "Particulier", "1 casquette brodée", "Nouvelle", "n")]
orows = "".join(f'<div class="or"><span class="on2">{a}</span><b>{b}</b><span>{c}</span><span class="stt {s}">{d}</span></div>' for a, b, c, d, s in ORD)
MENU = [("rapport", "Tableau de bord"), ("panier", "Commandes"), ("prix", "Produits"), ("personne", "Clients"),
        ("boite", "Stocks"), ("fichier", "Documents"), ("auto", "Automatisations")]
menu = "".join(f'<span class="{"on" if l == "Commandes" else ""}">{ico(i, 16, "#0A0A0A", 1.6)}{l}</span>' for i, l in MENU)
admin = ('<div class="adm"><div class="asd">' + LOGO_B + '<div class="amn">' + menu + '</div></div><div class="amain">'
         '<span class="ey">Espace de gestion</span><h3>Commandes</h3>'
         '<div class="kpis"><div><span>À traiter</span><b>7</b></div><div><span>En production</span><b>4</b></div><div><span>Expédiées ce mois</span><b>12</b></div></div>'
         '<div class="otb"><div class="oh"><span>N°</span><span>Client</span><span>Articles</span><span>Statut</span></div>' + orows + '</div></div></div>')
FN = [("prix", "Produits", "Gérer vos collections, tarifs et déclinaisons."), ("panier", "Commandes", "Suivre les commandes et leur avancement."),
      ("personne", "Clients", "Centraliser les coordonnées et historiques."), ("boite", "Stocks", "Gérer les disponibilités de vos articles."),
      ("fichier", "Documents", "Accéder aux factures et bons de livraison."), ("auto", "Automatisations", "Envoyer les confirmations et informations de suivi.")]
fn = "".join(f'<div class="fn">{ico(i, 26)}<div><b>{t}</b><span>{d}</span></div></div>' for i, t, d in FN)
P(f'''<section class="page">
  {mark()}
  {kick("04", "Notre proposition")}
  {T("Toute votre activité en ligne,<br>au même endroit.", size=60, style="position:absolute;left:120px;top:200px;width:900px")}
  <p class="lead3" style="position:absolute;left:120px;top:350px;width:760px;font-size:21px">Depuis votre espace d’administration, vous pourrez gérer votre boutique et suivre les différentes étapes de vos commandes.</p>
  <div class="fns" style="left:120px;top:460px;width:780px">{fn}</div>
  <p class="note3" style="left:120px;top:800px;width:760px">Une connexion directe avec vos fournisseurs pourra également être étudiée afin d’automatiser certaines mises à jour de catalogue ou de disponibilité. Cette intégration fera l’objet d’une étude complémentaire selon les possibilités techniques des fournisseurs.</p>
  {browser(990, 170, 890, 760, admin, "bralina.ch/admin")}
  <span class="mq" style="left:990px;top:950px">Maquette indicative · données fictives</span>
  {foot("Notre proposition", right=960)}
</section>''')

# 15 Le développement géographique : carte des cantons (data/ch-cantons.geojson, Code for Germany « click_that_hood »)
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
LEG = [("ne", "Canton de Neuchâtel"), ("fr", "Français"), ("bi", "Bilingue ou trilingue"), ("de", "Allemand"), ("it", "Italien")]
leg = "".join(f'<span><i style="background:{FILL[k]}"></i>{l}</span>' for k, l in LEG)
GEO = [("globe", "Trois langues", "Français · Allemand · Anglais"),
       ("google", "Une visibilité renforcée sur Google", "Optimisation des pages de prestations, des catégories de produits et de votre présence locale."),
       ("pin", "De nouvelles opportunités commerciales", "Permettre à une entreprise ou à un club qui ne connaît pas encore Bralina de découvrir vos prestations et de commander directement dans sa langue.")]
geo = "".join(f'<div class="fc">{ico(i, 30)}<div><b>{t}</b><span>{d}</span></div></div>' for i, t, d in GEO)
P(f'''<section class="page">
  {mark()}
  {kick("04", "Notre proposition")}
  {T("De Neuchâtel<br>à toute la Suisse.", style="position:absolute;left:120px;top:200px;width:760px")}
  <div class="body3 sm" style="left:120px;top:400px;width:660px">
    <p>Votre ambition est de développer votre activité au-delà de votre réseau actuel.</p>
    <p>Nous préparerons votre plateforme pour faciliter la découverte de Bralina dans les différentes régions que vous souhaitez atteindre.</p>
  </div>
  <div class="fcs" style="left:120px;top:590px;width:660px">{geo}</div>
  <div class="mapw" style="left:880px;top:200px">{chmap(940)}<div class="leg">{leg}</div></div>
  {foot("Notre proposition")}
</section>''')


# 15c Vos clients existants : boutiques de club et d'entreprise (image + texte)
P(imgtext("04", "Notre proposition", "gen-club.jpg", "Vendre davantage<br>à vos clients actuels.",
  ["Nous pouvons créer des boutiques dédiées à vos clubs partenaires, avec une sélection d’articles déjà personnalisés à leurs couleurs.",
   "Chaque membre accède à la boutique de son club, choisit ses équipements, sa taille, son nom et son numéro, puis commande et paie individuellement. Plus de listes à rassembler, plus de relances.",
   "Le même principe s’applique aux entreprises qui renouvellent leurs vêtements de travail ou équipent de nouveaux collaborateurs."],
  pull="Des commandes récurrentes, des partenaires plus fidèles et davantage de ventes auprès de votre clientèle actuelle.",
  bp="50% 50%", tsize=58) .replace("</h2>", '</h2><span class="pill" style="margin-top:22px;align-self:flex-start">Option · CHF 1’500.–</span>', 1))

# 15d Mesurer ce que l'investissement rapporte (page de texte + indicateurs)
KPI = ["Les nouveaux clients acquis.", "Les demandes de devis reçues.", "Les commandes passées en ligne.", "Le chiffre d’affaires de la boutique.",
       "La provenance géographique des clients.", "Les articles les plus commandés.", "La fréquence des commandes récurrentes."]
kpi = "".join(f'<div>{ico("mesure", 22, "#0A0A0A", 1.6)}<span>{k}</span></div>' for k in KPI)
P(f"""<section class="page">
  {mark()}
  {kick("04", "Notre proposition")}
  {T("Mesurer ce que<br>votre site<br>vous rapporte.", size=70, style="position:absolute;left:120px;top:200px;width:700px")}
  <p class="pull7" style="left:120px;bottom:170px;width:620px">Un site internet est un investissement. Vous devez pouvoir en mesurer le retour.</p>
  <div class="ed7" style="left:900px;top:210px;width:900px">
    <p class="lead7">Une fois la plateforme en ligne, vous saurez précisément ce qu’elle apporte à Bralina.</p>
    <div class="c1"><p>Nous installerons dès le lancement les outils qui suivent vos principaux indicateurs commerciaux. Vous les retrouverez dans un tableau de bord simple, sans avoir à devenir spécialiste du marketing.</p></div>
    <div class="kp7">{kpi}</div>
    <div class="c1"><p>Ces chiffres indiquent ce qui fonctionne, les régions qui répondent et les prochains investissements à faire.</p></div>
  </div>
  {foot("Notre proposition")}
</section>""")

# 15b Ce que le site apporte à Bralina
GAIN = [("personne", "Plus de demandes", "Les entreprises et les clubs qui vous découvrent trouvent tout de suite vos réalisations, vos articles et le moyen de commander."),
        ("panier", "Des ventes, même atelier fermé", "Vos clients commandent et paient en ligne, le soir comme le week-end, par carte ou TWINT."),
        ("fichier", "Des commandes prêtes à produire", "Tailles, quantités, logo et emplacement arrivent en une seule fois. Moins d’allers-retours, moins d’erreurs."),
        ("auto", "Du temps rendu à l’atelier", "Confirmations, suivi et documents partent automatiquement. Vous vous concentrez sur la production."),
        ("globe", "De nouvelles régions", "Un site en français, en allemand et en anglais, préparé pour Google, pour être trouvé au-delà de votre réseau."),
        ("bouclier", "Un outil qui vous appartient", "Aucun abonnement de plateforme ni commission sur vos ventes. Votre boutique et vos données restent les vôtres.")]
gain = "".join(f'<div class="gn6">{ico(i, 36, "#0A0A0A", 1.5)}<b>{t}</b><span>{d}</span></div>' for i, t, d in GAIN)
P(f'''<section class="page">
  {mark()}
  {kick("04", "Notre proposition")}
  {T("Ce que votre nouveau site<br>apportera à Bralina.", size=64, style="position:absolute;left:120px;top:200px;width:1100px")}
  <p class="stmt" style="left:1180px;top:214px;width:620px;font-size:24px">Votre savoir-faire reste le même. Le site lui donne plus de portée et vous fait gagner du temps.</p>
  <div class="gns">{gain}</div>
  {foot("Notre proposition")}
</section>''')

# =====================================================================================
# 16 Notre expertise marketing — CLOWN.ART
SEC["Votre développement commercial"] = len(pages) + 1
CL = [("327 €", "Dépenses publicitaires"), ("1’045 €", "Ventes attribuées par Meta"), ("× 3,19", "Retour publicitaire")]
cl = "".join(f'<div class="bn"><span class="v">{a}</span><span class="c">{b}</span></div>' for a, b in CL)
P(f'''<section class="page">
  {mark()}
  {kick("05", "Votre développement commercial")}
  {T("Comment transformer<br>votre visibilité en ventes ?", size=62, style="position:absolute;left:120px;top:200px;width:820px")}
  <div class="body3 sm" style="left:120px;top:400px;width:700px">
    <p>Une fois votre plateforme opérationnelle, nous pourrons vous accompagner dans le développement de votre clientèle grâce à votre réseau existant, vos partenariats et des campagnes marketing ciblées.</p>
    <p>Chaque action pourra être mesurée afin d’identifier les investissements qui contribuent à votre chiffre d’affaires.</p>
  </div>
  <div class="climg" style="left:120px;top:620px;width:700px;height:330px;background-image:url(img/clown-produits.jpg)"><span class="cap">CLOWN.ART · Kit de dessin</span></div>
  <div class="panel3" style="left:940px">
    <div class="cl"><span class="pill dk">Une expérience concrète</span><b class="clt">CLOWN.ART</b><span class="cls">Campagne e-commerce Black Friday 2026</span></div>
    <div class="bns h">{cl}</div>
    <p class="clx">Pour chaque euro investi en publicité, Meta a attribué 3,19 € de ventes à la campagne.</p>
    <p class="src l">Campagne de vente du 1<sup>er</sup> au 5 décembre 2026. Résultats propres à CLOWN.ART, sans garantie de performance pour Bralina.</p>
  </div>
  {foot("Votre développement commercial", right=1020)}
</section>''')

# 17 Notre engagement
ACC = ["La préparation de votre stratégie de lancement.", "La définition des premières actions de communication.",
       "L’analyse des visites, des demandes et des commandes.", "Des recommandations pour développer vos ventes.", "Un bilan des trois premiers mois."]
acc = "".join(f'<div class="ck">{ico("check", 22, "#0A0A0A", 1.8)}<span>{a}</span></div>' for a in ACC)
P(f'''<section class="page">
  {mark()}
  {kick("05", "Votre développement commercial")}
  {T("Trois mois d’accompagnement<br>offerts.", size=66, style="position:absolute;left:120px;top:200px;width:900px")}
  <p class="lead3" style="position:absolute;left:120px;top:370px;width:760px;font-size:22px">Pour accompagner le lancement de votre nouvelle plateforme, nous intégrons à notre proposition une stratégie de lancement et trois mois de suivi marketing.</p>
  <span class="kick" style="left:120px;top:500px">Cet accompagnement comprend</span>
  <div class="cks" style="left:120px;top:535px;width:760px">{acc}</div>
  <p class="stmt" style="left:120px;top:850px;width:760px;font-size:24px">Nous restons à vos côtés pour vous aider à exploiter votre nouvel outil commercial.</p>
  <div class="panel3" style="left:1080px">
    <div class="big3"><span class="v">3</span><span class="c">mois de suivi marketing offerts</span></div>
    <div class="ex" style="top:620px"><div><b>Stratégie de lancement</b><em>Offerte</em></div>
      <div><b>Suivi marketing</b><em>3 mois offerts</em></div><div><b>Bilan</b><em>À trois mois</em></div></div>
    <p class="src l">Accompagnement offert avec la réalisation du projet. Les dépenses publicitaires et la gestion de campagnes payantes restent facultatives et font l’objet d’un accord séparé.</p>
  </div>
  {foot("Votre développement commercial", right=880)}
</section>''')

# 17b Un investissement pour les prochaines années (déclaration sur photo)
P(statement("05", "Votre développement commercial", "En résumé",
  "Un investissement pour les prochaines années de Bralina.",
  ["Vous avez consacré des années à développer votre savoir-faire, votre réseau et votre réputation. Notre ambition est de capitaliser sur ce que vous avez construit.",
   "Être découvert par de nouveaux clients. Vendre dans de nouvelles régions. Faciliter les commandes de vos partenaires. Libérer du temps pour votre équipe. <b>Faire de votre site une nouvelle source de chiffre d’affaires.</b>"],
  img="gen-fils.jpg"))

# =====================================================================================
# 18 Les étapes de réalisation
SEC["Notre méthode"] = len(pages) + 1
PH = [("Comprendre<br>et structurer", "Définition de vos besoins, de vos collections, de vos tarifs et du fonctionnement commercial de votre boutique."),
      ("Concevoir", "Création de l’identité visuelle du site et des maquettes des principales pages pour validation."),
      ("Développer", "Construction du site vitrine, de la boutique, du configurateur et de votre espace d’administration."),
      ("Tester<br>et lancer", "Vérification du parcours de commande, des paiements, des personnalisations et des traductions. Formation de votre équipe et mise en ligne."),
      ("Accompagner", "Déploiement de la stratégie de lancement et suivi des premières performances commerciales.")]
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
  {kick("06", "Notre méthode")}
  {T("Un projet construit<br>avec vous.", style="position:absolute;left:120px;top:200px;width:900px")}
  <div class="meth" style="left:120px;top:440px"><svg width="1700" height="{2*r+20}" viewBox="0 0 1700 {2*r+20}">{"".join(svg)}</svg>{cols}</div>
  <span class="mlab" style="left:{120+cx0+4*gap-140}px;top:404px">Après la mise en ligne</span>
  {foot("Notre méthode")}
</section>''')

# 19 Le calendrier
TASKS = [("Cadrage et organisation", 1, 2, 0), ("Design et validation des maquettes", 3, 4, 0),
         ("Développement du site vitrine", 5, 7, 1), ("Développement de la boutique", 5, 9, 1),
         ("Intégration du configurateur", 7, 10, 1), ("Traductions et référencement", 9, 11, 1),
         ("Tests et formation", 11, 11, 2), ("Mise en ligne", 12, 12, 2), ("Accompagnement commercial offert", 13, 15, 3)]
COLS = [f"S{i}" for i in range(1, 13)] + ["M1", "M2", "M3"]
gx, cw, GAPX = 740, 70, 24
colx = lambda i: gx + i * cw + (GAPX if i >= 12 else 0)
g = f'<div class="after" style="left:{colx(12)}px;width:{3*cw}px"></div><span class="afl" style="left:{colx(12)}px;width:{3*cw}px">Après lancement</span>'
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
  {kick("06", "Notre méthode")}
  {T("Douze semaines pour<br>donner vie à votre projet.", size=64, style="position:absolute;left:120px;top:200px;width:900px")}
  <p class="lead3" style="position:absolute;left:1100px;top:214px;width:700px;font-size:20px">Le calendrier définitif sera établi lors du démarrage du projet, en fonction de la disponibilité des contenus et des données fournisseurs.</p>
  {g}
  <div class="lg3 h" style="left:120px;top:{ym+4}px"><span><i class="p0"></i>Cadrer et concevoir</span><span><i class="p1"></i>Développer</span><span><i class="p2"></i>Tester et lancer</span><span><i class="p3"></i>Accompagner</span></div>
  {foot("Notre méthode")}
</section>''')

# =====================================================================================
# 20 Le détail de l'offre
SEC["Votre investissement"] = len(pages) + 1
COST = [("Cadrage et architecture", "Organisation, parcours et règles commerciales", "750.–"),
        ("Direction artistique et UX/UI", "Identité digitale et maquettes personnalisées", "1’800.–"),
        ("Site vitrine", "Prestations, atelier, réalisations et devis", "1’500.–"),
        ("Boutique e-commerce", "PrestaShop, catalogue, paiements et administration", "4’500.–"),
        ("Configurateur textile", "Personnalisation, aperçu et calcul des prix", "3’000.–"),
        ("Référencement et mesure", "Google, référencement naturel et suivi", "1’200.–"),
        ("Déploiement multilingue", "Français, allemand et anglais", "1’500.–")]
assert sum(int(m.replace("’", "").replace(".–", "")) for _, _, m in COST) == 14250
crows = "".join(f'<div class="cr3"><span class="n">0{k+1}</span><span><b>{a}</b><em>{b}</em></span><span class="a">{m}</span></div>' for k, (a, b, m) in enumerate(COST))
crows += '<div class="cr3 tt"><span></span><span><b>Investissement total</b></span><span class="a">14’250.–</span></div>'
INC = ["Mise en ligne et tests complets.", "Formation de votre équipe.", "Guide d’utilisation.",
       "Stratégie marketing de lancement offerte.", "Trois mois d’accompagnement marketing offerts."]
inc = "".join(f'<div>{ico("check", 20, "#FFFFFF", 1.8)}<span>{a}</span></div>' for a in INC)
P(f'''<section class="page">
  {mark()}
  {kick("07", "Votre investissement")}
  {T("Ce que comprend votre projet.", size=60, style="position:absolute;left:120px;top:200px;width:1100px")}
  <div class="cost3" style="left:120px;top:320px;width:1000px"><div class="ch3"><span>N°</span><span>Prestation</span><span>CHF</span></div>{crows}</div>
  <div class="panel3" style="left:1240px">
    <div class="tot"><span class="k">Investissement total</span><span class="v">CHF 14’250.–</span></div>
    <div class="inc"><span class="k">Également compris dans votre offre</span>{inc}</div>
  </div>
  {foot("Votre investissement", right=800)}
</section>''')

# 21 Les possibilités d'évolution
EVO = [("Boutique dédiée aux clubs", "CHF 1’500.–", "Une boutique personnalisée aux couleurs de vos clubs partenaires, permettant à chaque membre de commander directement ses équipements, avec son nom et son numéro.",
        "Un modèle réutilisable pour vos futurs partenariats sportifs.", None),
       ("Connexion aux fournisseurs", "Sur devis", "Étude et intégration éventuelle de systèmes permettant d’automatiser la mise à jour des produits, des tarifs et des disponibilités.", "", None),
       ("Maintenance et assistance", "CHF 1’200.– par année", "", "", ["Mises à jour techniques.", "Maintenance de sécurité.", "Contrôle des sauvegardes.",
        "Surveillance du fonctionnement de la boutique.", "Assistance technique selon le périmètre convenu."])]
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
  {T("Une plateforme qui évolue<br>avec votre entreprise.", size=64, style="position:absolute;left:120px;top:200px;width:1000px")}
  <p class="lead3" style="position:absolute;left:1100px;top:214px;width:700px;font-size:21px">Votre future plateforme pourra être enrichie progressivement selon vos besoins et le développement de votre activité.</p>
  <div class="evs">{"".join(evo(k, *e) for k, e in enumerate(EVO))}</div>
  {foot("Votre investissement")}
</section>''')

# 22 Les conditions
P(f'''<section class="page ink">
  <div class="half-r" style="left:1300px;background-image:url(img/bralina-ecusson-detail.jpg)"></div>
  {mark(True)}
  {kick("07", "Votre investissement", dark=True)}
  {T("Votre investissement.", dark=True, size=44, style="position:absolute;left:120px;top:200px")}
  <div class="hero22"><span class="v">CHF 14’250.–</span><span class="c">Pour la réalisation de votre plateforme digitale complète.</span></div>
  <div class="facts3" style="left:120px;top:500px;width:1060px">
    <div><span class="v">50 %</span><b>À la commande</b><span class="c">CHF 7’125.–</span></div>
    <div><span class="v">50 %</span><b>À la mise en ligne</b><span class="c">CHF 7’125.–</span></div>
    <div><span class="v">12 semaines</span><b>Délai prévisionnel</b><span class="c">Dès le démarrage</span></div>
  </div>
  <span class="kick dk" style="left:120px;top:715px">Les prochaines étapes</span>
  <div class="next3" style="left:120px;top:745px;width:1060px">
    <div><span>01</span>Validation de la proposition commerciale.</div>
    <div><span>02</span>Organisation de notre atelier de cadrage.</div>
    <div><span>03</span>Démarrage de la réalisation de votre plateforme.</div>
  </div>
  <p class="fine" style="left:120px;top:925px;width:1060px">Les frais d’hébergement, de domaine, de transactions, les éventuelles licences payantes, les productions photographiques et les développements complémentaires sont exclus du forfait. Aucun travail supplémentaire ne sera engagé sans votre accord préalable.</p>
  {foot("Votre investissement", dark=True, right=740, num=True)}
</section>''')

# 23 Conclusion
P(f'''<section class="page">
  {mark()}
  {T("Construisons ensemble<br>la prochaine étape<br>de Bralina.", size=76, style="position:absolute;left:120px;top:200px;width:980px")}
  <div class="body3 sm" style="left:120px;top:500px;width:760px">
    <p>Vous avez consacré des années à développer votre savoir-faire, votre réseau et votre réputation.</p>
    <p>Nous souhaitons aujourd’hui vous accompagner dans la prochaine étape de cette aventure, en mettant à votre disposition les outils et les compétences nécessaires au développement de votre entreprise.</p>
  </div>
  <p class="stmt" style="left:120px;top:730px;width:760px;font-size:26px">Merci pour votre confiance.</p>
  <div class="end23">
    <div><img class="sig" src="img/signature-diego.svg"><div class="signame">Diego Penaloza Lopez<span>Fondateur, Contrast</span></div></div>
    <div class="ct"><span>+41 78 964 97 32</span><span>info@contrast-marketing.ch</span><span>contrast-marketing.ch</span></div>
  </div>
  <div class="half-r" style="left:1080px;background-image:url(img/gen-aiguille.jpg);background-position:60% 50%"></div>
  {foot("Contrast × Bralina", right=880, num=False)}
</section>''')

# ---------- assemblage ----------
TT = len(pages)
toc = "".join(f'<div class="toc-r"><span class="n">0{i+2}</span><span class="tt">{s}</span><span class="p">{SEC[s]:02d}</span></div>' for i, s in enumerate(SECTIONS))
pages = [pg.replace("§TOC§", toc).replace("§PG§", f"{i+1:02d} / {TT}") for i, pg in enumerate(pages)]
CSS = "\n".join((HERE / f).read_text() for f in ("style.css", "v3.css", "v5.css"))
body = "\n".join(pages)
for ch in (":", ";", "?", "!", "%"):
    body = re.sub(r"(?<=[^\s>]) " + re.escape(ch), " " + ch, body)
body = body.replace("CHF ", "CHF ")
html = f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Contrast — Proposition commerciale · Bralina</title>
<style>{CSS}</style></head><body>{body}</body></html>'''
(HERE / "index.html").write_text(html)
print("ok", TT, "pages")
