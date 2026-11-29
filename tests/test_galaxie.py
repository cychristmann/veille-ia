"""Vue Galaxie : construction des données (sans réseau ni IA)."""
import json
import re

import galaxie
import paris


def test_construire(tmp_path, monkeypatch):
    veilles = tmp_path / "veilles"
    veilles.mkdir()
    articles = [{"titre": "Nvidia et Anthropic signent un accord", "lien": "https://a/1", "note": 8},
                {"titre": "Nvidia publie ses résultats", "lien": "https://a/2", "note": 6},
                {"titre": "Les AI Agents d'Anthropic avec Nvidia", "lien": "https://a/3", "note": 7}]
    for jour in ("2026-11-28", "2026-11-29"):
        (veilles / f"veille-ia-us-{jour}.json").write_text(
            json.dumps({"themes": [{"articles": articles}]}), encoding="utf-8")
    graphe = tmp_path / "graph.json"
    graphe.write_text(json.dumps({"nodes": [{"label": n} for n in ("Nvidia", "Anthropic", "AI Agents")]}), encoding="utf-8")
    monkeypatch.setattr(galaxie, "VEILLES", veilles)
    monkeypatch.setattr(paris, "GRAPHE", graphe)
    monkeypatch.setattr(paris, "FICHIER", tmp_path / "paris.json")
    monkeypatch.setattr(paris, "_ENTITES", {n: re.compile(rf"(?<!\w){re.escape(n)}(?!\w)", re.I)
                                             for n in ("Nvidia", "Anthropic", "AI Agents")})
    d = galaxie.construire()
    noms = {n["id"]: n for n in d["noeuds"]}
    assert d["jours"] == ["2026-11-28", "2026-11-29"]
    assert "Agents IA" in noms and "AI Agents" not in noms  # doublon fusionné
    assert len(noms["Nvidia"]["a"]) == 6  # 3 articles × 2 jours
    assert {(l["source"], l["target"]) for l in d["liens"]} >= {("Anthropic", "Nvidia")}
    titre, media, lien, jour, note, section = d["articles"][0]
    assert section == "us" and jour in (0, 1) and lien.startswith("https://")


def test_infobulle_echappee():
    """L'infobulle de la bibliothèque 3D est du HTML : le nom d'entité doit être échappé."""
    from pathlib import Path
    for f in ("interface.html", "prototypes/galaxie/galaxie.html"):
        page = (Path(__file__).parent.parent / f).read_text(encoding="utf-8")
        assert ".nodeLabel((n) => `${echapper(n.id)}" in page and "${n.id}" not in page, f
