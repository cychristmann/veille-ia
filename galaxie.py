r"""Galaxie de la veille : les données de la vue 3D de l'app (vue « Galaxie »).

Une étoile par acteur ou produit de l'IA (entités du graphe du deuxième cerveau), avec
les articles qui le citent jour par jour, et des liens entre entités citées dans un même
article. La page (interface.html) règle ensuite la plage de dates et recalcule tout.

    veilles des 4 sections -> entités citées (motifs du graphe) -> fusion des doublons
    -> 300 plus citées, liens de co-citation -> galaxie.json

Construite par publier.py (donnees/galaxie.json) et servie par interface.py (/api/galaxie).
Lancement seul : uv run python galaxie.py   (écrit galaxie.json dans le dossier courant)
"""

import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import paris

VEILLES = Path(__file__).parent / "veilles"
SECTIONS = ("fr", "us", "cn", "dev", "sec")
MAX_ENTITES = 300
MAX_LIENS = 900
MIN_LIEN = 2  # articles en commun pour tracer un lien

# Doublons du graphe (une même chose sous deux noms) : le second devient le premier.
FUSIONS = {"AI Agents": "Agents IA", "AI agents": "Agents IA", "China": "Chine",
           "OpenAI Codex": "Codex", "Google Gemini": "Gemini", "Anthropic Claude": "Claude"}


def _jours() -> list[str]:
    fichier = re.compile(r"veille-ia-(fr|us|cn|dev)-(\d{4}-\d{2}-\d{2})\.json$")
    return sorted({m.group(2) for f in VEILLES.glob("veille-ia-*.json") if (m := fichier.search(f.name))})


def _termes(motifs: dict) -> dict[str, list[str]]:
    """Les noms (en minuscules) de chaque entité, d'après le graphe, pour le pré-tri."""
    g = paris._lire(paris.GRAPHE) or {"nodes": []}
    termes = {}
    for n in g["nodes"]:
        if n.get("label") in motifs:
            termes[n["label"]] = [t.casefold() for t in {n["label"], *n.get("variantes", [])} if len(t) >= 3]
    # Sans noms connus, pas de pré-tri : le motif complet décide seul.
    return {nom: termes.get(nom) or [""] for nom in motifs}


def construire() -> dict:
    jours = _jours()
    motifs = {n: m for n, m in paris.entites().items() if not paris._hors_jeu(n)}
    articles = []  # (n° du jour, section, article)
    for i, j in enumerate(jours):
        for code in SECTIONS:
            f = VEILLES / f"veille-ia-{code}-{j}.json"
            if not f.exists():
                continue
            try:
                v = json.loads(f.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            for t in v.get("themes", []):
                for a in t.get("articles", []):
                    articles.append((i, code, a))

    # Entités citées par chaque article (après fusion des doublons). Pré-tri rapide : un des
    # noms de l'entité apparaît-il dans le texte ? Le motif complet (mots entiers) ne sert
    # qu'ensuite (80 s sans ce pré-tri pour 22 jours, et la durée croît avec l'historique).
    termes = _termes(motifs)
    cites, par_article = defaultdict(set), []
    for k, (_, _, a) in enumerate(articles):
        texte = f"{a.get('titre', '')} {a.get('titre_fr') or ''} {a.get('resume') or ''}"
        bas = texte.casefold()
        trouves = {FUSIONS.get(n, n) for n, m in motifs.items()
                   if any(t in bas for t in termes[n]) and m.search(texte)}
        par_article.append(trouves)
        for n in trouves:
            cites[n].add(k)

    gardees = sorted(cites, key=lambda n: (-len(cites[n]), n))[:MAX_ENTITES]
    garde = set(gardees)
    liens = Counter()
    for trouves in par_article:
        t = sorted(trouves & garde)
        for x in range(len(t)):
            for y in range(x + 1, len(t)):
                liens[(t[x], t[y])] += 1
    liens = [(a, b, n) for (a, b), n in liens.most_common() if n >= MIN_LIEN][:MAX_LIENS]

    # Le pilote : paris en cours et rubriques éphémères (passées ou ouverte).
    paris_en_cours = {p["entite"]: p["enonce"] for p in paris.charger()["paris"] if p["statut"] == "en_cours"}
    rubriques = {}
    try:
        etat = json.loads((Path(__file__).parent / "pilote" / "etat.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        etat = {}
    for s in etat.get("sections_passees", []):
        rubriques[s["entite"]] = (f"rubrique éphémère du {s['depuis'][8:10]}/{s['depuis'][5:7]} "
                                  f"au {s.get('fin', '')[8:10]}/{s.get('fin', '')[5:7]}")
    if etat.get("section_ephemere"):
        rubriques[etat["section_ephemere"]["entite"]] = "rubrique éphémère ouverte en ce moment"

    utiles = sorted({k for n in gardees for k in cites[n]})
    numero = {k: i for i, k in enumerate(utiles)}
    return {
        "jours": jours,
        # [titre, média, lien, n° du jour, note, section]
        "articles": [[articles[k][2].get("titre_fr") or articles[k][2].get("titre", ""),
                      articles[k][2].get("source", ""), articles[k][2].get("lien", ""),
                      articles[k][0], articles[k][2].get("note"), articles[k][1]] for k in utiles],
        "noeuds": [{"id": n, "a": sorted(numero[k] for k in cites[n]),
                    **({"pari": paris_en_cours[n]} if n in paris_en_cours else {}),
                    **({"rubrique": rubriques[n]} if n in rubriques else {})} for n in gardees],
        "liens": [{"source": a, "target": b, "n": n} for a, b, n in liens],
    }


if __name__ == "__main__":
    import time
    debut = time.perf_counter()
    d = construire()
    Path("galaxie.json").write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{len(d['jours'])} jours, {len(d['noeuds'])} entités, {len(d['liens'])} liens, "
          f"{len(d['articles'])} articles en {time.perf_counter() - debut:.1f} s")
