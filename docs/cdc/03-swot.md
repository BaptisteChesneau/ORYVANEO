# 3 - Analyse SWOT (problématique itinéraire)

> Une slide / une page : forces, faiblesses, opportunités, menaces **de la problématique**, pas de toute l’entreprise.  
> Contexte : startup / équipe formation ORYVANEO positionnée tourisme data.

## Matrice

| **Forces** | **Faiblesses** |
| --- | --- |
| Problème clair et démontrable (carte + métriques) | Qualité / fraîcheur POI hétérogène |
| Stack DE standard (Postgres, Neo4j, ML, API) alignée Liora | Équipe 3-4, charge forte (sujet 9,5/10) |
| Données ouvertes DATAtourisme (légalité relative) | Peu de différenciation UX vs Maps / Wanderlog au jour 1 |
| Optimisation mesurable (trajet, clusters) | Horaires / durées souvent manquants |
| Charte & marque déjà posées | Pas encore d’entretiens terrain réels |

| **Opportunités** | **Menaces** |
| --- | --- |
| Enrichir (météo, accessibilité, modes doux) | Dépendance licence / schéma DATAtourisme |
| Partenariats offices de tourisme (démo) | Concurrents grand public gratuits |
| RSE : moins de trajets inutiles = sobriété | Scraping bloqué / contentieux CGU |
| Réutiliser Neo4j + clustering pour d’autres villes | Quotas / coûts cloud si mal cadrés |
| Fil rouge formation = justification technique forte | Scope creep (budget, résa, social) |

## Lecture RSE / inclusive

- **Inclusive :** UX lisible, pas de compte forcé, alternatives texte à la carte.  
- **Environnement :** objectif implicite = réduire kilométrage inutile intra-séjour.  
- **Éthique data :** sources citées, pas de revente de profils.

## Pistes à développer (lien MVP / roadmap)

1. Zone pilote limitée (1 ville / région) pour maîtriser la qualité.  
2. Pipeline de fraîcheur + monitoring dérive POI.  
3. Explicabilité : montrer *pourquoi* un ordre de journée (distance économisée).  
4. Grille accessibilité (post-MVP P1).  
