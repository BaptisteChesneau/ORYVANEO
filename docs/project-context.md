# ORYVANEO - Contexte du projet

## Identité

| Élément | Décision |
| --- | --- |
| Nom | **ORYVANEO** (voyage + neo) |
| Sujet catalogue Liora | **Itinéraire de vacances** |
| Secteur | Tourisme et Data Engineering |
| Positionnement | Planificateur d’itinéraires intelligent + devis transparent (prix bas) |
| Mission | Partir sans trop dépenser, avec un programme jour par jour réaliste |
| Innovation | Clustering, plus court chemin, DATAtourisme, MLflow |
| Valeurs | Accessibilité, transparence, économie, preuve data |
| Marché initial | Europe |
| Départs | France |
| Séjours | 3 à 14 nuits (périmètre formation) |

## Pivot Liora (décision actée)

| | Ancien (budget-first) | Cible Liora |
| --- | --- | --- |
| Problème | Budget → transport + hébergement | POI + durée → **itinéraire optimisé** |
| Données | Amadeus / tarifs | **DATAtourisme** (+ enrichissements autorisés) |
| Stockage | PostgreSQL | PostgreSQL **+ Neo4j** |
| ML | Scoring prix | **Clustering** + TSP / plus court chemin + **MLflow** |
| Front | Home budget | Devis + jours (+ **carte** cible) |

Brief : [`pivot-itineraire-liora.md`](pivot-itineraire-liora.md).

## Problématiques

**Métier :** Comment proposer un séjour clair (jours cohérents, trajets réduits, devis lisible) aux voyageurs qui veulent partir sans trop dépenser ?

**Data Engineering :** Comment collecter, stocker et exploiter des POI (DATAtourisme) pour calculer un itinéraire optimisé, le servir via API, et le rendre visible (front + métriques) ?

## Principe directeur (MVP)

Ville + durée + centres d’intérêt → journées clusterisées → ordre de visite optimisé → devis transport + activités (estimation) → preuve km évités.

Prototype **sans réservation ni paiement réel**.

## Contraintes formation (fil rouge)

1. Collecte (DATAtourisme, nettoyage)
2. Stockage (PostgreSQL + Neo4j)
3. Machine Learning + MLflow
4. Déploiement (API + Docker)
5. Automatisation et monitoring (CI tôt, monitoring ensuite)

Rendus intermédiaires à chaque étape. Rapport final, GitHub propre, soutenance.

## Slogans

| Type | Texte |
| --- | --- |
| Marque | **Voyagez plus loin, dépensez moins.** |
| Produit | **Itinéraire clair, devis transparent.** |

Détail : [`brand-identity.md`](brand-identity.md) · Produit : [`produit.md`](produit.md).

## Charte graphique

| Couleur | Hex | Rôle |
| --- | --- | --- |
| Océan | `#0E3A4F` | Hero, header, CTA primaire |
| Lagon | `#1FB8A8` | Accent, liens, succès |
| Soleil | `#F0A202` | Highlights budget / offres |
| Écume | `#E8F1F4` | Fond clair |
| Nuit | `#0B1C24` | Texte, footer |
| Blanc | `#FFFFFF` | Surfaces |

Typographies : **Sora** (titres), **Source Sans 3** (corps), **IBM Plex Mono** (prix / data).

## Logo

**B - Trajectoire** : `docs/brand/oryvaneo-logo-b-trajectoire.png` (et variantes).

## Dépôt GitHub

https://github.com/BaptisteChesneau/ORYVANEO (privé)

## Documentation

Index : [`docs/README.md`](README.md).  
CDC Partie 1 : [`cdc/`](cdc/).  
Ancien CDC budget (archive) : [`cahier-des-charges.md`](cahier-des-charges.md).

## Stack prioritaire (équipe 3-4)

Python · Pandas · Requests · PostgreSQL · Neo4j · Scikit-learn · MLflow · OR-Tools · FastAPI · Docker · GitHub Actions · Pytest · Ruff · (Airflow, Prometheus, Grafana selon besoins).

## Décisions

- [x] Sujet Liora Itinéraire de vacances
- [x] Marque ORYVANEO repositionnée
- [x] Slogan marque + produit
- [x] Palette + typographies
- [x] Logo B Trajectoire
- [x] Architecture MVC front démo
- [ ] Validation CDC mentor
- [ ] Composition équipe (fiches intro / groupe)
- [ ] Zone pilote figée (ex. Lyon)
- [ ] Accès / dump DATAtourisme opérationnel
