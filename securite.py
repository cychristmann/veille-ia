"""Politique de sécurité du contenu (CSP) de l'app, commune au site publié et à l'app locale.

Le navigateur refuse tout ce qui n'est pas listé : seuls les scripts écrits dans la page
(identifiés par leur empreinte SHA-256) et ceux du site lui-même (bibliothèque 3D de la vue
Galaxie), les données du site et les images de YouTube et d'Apple sont autorisés. Si un
titre piégé réussissait à injecter du code, le navigateur refuserait de l'exécuter.

- publier.py la place dans une balise <meta> (GitHub Pages n'envoie pas d'en-têtes).
- interface.py l'envoie en en-tête HTTP, avec en plus frame-ancestors 'none' (impossible
  en <meta>) : aucun autre site ne peut afficher l'app locale dans un cadre invisible.
"""

import base64
import hashlib
import re

CSP = (
    "default-src 'none'; "
    "script-src {empreintes} 'self'; "  # 'self' : la bibliothèque 3D de la vue Galaxie (lib/)
    "style-src 'unsafe-inline'; "  # styles écrits dans la page (aucun code exécutable)
    "img-src 'self' https://i.ytimg.com https://*.mzstatic.com; "
    "media-src 'self' blob:; "  # briefing audio (lu depuis le cache, hors connexion)
    "connect-src 'self'; "
    "manifest-src 'self'; "
    "worker-src 'self'; "
    "base-uri 'none'; "
    "form-action 'none'"
)


def politique(page: str) -> str:
    """La CSP de cette page : l'empreinte de chacun de ses scripts écrits dans la page."""
    scripts = re.findall(r"<script>(.*?)</script>", page, flags=re.DOTALL)
    assert scripts and "<script " not in page, "script inattendu : la CSP ne le couvrirait pas"
    empreintes = " ".join(
        f"'sha256-{base64.b64encode(hashlib.sha256(s.encode('utf-8')).digest()).decode()}'"
        for s in scripts
    )
    return CSP.format(empreintes=empreintes)


def entete_locale(page: str) -> str:
    """CSP de l'app locale, envoyée en en-tête HTTP (permet frame-ancestors)."""
    return politique(page) + "; frame-ancestors 'none'"
