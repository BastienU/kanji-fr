"""Génère les données de radicaux, composants et exemples, puis les injecte dans index.html.

Sources (licence CC BY-SA 4.0, voir README) :
- kanjium (https://github.com/mvf/kanjium) : data/source_files/kanjidict.txt, elements.txt, radicals.txt, radicals_variants.txt, phonetics.txt
- KANJIDIC2 (EDRDG) : kanjidic2.xml, pour la liste des kanji usuels et les sens en français

Les kanji de 2e année (sens, composition, histoire) sont écrits à la main dans tools/annee2.txt ;
leurs lectures viennent de KANJIDIC2.

Usage : python tools/build_data.py <dossier kanjium/data/source_files> <chemin kanjidic2.xml>
"""
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

GRADE1 = "一右雨円王音下火花貝学気九休玉金空月犬見五口校左三山子四糸字耳七車手十出女小上森人水正生青夕石赤千川先早草足村大男竹中虫町天田土二日入年白八百文木本名目立力林六"

# Composant, sens acceptés, forme complète, position, explication
COMPONENTS = [
	("氵", "eau", "水", "à gauche", "Trois gouttes d'eau. Les kanji qui l'ont parlent souvent de liquides : mer, étang, nager, laver."),
	("亻", "personne;humain;homme", "人", "à gauche", "Une personne debout, de profil. Annonce souvent une action ou un état humain."),
	("扌", "main", "手", "à gauche", "La main réduite à gauche. Annonce un geste : porter, frapper, pousser, prendre."),
	("訁", "parole;mot;dire;langage", "言", "à gauche", "La parole à gauche : parler, lire, raconter, langue."),
	("辶", "avancer;marcher;route;chemin;mouvement", "辵", "en bas à gauche, qui porte le reste", "Un chemin qui file sous le kanji. Annonce un déplacement : route, proche, loin, passer."),
	("艹", "herbe;plante", "艸", "en haut", "Deux pousses d'herbe. Annonce une plante : fleur, herbe, thé, feuille."),
	("⺼", "chair;corps;viande", "肉", "à gauche ou en bas", "Il ressemble à 月 (lune), mais c'est la chair. Dans les kanji du corps (poitrine, bras, cerveau), ce n'est pas la lune !"),
	("釒", "métal;or", "金", "à gauche", "Le métal à gauche : fer, cuivre, aiguille, argent."),
	("忄", "cœur;sentiment", "心", "à gauche", "Le cœur debout à gauche. Annonce un sentiment : peur, oubli, hâte."),
	("心", "cœur;sentiment;esprit", "", "en bas (ou seul)", "Le cœur posé en bas : penser, sentiment, volonté. Debout à gauche, il devient 忄."),
	("⻖", "colline;butte;talus", "阜", "à gauche", "Une colline en escalier. Attention : la même forme à droite (⻏) veut dire village !"),
	("⻏", "village;ville;cité", "邑", "à droite", "La même forme que ⻖, mais à droite : c'est le village. La position change tout."),
	("刂", "couteau;épée;sabre", "刀", "à droite", "Deux traits verticaux : un couteau rangé debout. Annonce couper, partager, graver."),
	("⺮", "bambou", "竹", "en haut", "Deux tiges de bambou en haut. Annonce un objet en bambou : pinceau, boîte, réponse, plan."),
	("攵", "frapper;action;taper", "攴", "à droite", "Une main qui tient un bâton. Annonce une action volontaire : enseigner, compter, gouverner."),
	("灬", "feu", "火", "en bas", "Quatre points comme des braises sous une marmite : le feu en bas."),
	("犭", "chien;animal;bête", "犬", "à gauche", "Le chien à gauche, puis tout animal : chat, renard, chasse."),
	("⻗", "pluie;météo", "雨", "en haut", "La pluie qui coiffe le kanji : neige, nuage, électricité, tonnerre."),
	("礻", "autel;dieu;divin;religion", "示", "à gauche", "Un autel stylisé. Annonce le religieux : dieu, prière, fête, bonheur."),
	("⺩", "joyau;bijou;pierre précieuse", "玉", "à gauche", "Il ressemble à 王 (roi), mais à gauche c'est le joyau 玉 qui a perdu son point."),
	("衤", "vêtement;habit", "衣", "à gauche", "Comme 礻 avec un point de plus : le vêtement. Un trait de différence, à bien regarder !"),
	("飠", "manger;nourriture", "食", "à gauche", "La nourriture à gauche : riz cuit, boire, repas."),
	("罒", "filet", "网", "en haut", "Un filet tendu, qui ressemble à un œil couché. Annonce prendre, attraper, compter, crime."),
	("宀", "toit;maison", "", "en haut", "Un toit avec une cheminée. Ce qui est dessous est à l'abri : maison, paix, client."),
	("冖", "couvercle;couverture", "", "en haut", "Un toit sans cheminée : un couvercle posé sur quelque chose."),
	("亠", "couvercle;chapeau;toit", "", "en haut", "Un point et un trait : un petit chapeau ou couvercle."),
	("广", "abri;bâtiment;hangar", "", "en haut à gauche, qui descend", "Un toit qui tombe sur le côté : un bâtiment ouvert (magasin, librairie, jardin)."),
	("疒", "maladie;malade", "", "en haut à gauche, qui descend", "Un lit de malade sous un toit. Annonce une maladie, une douleur."),
	("尸", "corps;cadavre;drapeau", "", "en haut à gauche, qui descend", "Un corps courbé, ou un drapeau. Se retrouve dans maison, étage, couche."),
	("彳", "aller;pas;marcher", "", "à gauche", "Comme 亻 avec un trait de plus : le pas, la marche, aller et venir."),
	("厂", "falaise;escarpement", "", "en haut à gauche, qui descend", "Une falaise : un trait en haut, une paroi qui descend."),
	("囗", "enclos;enceinte;frontière", "", "qui entoure", "Un enclos fermé qui entoure le reste : pays, jardin, encercler. Plus grand que 口 (bouche)."),
	("冂", "cadre;enclos ouvert;frontière", "", "qui entoure par le haut", "Un cadre ouvert par le bas."),
	("門", "porte;portail", "", "qui entoure", "Les deux battants d'une porte, qui encadrent le reste : entre, ouvrir, fermer, entendre (une oreille à la porte)."),
	("厶", "privé;soi;moi", "", "variable", "Une petite boucle refermée sur elle-même : ce qui est à soi, privé."),
	("頁", "tête;page", "", "à droite", "Une tête sur un corps. Annonce une partie de la tête ou un sujet : visage, tête, sujet, question."),
	("隹", "oiseau", "", "à droite", "Un petit oiseau à queue courte."),
	("冫", "glace;froid", "", "à gauche", "Deux gouttes gelées : une goutte d'eau de moins que 氵, c'est la glace. Froid, geler."),
	("巾", "tissu;étoffe;serviette", "", "variable", "Une pièce de tissu qui pend : chapeau, rideau, carnet."),
	("戈", "hallebarde;lance;arme", "", "à droite", "Une hallebarde avec son crochet. Annonce la guerre, l'arme : guerre, combattre, devenir."),
]

# Sens français des radicaux sans traduction utilisable dans KANJIDIC2
RADICAL_FR = {"一": "un", "二": "deux", "八": "huit", "十": "dix", "乙": "crochet", "丨": "trait vertical", "冂": "cadre", "艸": "herbe", "气": "vapeur", "囗": "enclos", "凵": "récipient ouvert", "巛": "rivière", "川": "rivière", "儿": "jambes", "玉": "joyau", "工": "travail, outil", "干": "sec, bouclier", "子": "enfant", "木": "arbre", "月": "lune", "夕": "soir", "目": "œil", "人": "personne", "日": "soleil, jour", "穴": "trou", "止": "s'arrêter", "白": "blanc", "立": "se tenir debout", "力": "force", "文": "texte, motif"}

# Même composant écrit avec un autre point de code dans les données
ALIASES = {"辶": {"辶", "\ufa66", "⻌", "⻍"}, "⺩": {"⺩", "王"}, "訁": {"訁", "言"}, "釒": {"釒", "金"}, "飠": {"飠", "食", "𩙿"}}

# Lectures trop rares pour être affichées
RARE_READINGS = {"メエトル"}

TYPES = {"Pictograph": "Pictogramme : le dessin d'une chose", "Ideograph": "Idéogramme simple : un symbole abstrait", "Compound ideograph": "Idéogramme composé : le sens vient des parties", "Phono-semantic compound": "Composé sens + son : une partie donne le sens, l'autre la prononciation"}


# Lit un fichier texte séparé par des tabulations
def rows(path):
	return [l.rstrip("\n").split("\t") for l in open(path, encoding="utf8")]


# Lit les kanji écrits à la main pour un niveau : kanji | sens | composition | histoire
def read_level(path):
	out = []
	for line in open(path, encoding="utf8"):
		if line.strip() and not line.startswith("#"):
			k, sens, comp, story = [x.strip() for x in line.split("|")]
			out.append((k, sens, comp, story))
	return out


# Met en forme les lectures KANJIDIC2 : okurigana entre parenthèses, sans préfixes ni suffixes, en nombre limité
def readings(char, kind, limit):
	out = []
	for r in char.iter("reading"):
		t = r.text
		if r.get("r_type") != kind or "-" in t or t in RARE_READINGS:
			continue
		t = re.sub(r"\.(.+)$", r"(\1)", t)
		if t not in out:
			out.append(t)
	return "・".join(out[:limit]) or "—"


# Construit la liste des composants et les informations des kanji de 1re année
def main(src, xml_path):
	src = Path(src)
	kd = {r[0]: r for r in rows(src / "kanjidict.txt")}
	el = {r[0]: r for r in rows(src / "elements.txt")}
	rv = {r[0]: r for r in rows(src / "radicals_variants.txt")}
	rd = {r[0]: r for r in rows(src / "radicals.txt")}
	fr, grade, joyo, chars = {}, {}, [], {}
	for c in ET.parse(xml_path).getroot().iter("character"):
		k = c.findtext("literal")
		chars[k] = c
		fr[k] = [m.text for m in c.iter("meaning") if m.get("m_lang") == "fr"]
		g = c.findtext("misc/grade")
		if g and int(g) <= 8:
			joyo.append(k)
	for k in joyo:
		m = re.search(r"\((\d)\w\w grade of primary", kd.get(k, [""] * 13)[12])
		grade[k] = int(m.group(1)) if m else 7
	level2 = read_level(Path(__file__).resolve().parent / "annee2.txt")
	missing = [k for k in joyo if grade.get(k) == 2 and k not in {x[0] for x in level2}]
	if missing or len(level2) != 160:
		sys.exit(f"2e année incomplète : {len(level2)} kanji, manquants {''.join(missing)}")
	site = GRADE1 + "".join(x[0] for x in level2)
	data2 = [[k, sens, readings(chars[k], "ja_on", 3), readings(chars[k], "ja_kun", 4), comp, story] for k, sens, comp, story in level2]
	freq = lambda k: int(kd[k][15]) if k in kd and kd[k][15].isdigit() else 9999
	order = lambda k: (k not in site, grade.get(k, 9), freq(k))
	first_fr = lambda k: next((m for m in fr.get(k, []) if "radical" not in m), "")
	variants = {}
	for v, r in rv.items():
		variants.setdefault(r[1], []).append(v)

	# Choisit les exemples : kanji du site d'abord, puis par année et par fréquence
	def examples(cands, limit=8):
		out = []
		for k in sorted(set(cands), key=order):
			if first_fr(k):
				out.append([k, first_fr(k)])
			if len(out) == limit:
				break
		return out

	comps = []
	for c, sens, base, pos, expl in COMPONENTS:
		meta = rv.get(c) or rd.get(c)
		name = meta[4].split("・")[0] if meta else ""
		forms = ALIASES.get(c, {c})
		parts = lambda k: set(el[k][6].split(",")) if k in el else set()
		by_rad = [k for k in joyo if k in kd and (kd[k][2] in forms or (not kd[k][2] and kd[k][1] in forms)) and k != c and k != base]
		if base:
			by_rad = [k for k in by_rad if kd[k][2] in forms and parts(k) & forms]
		by_part = [k for k in joyo if parts(k) & forms and k != c and k != base]
		ex = examples(by_rad) if len(by_rad) >= 4 or base else examples(by_rad + by_part)
		comps.append([c, sens, base, pos, name, expl, ex])

	info = {}
	for k in site:
		r = kd[k]
		rad, var = r[1], r[2]
		shown = var or rad
		comp_fr = next((x[1].split(";")[0] for x in COMPONENTS if x[0] == shown), "")
		rad_fr = comp_fr or RADICAL_FR.get(rad) or first_fr(rad)
		meta = rv.get(var) if var else rd.get(rad)
		name = meta[4].split("・")[0] if meta else ""
		phon = r[3] if r[5] == "Phono-semantic compound" and r[3] and r[3] != k else ""
		series = [x for x in joyo if x in kd and kd[x][3] == k and x != k] if r[3] == k else []
		forms = [k] + variants.get(k, [])
		used = [x for x in joyo if x in el and x != k and any(f in el[x][6].split(",") for f in forms) and x not in series]
		info[k] = {"r": shown, "rf": rad_fr, "rn": name, "own": rad == k, "p": phon, "pf": first_fr(phon) if phon else "", "t": TYPES.get(r[5], ""), "s": examples(series, 6), "in": examples(used), "v": [f for f in variants.get(k, []) if f in "".join(x[0] for x in COMPONENTS)]}
	return comps, info, data2


if __name__ == "__main__":
	comps, info, data2 = main(sys.argv[1], sys.argv[2])
	page = Path(__file__).resolve().parent.parent / "index.html"
	html = page.read_text(encoding="utf8")
	block = "// <données générées>\nconst COMP = " + json.dumps(comps, ensure_ascii=False) + ";\nconst INFO = " + json.dumps(info, ensure_ascii=False) + ";\nDATA[2] = " + json.dumps(data2, ensure_ascii=False) + ";\n// </données générées>"
	html, n = re.subn(r"// <données générées>.*?// </données générées>", lambda m: block, html, flags=re.S)
	if n != 1:
		sys.exit("Marqueurs « données générées » introuvables dans index.html")
	page.write_text(html, encoding="utf8")
	print(f"{len(comps)} composants, {len(data2)} kanji de 2e année, {len(info)} fiches enrichies")
