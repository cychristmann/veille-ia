"""Prépare galaxie.json pour le prototype 3D : entités actives sur 14 jours, liens, articles."""
import json
import sys
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, ".")
import interprete
import paris

SORTIE = Path(sys.argv[1])
FIN = sys.argv[2]
# Tout l'historique disponible (la page règle ensuite la plage de dates).
JOURS = sorted({f.stem[-10:] for f in Path("veilles").glob("veille-ia-*.json")
                if f.stem[10:13].rstrip("-") in ("fr", "us", "cn", "dev") and f.stem[-10:] <= FIN})
MAX_ENTITES, MAX_LIENS = 300, 900
SECTIONS = ("fr", "us", "cn", "dev")

# Thème (communauté) de chaque entité, d'après le graphe.
entites_graphe, _, _ = interprete.charger_mentions(FIN)
theme = {e["label"]: e["theme"] for e in entites_graphe.values()}

motifs = {n: m for n, m in paris.entites().items() if not paris._hors_jeu(n)}
articles = []  # (jour, section, article)
for j in JOURS:
    for code in SECTIONS:
        f = Path(f"veilles/veille-ia-{code}-{j}.json")
        if f.exists():
            v = json.loads(f.read_text(encoding="utf-8"))
            for t in v.get("themes", []):
                for a in t.get("articles", []):
                    articles.append((j, code, a))

cites = defaultdict(list)  # entité -> indices d'articles
par_article = []
for i, (j, code, a) in enumerate(articles):
    texte = f"{a.get('titre', '')} {a.get('titre_fr') or ''} {a.get('resume') or ''}"
    trouves = [n for n, m in motifs.items() if m.search(texte)]
    par_article.append(trouves)
    for n in trouves:
        cites[n].append(i)

gardees = sorted(cites, key=lambda n: -len(cites[n]))[:MAX_ENTITES]
garde = set(gardees)

liens = Counter()
for trouves in par_article:
    t = sorted(set(trouves) & garde)
    for x in range(len(t)):
        for y in range(x + 1, len(t)):
            liens[(t[x], t[y])] += 1
liens = [(a, b, n) for (a, b), n in liens.most_common() if n >= 2][:MAX_LIENS]

etat = json.loads(Path("pilote/etat.json").read_text(encoding="utf-8"))
paris_en_cours = {p["entite"]: p["enonce"] for p in paris.charger()["paris"] if p["statut"] == "en_cours"}
rubriques = {s["entite"]: f"rubrique éphémère du {s['depuis'][8:10]}/{s['depuis'][5:7]} au "
                          f"{s.get('fin', '')[8:10]}/{s.get('fin', '')[5:7]}"
             for s in etat.get("sections_passees", [])}
if etat.get("section_ephemere"):
    s = etat["section_ephemere"]
    rubriques[s["entite"]] = "rubrique éphémère ouverte"

# Articles cités par au moins une entité gardée : une seule liste, référencée par numéro.
utiles = sorted({i for n in gardees for i in cites[n]})
numero = {i: k for k, i in enumerate(utiles)}
liste = [[articles[i][2].get("titre_fr") or articles[i][2].get("titre", ""), articles[i][2].get("source", ""),
          articles[i][2].get("lien", ""), JOURS.index(articles[i][0]), articles[i][2].get("note"),
          articles[i][1]] for i in utiles]

noeuds = []
for n in gardees:
    noeuds.append({
        "id": n, "a": [numero[i] for i in cites[n]],
        **({"pari": paris_en_cours[n]} if n in paris_en_cours else {}),
        **({"rubrique": rubriques[n]} if n in rubriques else {}),
    })

SORTIE.mkdir(parents=True, exist_ok=True)
(SORTIE / "galaxie.json").write_text(json.dumps(
    {"jours": JOURS, "noeuds": noeuds, "liens": [{"source": a, "target": b, "n": n} for a, b, n in liens],
     "articles": liste, "total_articles": len(articles)}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(len(JOURS), "jours,", len(articles), "articles,", len(liste), "utiles,", len(noeuds), "entités,", len(liens), "liens")
print([(x["id"], len(x["a"])) for x in noeuds[:10]])
print("paris:", [x["id"] for x in noeuds if "pari" in x], "| rubriques:", [x["id"] for x in noeuds if "rubrique" in x])
