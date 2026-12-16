# Contribution

Conventions pour travailler sur ORYVANEO (équipe 3-4, dépôt privé formation).

## Branches & PR

1. Partir de `main` à jour (`git fetch origin main`).
2. Créer une branche descriptive (ex. `cursor/<sujet>-2030` pour les agents Cursor).
3. Commits clairs, messages en français ou anglais cohérents.
4. Ouvrir une PR vers `main`.
5. **Ne pas merger sans validation Baptiste** (règle projet actuelle, dont PR #4).

CI doit être verte (Ruff + Pytest) avant merge.

## Qualité

```bash
ruff check .
pytest -q
```

- Pas de secrets / `.env` commités
- Respecter la structure MVC et la règle **1 page = 1 CSS + 1 JS**
- Pas de tiret cadratin « - » dans les textes utilisateur / docs projet

## Structure à respecter

| Zone | Rôle |
| --- | --- |
| `src/oryvaneo/models/` | Métier |
| `src/oryvaneo/views/` | Présentation |
| `src/oryvaneo/controllers/` | Routes |
| `docs/` | Documentation (cet arbre) |
| `tests/` | Pytest |
| `data/samples/` | Fixtures légères uniquement |

## Documentation

Toute évolution notable (API, parcours, architecture) met à jour :

1. Le fichier section concerné sous `docs/`
2. [`docs/README.md`](README.md) si un nouvel index est nécessaire
3. [`docs/avancement.md`](avancement.md) si le statut d’un bloc change
4. Sync store projet si le livrable est aussi utilisé hors Git

## Review

- Préférer des PR petites et thématiques
- Joindre captures / liens de démo pour le front
- Mentionner les risques (CGU, clés API, scope)

## Contacts

- Dépôt : https://github.com/BaptisteChesneau/ORYVANEO
- Contact placeholder fiche : `contact@oryvaneo.fr`
- Fiche recrutement : [`fiche-annonce-equipe.md`](fiche-annonce-equipe.md)
