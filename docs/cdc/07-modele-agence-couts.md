# Modèle agence - transport + activités + itinéraire

> Décision Baptiste (2026-12-15) : le code doit **anticiper** un positionnement type **agence de voyage** (coût transport + activités) **et** se démarquer via l’optimisation d’itinéraire.

## Logique métier (comme une agence)

Un devis séjour classique combine souvent :
1. **Transport** aller-retour (train / car / vol low-cost)  
2. **Activités** (musées, visites guidées, dégustations…)  
3. Parfois hébergement (P1 / hors cœur actuel si non priorisé)

ORYVANEO reprend **1 + 2** dès la démo, avec un 4ᵉ bloc différenciant :
4. **Jours optimisés** (clustering + ordre) + **km évités** visibles

**Parcours cible :** espace client (séjours sauvegardés), comme les concurrents.  
**Différenciation :** **prix volontairement bas** vs freemium du marché (pour valoriser le prix du service) + **services** d’optimisation (jours / km) + devis transport + activités lisible.  
**Paiement / réservation réelle :** hors cœur V1 formation (devis informatif d’abord).

## Contrat code (déjà posé)

| Couche | Emplacement |
| --- | --- |
| Modèle Pydantic | `src/oryvaneo/domain/package.py` |
| API | `GET /api/v1/packages/quote` |
| Front | Home → devis (transport/activités/total) → jour |

Champs coûts : `transport_eur`, `activities_eur`, `total_eur` + `walk_km_saved_vs_naive`.

## USP vs agences classiques & apps

| Acteur | Manque typique | ORYVANEO |
| --- | --- | --- |
| Agence traditionnelle | Peu d’optimisation spatiale transparente | Km évités + jours cohérents |
| Wanderlog / Maps | Coût transport AR rarement dans le même devis POI | Devis transport + activités unifié |
| OTA | Boîte noire pricing | Pipeline data + sources citées |

## Suite technique

- Brancher tarifs transport réels (API rail / fixtures)  
- DATAtourisme pour POI ; prix activités quand disponibles / scrap autorisé  
- Hébergement optionnel en P1 si mentor OK  
