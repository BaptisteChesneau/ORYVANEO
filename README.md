# ORYVANEO

**Voyagez plus loin, dépensez moins.**

Agence de voyages low cost intelligente. Le client indique son budget ; la plateforme recommande les meilleures combinaisons transport + hébergement (périmètre formation : Europe, départs France, 3–14 nuits). Prototype **sans réservation ni paiement réel**.

## Concept

- **Métier** : rendre le voyage accessible en réduisant transport et hébergement.
- **Data Engineering** : collecter, centraliser, transformer et exploiter des données tarifaires multi-sources pour scorer les offres sous contrainte de budget.
- **Fil rouge formation** : collecte → stockage → ML + MLflow → API / Docker → automatisation & monitoring.

Charte et identité visuelle : [`docs/brand/`](docs/brand/). Cahier des charges (brouillon) : [`docs/cahier-des-charges.md`](docs/cahier-des-charges.md).

## Structure du dépôt

```
src/oryvaneo/
  ingestion/   # connecteurs API / CSV
  etl/         # nettoyage, transformations
  ml/          # features, scoring, OR-Tools
  api/         # FastAPI (recommandations)
  web/         # front démo (à venir)
data/samples/  # fixtures légères (données réelles gitignored)
notebooks/     # explorations
docs/          # CDC, charte, brand
infra/         # Docker Compose, configs
tests/         # pytest
.github/workflows/  # CI
```

## Stack (prioritaire)

Python · Pandas · NumPy · PostgreSQL · SQLAlchemy · Alembic · Scikit-learn · MLflow · OR-Tools · FastAPI · Docker · GitHub Actions · Pytest · Ruff  
(Airflow, Prometheus/Grafana, PySpark selon besoins d’équipe.)

## Installation

Prérequis : Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

Vérification rapide :

```bash
ruff check .
pytest -q
```

## Contribution

1. Travailler sur une branche depuis `main`.
2. Respecter Ruff + tests avant ouverture de PR.
3. Ne jamais committer de secrets (clés API, `.env`) — utiliser `.env.example` uniquement.
4. Pas de scraping de sites tarifaires sans validation mentor + respect CGU.

## Licence / statut

Dépôt **privé** (formation). Usage commercial hors formation : disponibilité juridique du nom à confirmer.
