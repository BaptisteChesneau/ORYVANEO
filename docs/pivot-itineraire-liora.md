# Pivot projet - sujet Liora « Itinéraire de vacances »

> Baptiste (2026-12-15) : recommencer après retour école, puis **reprendre la suite pour gagner du temps**.  
> Sources : `docs/liora/`.  
> CDC Partie 1 : `docs/cdc/`.

## Décisions actées (défauts pour avancer)

| # | Décision | Choix |
| --- | --- | --- |
| 1 | Sujet catalogue | **Itinéraire de vacances** |
| 2 | Marque | **ORYVANEO** repositionné (itinéraire intelligent) - slogan budget à revoir |
| 3 | PR #3 front budget | **Ne pas merger** - fermeture manuelle recommandée |
| 4 | Problématique MVP | **Journées cohérentes (clustering)** + **ordre de visite / plus court chemin** |
| 5 | Équipe | 3-4 pers. (process vœux Liora) - composition encore ouverte |

## Écart majeur

| | **Ancien ORYVANEO** | **Cible Liora** |
| --- | --- | --- |
| Problème | Budget → transport + hébergement | POI + durée → **itinéraire optimisé** |
| Données | Amadeus / tarifs | **DATAtourisme** + scraping thèmes / horaires |
| Stockage | PostgreSQL | PostgreSQL **+ Neo4j** |
| ML | Scoring prix | **Clustering** + TSP / plus court chemin + **MLflow** |
| Front | Home budget / résultats | **Carte** jour par jour + API |

## Réutilisation

| Garder | Refondre / abandonner |
| --- | --- |
| Scaffold Python, CI, FastAPI | CDC & front budget-first |
| Charte océan / lagon / soleil, logo B | Maquettes Figma budget |
| Habitude Docker / monitoring | Cœur métier Amadeus |

## Suite

1. Livrables Partie 1 → `docs/cdc/`  
2. Refonte `docs/project-context.md` + `docs/cahier-des-charges.md`  
3. Technique (étapes 7-12) après validation mentor du CDC  
