# API ORYVANEO

Documentation des endpoints exposés par l’application FastAPI (`oryvaneo.app`).

Base locale : `http://127.0.0.1:8000`  
OpenAPI interactive : `/docs` · ReDoc : `/redoc`

## Santé

### `GET /health`

```json
{
  "status": "ok",
  "service": "oryvaneo-web",
  "architecture": "mvc"
}
```

## Devis séjour (démo)

### `GET /api/v1/packages/quote`

Contrôleur : `controllers/packages.py`  
Modèle : `models/package.py` → `build_demo_quote` / `PackageQuote.summary_dict()`

Calcule un **devis type agence** (transport AR + activités) avec jours optimisés (fixtures).  
**Pas de réservation ni paiement réel.**

#### Query params

| Param | Type | Défaut | Description |
| --- | --- | --- | --- |
| `city` | string | `lyon` | Ville pilote |
| `days` | int 1-7 | dérivé du schedule | Nombre de jours |
| `interest` | string | `culture` | Centre d’intérêt |
| `from` | string | `PAR` | Code départ (alias `from_code`) |
| `depart_at` | string ISO | optionnel | Date+heure départ |
| `return_at` | string ISO | optionnel | Date+heure retour |

#### Exemple

```bash
curl -s 'http://127.0.0.1:8000/api/v1/packages/quote?city=lyon&days=4&interest=culture&from=PAR' | python -m json.tool
```

#### Réponse (schéma logique)

```json
{
  "city": "lyon",
  "city_label": "…",
  "city_postal": "…",
  "days": 4,
  "interest": "culture",
  "from_code": "PAR",
  "from_label": "…",
  "from_postal": "…",
  "schedule": {
    "depart_at": "…",
    "return_at": "…"
  },
  "transport": {
    "mode": "train",
    "origin": "…",
    "destination": "…",
    "label": "…",
    "price_eur": 0,
    "duration_hours": 0,
    "depart_at": "…",
    "return_at": "…"
  },
  "costs": {
    "transport_eur": 0,
    "activities_eur": 0,
    "total_eur": 0,
    "currency": "EUR"
  },
  "optimization": {
    "walk_km_total": 0,
    "walk_km_saved_vs_naive": 0,
    "clustering": true,
    "shortest_path_per_day": true
  },
  "datatourisme_cited": true,
  "booking_enabled": false,
  "day_plans": [
    {
      "day": 1,
      "title": "…",
      "walk_km": 0,
      "order_optimized": true,
      "activities": [],
      "activities_total_eur": 0,
      "visit_minutes": 0
    }
  ]
}
```

#### Contrat métier

| Champ | Sens |
| --- | --- |
| `costs.*` | Devis lisible transport + activités |
| `optimization.walk_km_saved_vs_naive` | USP : km évités vs parcours naïf |
| `datatourisme_cited` | Mention source (cible réelle post-ingestion) |
| `booking_enabled` | Toujours `false` en formation |

## Pages HTML (contrôleur vues)

Servies par `controllers/pages.py` - hors schéma OpenAPI (`include_in_schema=False`).

| Route | Fichier vue |
| --- | --- |
| `/` | `views/pages/index.html` |
| `/results` | `results.html` |
| `/detail` | `detail.html` |
| `/comment-ca-marche` | `comment-ca-marche.html` |
| `/exemples` | `exemples.html` |
| `/mentions-legales` | `mentions-legales.html` |
| `/rgpd` | `rgpd.html` |
| `/cookies` | `cookies.html` |
| `/partials/{name}` | `views/partials/{name}` |

## Endpoints prévus (roadmap, non implémentés)

| Endpoint | Epic | Rôle |
| --- | --- | --- |
| `POST /api/v1/itinerary` | E4-E5 | Clustering + TSP sur POI réels |
| Auth / sessions | E9 | Espace client |
| Jobs ingestion | E1 / E10 | Refresh DATAtourisme |

Voir [`cdc/04-mvp.md`](cdc/04-mvp.md) et [`cdc/06-roadmap.md`](cdc/06-roadmap.md).

## Versioning

- Préfixe actuel : `/api/v1`
- App version OpenAPI : voir `create_app()` dans `app.py` (ex. `0.3.0`)
- Package Python : `pyproject.toml` (`0.1.0` - à aligner en équipe)
