# ORYVANEO

**Voyagez plus loin, dépensez moins.**  
Produit : **Itinéraire clair, devis transparent.**

Planificateur d’itinéraires de vacances intelligent (sujet Liora).  
Le voyageur choisit une ville, une durée et ses envies ; ORYVANEO propose un parcours **jour par jour**, un ordre de visite qui réduit les trajets, et un **devis** transport + activités. Prototype **sans réservation ni paiement réel**.

## Documentation complète

→ **[`docs/README.md`](docs/README.md)** (index : CDC, architecture, API, produit, marque, démarrage).

| Entrée rapide | Lien |
| --- | --- |
| Guide de démarrage | [`docs/guide-demarrage.md`](docs/guide-demarrage.md) |
| CDC Liora (Partie 1) | [`docs/cdc/`](docs/cdc/) |
| Architecture MVC | [`docs/architecture-mvc.md`](docs/architecture-mvc.md) |
| API | [`docs/api.md`](docs/api.md) |
| Avancement | [`docs/avancement.md`](docs/avancement.md) |
| Charte | [`docs/brand-identity.md`](docs/brand-identity.md) |

## Concept

- **Métier** : itinéraire réaliste + devis lisible, prix du service volontairement bas.
- **Data Engineering** : DATAtourisme → Postgres / Neo4j → clustering + plus court chemin → API / front → MLflow & ops.
- **Fil rouge formation** : collecte → stockage → ML + MLflow → API / Docker → automatisation & monitoring.

## Structure du dépôt

```
src/oryvaneo/
  models/        # métier (PackageQuote, …)
  views/         # pages HTML, partials, static
  controllers/   # routes pages + API
  app.py         # assemblage MVC
  etl/ ingestion/ ml/   # stubs chantiers équipe
  domain/ api/ web/     # shims compatibilité
data/samples/
docs/            # documentation intégrale
tests/
.github/workflows/
```

## Stack (prioritaire)

Python · Pandas · NumPy · PostgreSQL · Neo4j · Scikit-learn · MLflow · OR-Tools · FastAPI · Docker · GitHub Actions · Pytest · Ruff  
(Airflow, Prometheus/Grafana selon besoins d’équipe.)

## Installation

Prérequis : Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
ruff check .
pytest -q
```

## Front démo (local)

Architecture **MVC** : `models/` · `views/` · `controllers/`.

```bash
uvicorn oryvaneo.app:app --reload --host 127.0.0.1 --port 8000
# ou : python -m oryvaneo.app  |  oryvaneo-web
```

→ http://127.0.0.1:8000/

| Route | Page |
| --- | --- |
| `/` | Accueil (composition séjour) |
| `/comment-ca-marche` | Comment ça marche |
| `/exemples` | Exemples de séjours |
| `/results?...` | Devis / itinéraire |
| `/detail?...` | Détail d’une journée |
| `/api/v1/packages/quote` | Devis JSON (fixtures) |
| `/health` | Smoke JSON |

Charte : Océan / Lagon / Soleil · Sora / Source Sans 3 / IBM Plex Mono · logo B Trajectoire.

## Contribution

Voir [`docs/contribution.md`](docs/contribution.md).

1. Branche depuis `main`.
2. Ruff + tests verts.
3. Pas de secrets dans Git.
4. Pas de scraping tarifaire non autorisé.
5. **Ne pas merger sans Baptiste** (règle actuelle).

## Licence / statut

Dépôt **privé** (formation). Usage commercial hors formation : disponibilité juridique du nom à confirmer.
