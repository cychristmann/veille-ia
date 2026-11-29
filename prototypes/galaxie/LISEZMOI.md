# Galaxie de la veille (prototype three.js)

Vue 3D du deuxième cerveau : une étoile par acteur ou produit de l'IA (taille = articles
qui le citent, couleur = section principale, orange = pari ou rubrique du pilote), liens
entre entités citées ensemble, plage de dates à deux curseurs, fiche par entité.

Pas encore intégrée à l'app : c'est un prototype (données figées).

```bash
uv run python prototypes/galaxie/donnees_galaxie.py prototypes/galaxie 2026-11-29   # écrit galaxie.json
cd prototypes/galaxie && uv run python -m http.server 8766                          # puis ouvrir galaxie.html
```

`galaxie.html` est écrit pour être publié comme page Claude (sans `<html>`/`<head>`) : il
s'ouvre aussi tel quel dans un navigateur. Bibliothèque : 3d-force-graph 1.73.4 (jsDelivr).
