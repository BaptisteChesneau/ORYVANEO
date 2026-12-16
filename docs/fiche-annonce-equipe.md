# Fiche d’annonce - ORYVANEO

> Document pour **former le groupe** (3–4 Data Engineers) · Formation Liora · sujet catalogue **Itinéraire de vacances**  
> Statut : prêt à partager / ajuster avec Baptiste

---

## Accroche (à coller telle quelle)

**ORYVANEO** cherche 2 à 3 coéquipiers Data Engineering pour construire une **agence data** :  
itinéraire jour par jour + devis transparent (transport + activités), sans boîte noire.

**Slogan produit (retenu sur le site)**  
*Itinéraire clair, devis transparent.*

**Slogan marque (historique, à garder en campagne)**  
*Voyagez plus loin, dépensez moins.*

**Slogan recrutement (proposé)**  
*Rejoins l’équipe qui transforme DATAtourisme en séjours qui tiennent la route.*

---

## 1. Nom du projet - pourquoi ORYVANEO

| Élément | Choix |
| --- | --- |
| Nom | **ORYVANEO** |
| Secteur | Tourisme × Data Engineering |
| Intention du nom | Marque inventée pour le fil rouge : sonorité **voyage** + idée de **nouvelle génération** (*neo*) |
| Identité visuelle | Logo **B - Trajectoire**, palette océan / lagon / soleil, typo Sora + Source Sans 3 + IBM Plex Mono |
| Dépôt | https://github.com/BaptisteChesneau/ORYVANEO |

Le nom est **déjà posé** (marque, logo, repo, front démo). On ne repart pas de zéro sur le branding.

---

## 2. Thématique principale

**Sujet école :** Itinéraire de vacances (catalogue Liora - Data Engineer, difficulté élevée).

**Promesse produit :**  
À partir d’une **ville**, de **dates / durée** et de **centres d’intérêt**, ORYVANEO propose :

1. un **itinéraire jour par jour** (lieux regroupés + ordre de visite qui réduit les trajets) ;
2. un **devis type agence** (transport aller-retour + activités estimées) ;
3. des **preuves data** (km évités, sources citées, pipeline visible).

**Hors scope V1 :** réservation, paiement, compte utilisateur obligatoire.

---

## 3. Client cible

**Persona principal - Léa, 28 ans**  
City-break 3–5 jours, prépare son séjour avec Maps / Instagram / blogs « top 10 ».

**Douleurs :**
- liste de lieux sans ordre cohérent ;
- trajets en zigzag, journées trop chargées ;
- pas de vision claire du **coût transport + activités**.

**Attente :** un plan simple, sur carte, modifiable plus tard, devis lisible, **sans obligation de réserver** via l’app.

**Cible secondaire (après MVP) :** offices de tourisme / agences qui veulent un outil d’aide à la construction d’itinéraires data.

---

## 4. Pourquoi on a choisi ce projet

| Raison | Détail |
| --- | --- |
| Aligné catalogue Liora | Sujet officiel « Itinéraire de vacances » - validation école |
| Valeur métier claire | Problème réel (préparation de séjour) + différenciation vs Maps / Wanderlog / OTA |
| Stack Data Eng. complète | Ingestion → stockage → graphe → ML → API → Docker → monitoring |
| Différenciation USP | Clustering explicite + km évités mesurables + devis transport+activités unifié |
| Déjà avancé | CDC Partie 1, charte, logo, démo front, API devis - on recrute pour **accélérer**, pas pour inventer le sujet |

En une phrase :  
**On a choisi ce projet parce qu’il force un vrai pipeline Data Engineering tout en restant compréhensible pour un jury et pour un voyageur.**

---

## 5. Ce qu’on s’est déjà positionné (bloc par bloc)

### Bloc A - Cadrage & marché
- Sujet pivoté vers **itinéraire** (plus budget-first Amadeus)
- Discovery (persona Léa, Experience Map, KPIs)
- Veille techno / réglementaire
- Benchmark concurrents + USP
- SWOT, MVP, challenger, roadmap
- Modèle **agence** : transport + activités + jours optimisés

### Bloc B - Produit MVP (retenu)
- Problématiques P0 : **clustering des journées** + **plus court chemin / ordre de visite**
- Entrée : ville (CP) + dates/horaires + envies
- Sortie : devis + jours + métriques (km évités)
- Pas de booking / paiement

### Bloc C - Marque & UX
- Nom ORYVANEO, slogan site, palette, logo Trajectoire
- Front démo (Home → devis → détail jour) sur PR GitHub
- Pages légales : mentions, RGPD, cookies
- Footer contact / transparence / séjour

### Bloc D - Technique déjà amorcée
- Scaffold Python + FastAPI + tests + CI
- Modèle domaine `PackageQuote` (transport, activités, schedule)
- API `GET /api/v1/packages/quote`
- Fixtures villes FR (Lyon, Nantes, Bordeaux, Marseille)

### Bloc E - Ouvert (à faire en équipe)
- Ingestion **DATAtourisme** réelle
- PostgreSQL + **Neo4j**
- Clustering scikit-learn + TSP / graphe + **MLflow**
- Carte interactive (Leaflet / MapLibre)
- Docker Compose + Airflow/cron + Prometheus/Grafana
- Rapport final 20–30 pages + soutenance

---

## 6. Outils qu’on utilisera

| Couche | Outils (cible formation) |
| --- | --- |
| Langage & qualité | Python, Pytest, Ruff, Bandit |
| Collecte / ETL | Requests, Beautiful Soup / Pandas, (PySpark si volume) |
| Données | **DATAtourisme**, fixtures transport, évent. APIs open |
| Stockage | **PostgreSQL**, SQLAlchemy, Alembic, **Neo4j** |
| ML / optimisation | scikit-learn (clustering), OR-Tools / graphe, **MLflow** |
| Serving | **FastAPI**, front HTML/JS + carte |
| Ops | **Docker Compose**, GitHub Actions, Airflow ou cron |
| Observabilité | Prometheus, Grafana |
| Collab | GitHub, docs CDC markdown, Miro / slides pour jury |

---

## 7. Démarches (comment on avance)

1. **Valider le CDC Partie 1** avec le mentor (déjà rédigé en brouillon).
2. **Répartir les briques** (ingestion, graphe/ML, API/Docker, front/carte + docs).
3. **Itérer MVP technique** : data réelle → clustering → API → carte.
4. **Industrialiser** : Compose, jobs, monitoring, CI verte.
5. **Raconter** : rapport technique + démo jury (parcours Léa + métriques).

Rythme proposé : sprints courts alignés sur les étapes Liora (cadrage → data → ML → prod → monitoring).

---

## 8. Profils recherchés (équipe 3–4)

| Rôle suggéré | Mission principale |
| --- | --- |
| Data / ETL | Ingestion DATAtourisme, nettoyage, Postgres |
| Graphe & ML | Neo4j, clustering, TSP, MLflow |
| API & plateforme | FastAPI, Docker, CI, monitoring |
| Produit & front data | Carte, UX devis, docs CDC / soutenance |

On cherche des gens qui veulent **livrer un système bout en bout**, pas seulement un notebook.

---

## 9. Pourquoi rejoindre ORYVANEO

- Sujet **sexy et concret** (voyage) avec une vraie profondeur Data Eng.
- Décisions déjà prises : moins de flou, plus d’exécution.
- Différenciation claire vs « encore un scraper de prix ».
- Démo déjà visible pour pitch rapide à la classe / mentor.
- Place pour laisser **ta brique** (ingestion, graphe, ML ou carte).

---

## 10. Call to action

**Intéressé(e) ?**  
Dis-nous : (1) brique préférée, (2) dispo / rythme, (3) un projet data dont tu es fier.

Contact projet (placeholders à remplacer) : `contact@oryvaneo.fr` · GitHub ORYVANEO

---

## Annexes rapides

| Lien | Contenu |
| --- | --- |
| `docs/cdc/` (store projet) | Index CDC Partie 1 |
| `docs/pivot-itineraire-liora.md` | Décisions pivot |
| PR #3 | Front démo actuel |

*Fiche rédigée pour la formation des groupes - à affiner (coordonnées réelles, slogan recrutement final) avant diffusion.*
