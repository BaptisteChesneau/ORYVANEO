# 2 - Veille technologique et réglementaire

> ≥ 3 solutions existantes (+/−), besoins d’infra, sources & cadre légal.

## 2.1 Caractéristiques du problème (grille de recherche)

- Optimisation d’ordre de visite (TSP / plus court chemin)  
- Regroupement spatial (clustering géographique)  
- Catalogue POI riche et géolocalisé  
- Affichage carte jour par jour  
- Contraintes horaires / durée (variante)  
- Données ouvertes tourisme FR (DATAtourisme)

## 2.2 Solutions existantes (analyse)

### A - Google Maps / My Maps

| | |
| --- | --- |
| **Quoi** | Listes de lieux, trajets, partage |
| **+** | Couverture mondiale, UX connue, trafic temps réel |
| **−** | Pas d’optimisation multi-jours automatique ; pas de clustering « séjour » ; données propriétaire |
| **Pertinence** | Concurrent UX ; on s’inspire de la carte, pas du modèle data |

### B - Wanderlog / Roadtrippers / Komoot (planificateurs)

| | |
| --- | --- |
| **Quoi** | Plan jour par jour, drag & drop, parfois suggestions |
| **+** | Parcours métier proche ; mobile ; partage groupe |
| **−** | Boîte noire ; peu de transparence algo ; data propriétaire ; hors stack DE formation |
| **Pertinence** | Benchmark fonctionnalités MVP (carte + jours) |

### C - Recherche / open-source (OSRM, OR-Tools, Neo4j GDS, scikit-learn)

| | |
| --- | --- |
| **Quoi** | Routage, TSP, clustering, graphes |
| **+** | Reproductible, documenté, adapté fil rouge DE |
| **−** | Pas un produit voyage clé en main ; intégration à construire |
| **Pertinence** | **Cœur technique** du projet formation |

### Synthèse

S’inspirer de **B** pour le parcours utilisateur, s’appuyer sur **C** pour l’implémentation, se différencier de **A/B** par **transparence data** (DATAtourisme + métriques d’optimisation visibles).

**Benchmark marché détaillé (concurrents réels + USP) :** [`02b-concurrents-marche.md`](02b-concurrents-marche.md).

## 2.3 Articles / pistes techniques (à citer en rapport)

- Clustering géographique pour planifier un séjour urbain (littérature / blogs data)  
- Métaheuristiques / OR-Tools pour TSP asymétrique avec fenêtres horaires  
- Neo4j Graph Data Science : plus court chemin, communautés spatiales  

*Datation : vérifier millésime des sources au moment du rapport final.*

## 2.4 Besoins d’infrastructure de données

| Couche | Besoin | Option retenue (cible) |
| --- | --- | --- |
| Collecte | Batch POI + enrichissements | Scripts Python + (plus tard) Airflow |
| Brute / staging | Fichiers CSV/JSON versionnés ou object local | `data/` + volumes Docker |
| Relationnel | Référentiel POI, utilisateurs démo, runs | **PostgreSQL** |
| Graphe | Arêtes distances / itinéraires | **Neo4j** |
| Features / ML | Expériences clustering | **MLflow** + artefacts |
| Serving | API itinéraire + dashboard carte | **FastAPI** + Dash/Streamlit/front léger |
| Ops | CI, métriques, logs | GitHub Actions, Prometheus/Grafana |

Volumes formation : dizaines de milliers de POI max sur une zone pilote (ex. une métropole / région) - pas de big data pétabyte.

## 2.5 Cadre réglementaire

| Texte / règle | Impact |
| --- | --- |
| **RGPD** | Pas de tracking perso invasif en V1 ; pas de compte obligatoire ; logs API sans PII |
| **Licence DATAtourisme** | Respect attribution / conditions de réutilisation ; citer la source |
| **CGU scraping** | Scraping complémentaire uniquement si autorisé / robots.txt + validation mentor ; sinon se limiter aux champs DATAtourisme |
| **Accessibilité / handicap** | Prendre en compte dans UX (contrastes, alternatives) et process recrutement (grille Liora) |
| **RSE** | Préférer modes doux dans le scoring trajet (marche / transit) quand la donnée le permet - piste post-MVP |

## 2.6 Anticipation d’évolution

- Ouverture progressive d’API tourisme européennes  
- Durcissement des règles de scraping / AI Act (documentation des modèles)  
- Attentes utilisateurs sur accessibilité et sobriété numérique  
