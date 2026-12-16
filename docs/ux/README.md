# UX - pointeurs

Les livrables UX détaillés (zoning, handoff, prompts) sont versionnés sous `docs/` :

| Livrable | Chemin |
| --- | --- |
| Zoning | [`../ux-zoning.md`](../ux-zoning.md) |
| Questions produit | [`../ux-product-questions.md`](../ux-product-questions.md) |
| Handoff Figma | [`../ux-figma-handoff.md`](../ux-figma-handoff.md) |
| Prompt Figma | [`../figma-prompt.md`](../figma-prompt.md) |
| Exports / media | store projet `media/ux/` |

## Front produit (repo)

Front démo MVC : `src/oryvaneo/views/` (pages, partials, static) + `controllers/` + `app.py`.

```bash
pip install -e ".[dev]"
uvicorn oryvaneo.app:app --reload --port 8000
```

→ http://127.0.0.1:8000/

Parcours : Home → Résultats → Détail (fixtures devis).  
Charte et logo : [`../brand-identity.md`](../brand-identity.md), [`../brand/`](../brand/).
