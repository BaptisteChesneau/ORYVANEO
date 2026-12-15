# UX - pointeurs Library

Les livrables UX (zoning → prototype) vivent dans la **Cursor Project Library** (priorité), pas dans ce dépôt produit.

| Livrable | Chemin Library (`/cursor/stores/self/`) |
| --- | --- |
| Zoning desktop + mobile | `docs/ux-zoning.md` |
| Wireframes basse fidélité | `media/ux/wireframes/` |
| Maquettes haute fidélité | `media/ux/mockups/` |
| Prototype cliquable | `media/ux/prototype/index.html` |
| Handoff Figma | `docs/ux-figma-handoff.md` |
| Index UX | `media/ux/README.md` |

## Front produit (repo)

Le front démo versionné vit dans `src/oryvaneo/web/` (FastAPI + static).

```bash
pip install -e ".[dev]"
uvicorn oryvaneo.web.app:app --reload --port 8000
```

→ http://127.0.0.1:8000/

## Ouvrir le prototype Library

Dans la Library :

```bash
cd media/ux/prototype
python3 -m http.server 8765
```

Puis ouvrir http://127.0.0.1:8765/ - parcours Home → Résultats → Détail (données fictives budget).

Charte et logo : `docs/brand-identity.md`, `docs/brand/`.
