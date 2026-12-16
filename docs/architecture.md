# Architecture ORYVANEO

Vue d’ensemble technique : cible formation Liora + état actuel du dépôt.

## Cible (pipeline Data Engineering)

```
DATAtourisme / sources
        │
        ▼
   Ingestion + ETL (Pandas)
        │
        ├──────────────► PostgreSQL (poi, run, itinerary)
        │
        └──────────────► Neo4j (POI, NEAR, distances)
                │
                ▼
        Clustering + TSP / plus court chemin
                │
                ├──────────────► MLflow (expériences)
                │
                ▼
           FastAPI (serving)
                │
                ▼
        Front + carte (Leaflet / MapLibre)
                │
                ▼
     CI · Compose · jobs · monitoring
```

Référence MVP : [`cdc/04-mvp.md`](cdc/04-mvp.md) · Roadmap : [`cdc/06-roadmap.md`](cdc/06-roadmap.md).

## État actuel (implémenté)

Application **MVC** FastAPI avec devis **fixtures** (pas encore d’ingestion réelle).

```
src/oryvaneo/
├── models/           # métier PackageQuote (Pydantic)
├── views/            # HTML / CSS / JS / assets
├── controllers/      # routes pages + API quote
├── app.py            # assemblage
├── etl/ · ingestion/ · ml/   # stubs chantiers futurs
├── domain/ · api/ · web/     # shims compatibilité
└── …
```

Détail couches : [`architecture-mvc.md`](architecture-mvc.md).

### Règles front

- **1 page HTML = 1 CSS + 1 JS**
- Libs tierces dans `views/static/libs/`
- Partials `header.html` / `footer.html` injectés via `js/shared/layout.js`

### Flux requête devis (démo)

```
Navigateur (js/models/api.js)
    → GET /api/v1/packages/quote
        → controllers/packages.py
            → models.build_demo_quote
                → JSON summary_dict
                    → pages results / detail
```

## Stack

| Couche | Actuel | Cible |
| --- | --- | --- |
| Langage | Python 3.11+ | idem |
| Serving | FastAPI + Uvicorn | idem |
| Modèles | Pydantic | + SQLAlchemy / Neo4j driver |
| Front | HTML/CSS/JS MVC | + carte |
| Qualité | Pytest, Ruff, GHA | + Bandit, couverture |
| Ops | CI lint/test | Compose, Airflow/cron, Prometheus, Grafana |
| ML | stubs | scikit-learn, OR-Tools, MLflow |

## Déploiement local

Voir [`guide-demarrage.md`](guide-demarrage.md).  
Point d’entrée : `uvicorn oryvaneo.app:app --reload`.

## Sécurité & éthique (formation)

- Pas de secrets dans Git
- Pas de scraping tarifaire non autorisé
- Prototype sans paiement
- Mentions source DATAtourisme dès les données réelles
- Pages légales présentes (stubs pédagogiques)
