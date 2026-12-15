# ORYVANEO — Contexte du projet

## Identité

| Élément | Décision |
| --- | --- |
| Nom | **ORYVANEO** |
| Secteur | Tourisme et technologie |
| Positionnement | Agence de voyages low cost intelligente |
| Mission | Rendre le voyage accessible à tous |
| Innovation | Data Engineering et Machine Learning |
| Valeurs | Accessibilité, transparence, économie, innovation |
| Marché initial proposé | Europe |
| Départs | France |
| Séjours | 3 à 14 nuits (périmètre formation) |

## Problématiques

**Métier :** Comment permettre aux voyageurs disposant d’un budget limité de partir en vacances tout en réduisant au maximum leurs dépenses de transport et d’hébergement ?

**Data Engineering :** Comment collecter, centraliser, transformer et exploiter automatiquement des données tarifaires provenant de différentes plateformes afin de recommander les combinaisons de voyage les plus économiques ?

## Principe directeur

Le client indique son budget ; la plateforme trouve les meilleures combinaisons disponibles (transport + hébergement).

## Contraintes formation (fil rouge)

1. Collecte (API, scraping, CSV, nettoyage)
2. Stockage (relationnel / NoSQL, modélisation)
3. Machine Learning + MLflow
4. Déploiement (API + Docker)
5. Automatisation et monitoring (CI tôt, monitoring prod)

Rendus intermédiaires à chaque étape. Rapport final, GitHub propre, soutenance.

Prototype sans réservation ni paiement réel.

## Slogan (**retenu**)

**Voyagez plus loin, dépensez moins.**

Détail : `docs/brand-identity.md`.

## Charte graphique (**retenue** — cible budget)

| Couleur | Hex | Rôle |
| --- | --- | --- |
| Océan | `#0E3A4F` | Hero, header, CTA primaire |
| Lagon | `#1FB8A8` | Accent, liens, succès |
| Soleil | `#F0A202` | Highlights budget / offres |
| Écume | `#E8F1F4` | Fond clair |
| Nuit | `#0B1C24` | Texte, footer |
| Blanc | `#FFFFFF` | Surfaces |

Typographies : **Sora** (titres), **Source Sans 3** (corps), **IBM Plex Mono** (prix / data).  
Charte : `docs/brand-identity.md`.

## Logo (**retenu**)

**B — Trajectoire** : `docs/brand/oryvaneo-logo-b-trajectoire.jpg`  
(A et C archivés hors dépôt, store projet `media/brand/`.)

## Dépôt GitHub

https://github.com/BaptisteChesneau/ORYVANEO (privé)

## Cahier des charges

Brouillon actionnable : `docs/cahier-des-charges.md` (**à valider avec mentor**).

## Stack prioritaire (équipe 3–4)

Python, Requests, Beautiful Soup, Pandas, NumPy, PySpark, Airflow, PostgreSQL, SQLAlchemy, Alembic, Scikit-learn, MLflow, OR-Tools, FastAPI, Flask, Power BI / Dash, GitHub Actions, Docker, Prometheus, Grafana, Pytest, Ruff, Bandit.

## Décisions en attente (validation utilisateur / mentor)

- [x] Slogan Voyagez plus loin, dépensez moins.
- [x] Palette + typographies (cible budget)
- [x] Concept logo B — Trajectoire
- [ ] Accès API tarifaires (Amadeus, etc.)
- [ ] Composition de l’équipe et vœux catalogue formation
- [ ] Cahier des charges validé avec mentor
