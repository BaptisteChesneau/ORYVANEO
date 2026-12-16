# Fiche d’annonce - ORYVANEO

> Document pour **former le groupe** (3–4 Data Engineers) · Formation Liora · sujet catalogue **Itinéraire de vacances**  
> Statut : prêt à partager / ajuster avec Baptiste

---

## Accroche (à coller telle quelle)

**ORYVANEO** cherche 2 à 3 coéquipiers Data Engineering pour construire une **agence data** :  
même logique de **parcours client** que les grands acteurs du marché, mais en restant **volontairement bas en prix** pour valoriser le service, avec des **services** que les autres n’offrent pas clairement (itinéraire optimisé + devis transport/activités transparent).

**Slogan produit (retenu sur le site)**  
*Itinéraire clair, devis transparent.*

**Slogan marque**  
*Voyagez plus loin, dépensez moins.*

**Slogan recrutement (proposé)**  
*Rejoins l’équipe qui garde le prix bas pour mieux faire briller le service.*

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
3. un **parcours utilisateur complet** avec **espace client** (comme chez les concurrents : sauvegarder, retrouver, suivre ses séjours) ;
4. des **preuves data** (km évités, sources citées, pipeline visible).

### Ce qui nous démarque (USP)

Les apps du marché (Wanderlog, TripIt, Maps, OTA…) proposent déjà un **espace client** et un parcours de préparation, souvent en **freemium / Pro** cher.  
**ORYVANEO ne se différencie pas en inventant « un compte »**, mais sur :

| Pilier | Contenu |
| --- | --- |
| **Prix bas** | Positionnement **volontairement plus bas** que les concurrents pour **valoriser le prix du service** : accessible, lisible, sans surcouche premium opaque |
| **Services** | Optimisation spatiale explicite (clustering + ordre), km évités mesurables, devis transport + activités unifié, sources DATAtourisme citées |

En une ligne : **même confort de parcours client que le marché, prix gardé bas pour faire parler le service, pas l’abonnement.**

---

## 3. Client cible

**Fil rouge :** des gens qui **veulent partir en vacances sans forcément trop dépenser** - le prix compte autant que le programme.

| Segment | Tranche d’âge (indicatif) | Pourquoi ils nous concernent |
| --- | --- | --- |
| **Étudiants / jeunes actifs** | ~18–28 ans | Budget serré, city-breaks, envie de voir beaucoup sans exploser le portefeuille |
| **Jeunes couples / amis** | ~25–40 ans | Séjours courts, comparent les offres, veulent un devis clair transport + activités |
| **Familles** | parents ~30–50 ans (+ enfants) | Optimiser le coût du séjour et éviter les journées mal cadencées / trop chères |
| **Voyageurs malins (tous âges)** | 18–55+ | Cherchent le meilleur rapport **prix / expériences**, pas le luxe |

**Douleurs communes :**
- outils chers ou freemium opaques ;
- pas de vision claire du **coût transport + activités** ;
- listes de lieux sans ordre ; trajets en zigzag ; journées trop chargées.

**Attente :**
- composer un séjour rapidement ;
- **retrouver ses itinéraires** dans un espace client ;
- un **prix bas / devis lisible** + des services d’optimisation visibles ;
- pouvoir comparer avant de réserver ailleurs.

**Illustration persona (ex.) :** Léa, 24 ans, étudiante / jeune active - city-break 3–5 jours, Maps + Instagram, budget limité.  
**Cible secondaire (après MVP) :** offices de tourisme / agences (outil d’aide data).

---

## 4. Pourquoi on a choisi ce projet

| Raison | Détail |
| --- | --- |
| Aligné catalogue Liora | Sujet officiel « Itinéraire de vacances » - validation école |
| Valeur métier claire | Problème réel (préparation de séjour) + différenciation **prix + services** vs concurrents |
| Parcours marché réaliste | Espace client attendu par les utilisateurs (comme Wanderlog & co) |
| Stack Data Eng. complète | Ingestion → stockage → graphe → ML → API → Docker → monitoring |
| Différenciation USP | **Prix bas** (vs freemium marché) + services d’optimisation visibles |
| Déjà avancé | CDC Partie 1, charte, logo, démo front, API devis - on recrute pour **accélérer** |

En une phrase :  
**On a choisi ce projet parce qu’il force un vrai pipeline Data Engineering, un parcours client crédible, et une différenciation nette sur le prix et les services.**

---

## 5. Ce qu’on s’est déjà positionné (bloc par bloc)

### Bloc A - Cadrage & marché
- Sujet pivoté vers **itinéraire** (plus budget-first Amadeus)
- Discovery (persona Léa, Experience Map, KPIs)
- Veille techno / réglementaire
- Benchmark concurrents + USP
- SWOT, MVP, challenger, roadmap
- Modèle **agence** : transport + activités + jours optimisés
- Positionnement : **prix bas** (sous le marché) + **services** forts (pas seulement « une autre app carte »)

### Bloc B - Produit & parcours
- Problématiques P0 : **clustering des journées** + **plus court chemin / ordre de visite**
- Entrée : ville (CP) + dates/horaires + envies
- Sortie : devis + jours + métriques (km évités)
- **Parcours utilisateur** cible : découverte → composition → devis → **espace client** (séjours sauvegardés, historique, préférences)
- Démo actuelle : parcours sans compte (preuve produit) ; **espace client** à construire en équipe (parité marché)
- Paiement / réservation réelle : hors cœur formation ou phase ultérieure (liens / devis informatif d’abord)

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
- **Espace client** (auth, profil, séjours sauvegardés, reprise du parcours)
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
| Parcours client | Auth / session (à définir), pages espace client, stockage séjours |
| Ops | **Docker Compose**, GitHub Actions, Airflow ou cron |
| Observabilité | Prometheus, Grafana |
| Collab | GitHub, docs CDC markdown, Miro / slides pour jury |

---

## 7. Démarches (comment on avance)

1. **Valider le CDC Partie 1** avec le mentor (déjà rédigé en brouillon).
2. **Répartir les briques** (ingestion, graphe/ML, API/Docker, front/carte + **espace client** + docs).
3. **Itérer MVP technique** : data réelle → clustering → API → carte → parcours client.
4. **Industrialiser** : Compose, jobs, monitoring, CI verte.
5. **Raconter** : rapport technique + démo jury (parcours Léa : composer → devis → retrouver dans l’espace client).

Rythme proposé : sprints courts alignés sur les étapes Liora (cadrage → data → ML → prod → monitoring).

---

## 8. Profils recherchés (équipe 3–4)

| Rôle suggéré | Mission principale |
| --- | --- |
| Data / ETL | Ingestion DATAtourisme, nettoyage, Postgres |
| Graphe & ML | Neo4j, clustering, TSP, MLflow |
| API & plateforme | FastAPI, Docker, CI, monitoring, base espace client |
| Produit & front data | Carte, UX devis, **parcours / espace client**, docs / soutenance |

On cherche des gens qui veulent **livrer un système bout en bout**, pas seulement un notebook.

---

## 9. Pourquoi rejoindre ORYVANEO

- Sujet **sexy et concret** (voyage) avec une vraie profondeur Data Eng.
- Parcours utilisateur **crédible** (espace client comme le marché) + USP **prix & services**.
- Décisions déjà prises : moins de flou, plus d’exécution.
- Démo déjà visible pour pitch rapide à la classe / mentor.
- Place pour laisser **ta brique** (ingestion, graphe, ML, carte ou espace client).

---

## 10. Call to action

**Intéressé(e) ?**  
Dis-nous : (1) brique préférée, (2) dispo / rythme, (3) un projet data dont tu es fier.

Contact projet (placeholders à remplacer) : `contact@oryvaneo.fr` · GitHub ORYVANEO

---

## Annexes rapides

| Lien | Contenu |
| --- | --- |
| `docs/cdc/README.md` | Index CDC Partie 1 |
| `docs/pivot-itineraire-liora.md` | Décisions pivot |
| `docs/cdc/07-modele-agence-couts.md` | Modèle coûts agence |
| `docs/cdc/02b-concurrents-marche.md` | Benchmark concurrents |
| PR #3 | Front démo actuel |

*Fiche rédigée pour la formation des groupes - à affiner (coordonnées réelles, slogan recrutement final) avant diffusion.*

**Diffusion figée :** [`fiche-annonce-equipe.pdf`](fiche-annonce-equipe.pdf).

