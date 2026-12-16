# Guide de démarrage

Installation, lancement local, tests et CI pour ORYVANEO.

## Prérequis

- Python **3.11+**
- `git`
- Navigateur moderne (Chrome / Firefox / Edge)

Optionnel plus tard : Docker, PostgreSQL, Neo4j (chantiers équipe E2-E3).

## Installation

```bash
git clone https://github.com/BaptisteChesneau/ORYVANEO.git
cd ORYVANEO
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

Vérification :

```bash
ruff check .
pytest -q
```

## Lancer le front démo (MVC)

```bash
uvicorn oryvaneo.app:app --reload --host 127.0.0.1 --port 8000
# équivalents :
python -m oryvaneo.app
oryvaneo-web
```

Ouvrir http://127.0.0.1:8000/

| Route | Description |
| --- | --- |
| `/` | Accueil - composition séjour |
| `/comment-ca-marche` | Explication du parcours |
| `/exemples` | Exemples de séjours |
| `/results?...` | Devis / itinéraire jour par jour |
| `/detail?...` | Détail d’une journée |
| `/mentions-legales` · `/rgpd` · `/cookies` | Pages légales (stubs) |
| `/partials/{name}` | Fragments header / footer |
| `/static/...` | CSS, JS, libs, assets |
| `/health` | Smoke JSON |
| `/api/v1/packages/quote` | Devis JSON (fixtures) |
| `/docs` | OpenAPI FastAPI (Swagger) |

## Architecture runtime

Point d’entrée : `oryvaneo.app:app`  
Assemblage MVC documenté dans [`architecture-mvc.md`](architecture-mvc.md).

Compatibilité : les modules `oryvaneo.web`, `oryvaneo.api`, `oryvaneo.domain` restent des **shims** vers MVC.

## Données

La démo utilise des **fixtures** Python (`models/package.py`).  
Pas de base de données requise pour lancer le front.

Données réelles (DATAtourisme, Postgres, Neo4j) : chantiers ouverts - voir [`cdc/06-roadmap.md`](cdc/06-roadmap.md) et [`avancement.md`](avancement.md).

## Tests

```bash
pytest -q
```

Couverture actuelle :

- smoke app / routes HTML
- domaine `PackageQuote` / calcul devis
- lint Ruff en CI

## CI

Workflow : `.github/workflows/ci.yml`

Sur `push` / `pull_request` vers `main` :

1. Python 3.11
2. `pip install -e ".[dev]"`
3. `ruff check .`
4. `pytest -q`

## Secrets

Ne jamais committer de clés API ni de `.env`.  
Utiliser `.env.example` uniquement (quand présent).  
Scraping sites tarifaires : **interdit** sans validation mentor + CGU.

## Dépannage rapide

| Symptôme | Piste |
| --- | --- |
| `ModuleNotFoundError: oryvaneo` | Relancer `pip install -e ".[dev]"` dans le venv |
| Port 8000 occupé | Changer `--port` ou tuer le process |
| CSS / logo absents | Vérifier `oryvaneo.views` package-data dans `pyproject.toml` |
| Favicon 404 | Connu - polish à faire (voir avancement bloc C) |
