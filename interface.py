"""Interface graphique de la veille IA : une page web locale qui affiche les articles du jour.

Lancement : uv run python interface.py      (la page s'ouvre ; Ctrl+C pour arrêter)

N'utilise que la bibliothèque standard de Python : un petit serveur web sert la page
(interface.html) et trois adresses lues par la page :
    GET  /api/veilles                            -> les jours disponibles et leurs régions
    GET  /api/veille?region=fr&date=AAAA-MM-JJ   -> la veille d'une région un jour donné
                                                    (la plus récente sans date)
    POST /api/actualiser                         -> relance l'agent pour toutes les régions
    POST /api/chat                               -> question à l'agent du chat (chat.py)
    GET  /api/memoire                            -> feuilletons suivis (memoire.py)
    GET  /api/dossiers?date=AAAA-MM-JJ           -> dossiers du rédacteur en chef (redacteur.py)
    GET  /api/analyse?date=AAAA-MM-JJ            -> « ce qui change » : agent interprète (interprete.py)
    GET  /api/paris                              -> paris du pilote (paris.py)
    GET  /api/briefing                           -> texte du dernier briefing du matin (briefing.py)
    GET  /api/galaxie                            -> données de la vue 3D Galaxie (galaxie.py)
    GET  /lib/3d-force-graph.min.js              -> bibliothèque 3D de la vue Galaxie (pwa/lib)
    GET  /api/pilote                             -> journaux du pilote automatique (pilote.py)
    GET  /api/sante                              -> bilan de santé des dernières nuits (sante.py)
    GET  /api/consommation                       -> tokens Groq / Gemini consommés par jour (consommation.py)
    GET  /api/index                              -> tous les articles de l'historique (recherche)
    GET  /api/tendances                          -> tendances de la semaine (tendances.py)
    POST /api/tendances/actualiser               -> relance l'agent tendances
    GET  /api/sources                            -> sources suivies et propositions
    POST /api/sources/chercher                   -> lance l'agent de découverte de sources
    POST /api/sources/decision                   -> ajouter / refuser / retirer une source
"""

import argparse
import json
import re
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from dotenv import load_dotenv

import chat
import consommation
import memoire
import redacteur
import paris
import pilote
import sante
import securite
import sources
import tendances
from agent import CODE_EPHEMERE, DOSSIER_RAPPORTS, REGIONS, REGIONS_PERMANENTES, lancer_veilles

PAGE = Path(__file__).parent / "interface.html"
NOMBRE_ARTICLES = 50
HEURES = 24

# Une seule veille (et une seule recherche de sources) à la fois : deux clics rapides
# ne doivent pas lancer deux collectes.
VEILLE_EN_COURS = threading.Lock()
RECHERCHE_EN_COURS = threading.Lock()
CHAT_EN_COURS = threading.Lock()  # une question à la fois : la limite Groq est par minute
MAX_CORPS = 10_000  # taille maximale d'une requête POST acceptée
MAX_CORPS_CHAT = 30_000  # le chat envoie aussi les échanges précédents
MAX_QUESTION = 1_000  # caractères


def etat_sources() -> dict:
    """Ce que la page affiche : sources intégrées, ajoutées, et propositions en attente."""
    donnees = sources.charger()
    return {
        "integrees": {code: sorted(REGIONS[code].flux_medias) for code in REGIONS_PERMANENTES},
        "ajoutees": {
            code: [{"nom": nom, "flux": url, "domaine": sources._domaine(url)}
                   for nom, url in donnees["ajoutees"].get(code, {}).items()]
            for code in REGIONS_PERMANENTES
        },
        "propositions": donnees["propositions"],
        "nombre_refusees": len(donnees["refusees"]),
    }


FORMAT_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
NOM_FICHIER = re.compile(r"veille-ia-(?P<region>[a-z]+)-(?P<date>\d{4}-\d{2}-\d{2})\.json")


def _fichiers_veille() -> list[tuple[str, str, Path]]:
    """(date, région, fichier) de chaque veille, de la plus récente à la plus ancienne."""
    trouves = []
    for fichier in DOSSIER_RAPPORTS.glob("veille-ia-*.json"):
        m = NOM_FICHIER.fullmatch(fichier.name)
        # « sujet » : section éphémère du pilote, gardée dans l'historique après sa fermeture.
        if m and (m["region"] in REGIONS or m["region"] == CODE_EPHEMERE):
            trouves.append((m["date"], m["region"], fichier))
    return sorted(trouves, reverse=True)


def liste_veilles() -> list[dict]:
    """Un élément par jour, avec un résumé de chaque région disponible ce jour-là."""
    jours: dict[str, dict] = {}
    for date, region, fichier in _fichiers_veille():
        try:
            donnees = json.loads(fichier.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue  # fichier abîmé : on l'ignore plutôt que de casser la liste
        jours.setdefault(date, {"date": date, "regions": {}})["regions"][region] = {
            "genere_a": donnees.get("genere_a"),
            "nombre_articles": donnees.get("nombre_articles", 0),
            "nombre_themes": len(donnees.get("themes", [])),
            "titre": donnees.get("titre_section"),
        }
    return list(jours.values())


def index_recherche() -> list[dict]:
    """Tous les articles de toutes les veilles, allégés, pour la recherche dans l'historique."""
    entrees = []
    for date, region, fichier in _fichiers_veille():
        try:
            donnees = json.loads(fichier.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        for theme in donnees.get("themes", []):
            for a in theme.get("articles", []):
                entrees.append({
                    "date": date, "region": region, "theme": theme.get("nom", ""),
                    "titre": a.get("titre", ""), "titre_fr": a.get("titre_fr", ""),
                    "source": a.get("source", ""), "lien": a.get("lien", ""), "note": a.get("note"),
                })
    return entrees


def lire_dossiers(date: str) -> dict | None:
    if not FORMAT_DATE.fullmatch(date or ""):  # format strict : pas de « ../ »
        return None
    try:
        return json.loads(redacteur.fichier_dossiers(date).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


DOSSIER_ANALYSES = Path(__file__).parent / "cerveau" / "analyses"


def lire_analyse(date: str) -> dict | None:
    if not FORMAT_DATE.fullmatch(date or ""):  # format strict : pas de « ../ »
        return None
    try:
        return json.loads((DOSSIER_ANALYSES / f"analyse-{date}.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def lire_tendances() -> dict | None:
    try:
        return json.loads(tendances.FICHIER_TENDANCES.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def lire_veille(region: str, date: str | None = None) -> dict | None:
    """Veille d'une région un jour donné, ou sa plus récente si date est None."""
    if region not in REGIONS and region != CODE_EPHEMERE:
        return None
    if date is None:
        fichiers = [f for _, r, f in _fichiers_veille() if r == region]
        fichier = fichiers[0] if fichiers else None
    else:
        # Format strict : empêche de remonter dans les dossiers avec « ../ ».
        if not FORMAT_DATE.fullmatch(date):
            return None
        fichier = DOSSIER_RAPPORTS / f"veille-ia-{region}-{date}.json"
    if fichier is None or not fichier.is_file():
        return None
    return json.loads(fichier.read_text(encoding="utf-8"))


class Gestionnaire(BaseHTTPRequestHandler):
    def _hote_autorise(self) -> bool:
        # Refuse les requêtes adressées sous un autre nom (protection « DNS rebinding »).
        port = self.server.server_address[1]
        return self.headers.get("Host") in {f"127.0.0.1:{port}", f"localhost:{port}"}

    def _repondre(self, code: int, contenu: bytes, type_contenu: str, entetes: dict | None = None) -> None:
        self.send_response(code)
        self.send_header("Content-Type", type_contenu)
        for nom, valeur in (entetes or {}).items():
            self.send_header(nom, valeur)
        self.send_header("Content-Length", str(len(contenu)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(contenu)

    def _json(self, code: int, donnees: dict) -> None:
        self._repondre(code, json.dumps(donnees, ensure_ascii=False).encode("utf-8"),
                       "application/json; charset=utf-8")

    def do_GET(self) -> None:
        if not self._hote_autorise():
            return self._json(403, {"erreur": "Hôte non autorisé"})
        adresse = urlsplit(self.path)
        if adresse.path == "/":
            # Même politique de sécurité que le site publié (securite.py), en en-tête HTTP.
            page = PAGE.read_text(encoding="utf-8")
            self._repondre(200, page.encode("utf-8"), "text/html; charset=utf-8",
                           {"Content-Security-Policy": securite.entete_locale(page),
                            "X-Content-Type-Options": "nosniff"})
        elif adresse.path == "/api/veilles":
            self._json(200, {"veilles": liste_veilles()})
        elif adresse.path == "/api/sources":
            self._json(200, etat_sources())
        elif adresse.path == "/api/memoire":
            self._json(200, memoire.charger_memoire())
        elif adresse.path == "/api/dossiers":
            date = parse_qs(adresse.query).get("date", [""])[0]
            self._json(200, lire_dossiers(date) or {"vide": True})
        elif adresse.path == "/api/paris":
            self._json(200, paris.historique())
        elif adresse.path == "/api/galaxie":
            import galaxie
            self._json(200, galaxie.construire())
        elif adresse.path == "/lib/3d-force-graph.min.js":
            fichier = Path(__file__).parent / "pwa" / "lib" / "3d-force-graph.min.js"
            self._repondre(200, fichier.read_bytes(), "text/javascript; charset=utf-8")
        elif adresse.path == "/api/briefing":
            import briefing
            self._json(200, briefing.dernier_briefing() or {"vide": True})
        elif adresse.path == "/api/pilote":
            self._json(200, {"jours": pilote.historique()})
        elif adresse.path == "/api/sante":
            self._json(200, {"jours": sante.historique()})
        elif adresse.path == "/api/consommation":
            self._json(200, {"jours": consommation.historique()})
        elif adresse.path == "/api/analyse":
            date = parse_qs(adresse.query).get("date", [""])[0]
            self._json(200, lire_analyse(date) or {"vide": True})
        elif adresse.path == "/api/index":
            self._json(200, {"articles": index_recherche()})
        elif adresse.path == "/api/tendances":
            self._json(200, lire_tendances() or {"vide": True})
        elif adresse.path == "/api/veille":
            parametres = parse_qs(adresse.query)
            date = parametres.get("date", [None])[0]
            veille = lire_veille(parametres.get("region", ["fr"])[0], date)
            if veille is None:
                self._json(200 if date is None else 404, {"vide": True})
            else:
                self._json(200, veille)
        else:
            self._json(404, {"erreur": "Page introuvable"})

    def do_POST(self) -> None:
        # L'en-tête X-Veille oblige le navigateur à demander une autorisation préalable
        # pour toute requête venant d'un autre site : une page piégée ne peut donc pas
        # déclencher de veille (et consommer ton quota Groq) à ta place.
        if not self._hote_autorise() or self.headers.get("X-Veille") != "1":
            return self._json(403, {"erreur": "Requête refusée"})
        if self.path == "/api/sources/chercher":
            return self._chercher_sources()
        if self.path == "/api/sources/decision":
            return self._decider_source()
        if self.path == "/api/tendances/actualiser":
            return self._actualiser_tendances()
        if self.path == "/api/chat":
            return self._chat()
        if self.path != "/api/actualiser":
            return self._json(404, {"erreur": "Page introuvable"})
        if not VEILLE_EN_COURS.acquire(blocking=False):
            return self._json(409, {"erreur": "Une veille est déjà en cours."})
        try:
            print("Veille en cours (toutes les régions)…")
            etats = lancer_veilles(list(REGIONS), NOMBRE_ARTICLES, HEURES)
            print("Veille terminée.")
            self._json(200, {"regions": {e["region"]: len(e["articles"]) for e in etats}})
        except Exception as exc:  # réseau, quota Groq… : on l'affiche dans la page
            self._json(500, {"erreur": f"{type(exc).__name__} : {exc}"})
        finally:
            VEILLE_EN_COURS.release()

    def _chercher_sources(self) -> None:
        if not RECHERCHE_EN_COURS.acquire(blocking=False):
            return self._json(409, {"erreur": "Une recherche de sources est déjà en cours."})
        try:
            print("Recherche de nouvelles sources…")
            etat = sources.chercher()
            print("Recherche terminée.")
            self._json(200, {**etat_sources(), "nouvelles": len(etat.get("propositions", []))})
        except Exception as exc:
            self._json(500, {"erreur": f"{type(exc).__name__} : {exc}"})
        finally:
            RECHERCHE_EN_COURS.release()

    def _chat(self) -> None:
        try:
            longueur = int(self.headers.get("Content-Length", "0"))
            if not 0 < longueur <= MAX_CORPS_CHAT:
                raise ValueError("Requête vide ou trop grande.")
            corps = json.loads(self.rfile.read(longueur))
            question = str(corps["question"]).strip()
            historique = corps.get("historique", [])
            if not question or len(question) > MAX_QUESTION:
                raise ValueError(f"La question doit faire entre 1 et {MAX_QUESTION} caractères.")
            if not isinstance(historique, list):
                raise ValueError("Historique invalide.")
        except (ValueError, KeyError, TypeError) as exc:
            return self._json(400, {"erreur": str(exc)})
        if not CHAT_EN_COURS.acquire(blocking=False):
            return self._json(409, {"erreur": "Une question est déjà en cours."})
        try:
            self._json(200, chat.repondre(question, [m for m in historique if isinstance(m, dict)]))
        except Exception as exc:  # quota Groq, réseau…
            self._json(500, {"erreur": f"{type(exc).__name__} : {exc}"})
        finally:
            CHAT_EN_COURS.release()

    def _actualiser_tendances(self) -> None:
        if not RECHERCHE_EN_COURS.acquire(blocking=False):
            return self._json(409, {"erreur": "Un agent est déjà en cours."})
        try:
            print("Analyse des tendances…")
            resultat = tendances.analyser()
            print("Tendances terminées.")
            self._json(200, resultat)
        except SystemExit as exc:
            self._json(400, {"erreur": str(exc)})
        except Exception as exc:
            self._json(500, {"erreur": f"{type(exc).__name__} : {exc}"})
        finally:
            RECHERCHE_EN_COURS.release()

    def _decider_source(self) -> None:
        try:
            longueur = int(self.headers.get("Content-Length", "0"))
            if not 0 < longueur <= MAX_CORPS:
                raise ValueError("Requête vide ou trop grande.")
            corps = json.loads(self.rfile.read(longueur))
            message = sources.decider(str(corps["domaine"]), str(corps["decision"]))
        except (ValueError, KeyError, TypeError) as exc:  # JSON invalide, domaine inconnu…
            return self._json(400, {"erreur": str(exc)})
        self._json(200, {**etat_sources(), "message": message})

    def log_message(self, format: str, *args) -> None:
        pass  # pas de ligne dans le terminal à chaque requête


def main() -> None:
    parser = argparse.ArgumentParser(description="Interface de la veille IA.")
    parser.add_argument("--port", type=int, default=8000, help="port local (défaut : 8000)")
    args = parser.parse_args()

    load_dotenv()
    # 127.0.0.1 : la page n'est accessible que depuis cet ordinateur.
    serveur = ThreadingHTTPServer(("127.0.0.1", args.port), Gestionnaire)
    adresse = f"http://127.0.0.1:{args.port}/"
    print(f"Interface de veille : {adresse}  (Ctrl+C pour arrêter)")
    webbrowser.open(adresse)
    try:
        serveur.serve_forever()
    except KeyboardInterrupt:
        print("\nArrêt.")
    finally:
        serveur.server_close()


if __name__ == "__main__":
    main()
