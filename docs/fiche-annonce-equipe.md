# Fiche d’annonce projet - ORYVANEO

| | |
| --- | --- |
| **Document** | Annonce de constitution d’équipe (3–4 Data Engineers) |
| **Formation** | Liora · cursus Data Engineer |
| **Sujet catalogue** | Itinéraire de vacances (difficulté élevée) |
| **Porteur** | Baptiste Chesneau |
| **Dépôt** | https://github.com/BaptisteChesneau/ORYVANEO |
| **Diffusion** | Version PDF figée pour partage · Markdown source équipe |

---

## Accroche

**ORYVANEO** recrute **2 à 3 coéquipiers Data Engineering** pour construire une **agence data de séjour** :

- un **parcours utilisateur** et un **espace client** au niveau des acteurs du marché ;
- un **prix volontairement bas** pour **valoriser le prix du service** ;
- des **services d’optimisation** que les applications grand public ne rendent pas explicites (journées cohérentes, ordre de visite, km évités, devis transport + activités).

| Type | Formulation |
| --- | --- |
| Slogan produit | *Itinéraire clair, devis transparent.* |
| Slogan marque | *Voyagez plus loin, dépensez moins.* |
| Slogan recrutement | *Rejoins l’équipe qui garde le prix bas pour mieux faire briller le service.* |

---

## 1. Identité du projet

### 1.1 Nom et intention

| Élément | Décision |
| --- | --- |
| Nom | **ORYVANEO** |
| Secteur | Tourisme × technologie × Data Engineering |
| Intention du nom | Marque créée pour le fil rouge : sonorité **voyage** + idée de **nouvelle génération** (*neo*) |
| Positionnement | Agence data low cost : préparer un séjour **accessible**, **lisible**, **optimisé** |
| Mission | Rendre la préparation de vacances simple et abordable, avec des preuves data |
| Valeurs | Accessibilité, transparence, économie, innovation responsable |

Le nom, le dépôt GitHub, la charte et une démo front sont **déjà en place**. Les nouveaux membres rejoignent un projet **structuré**, pas une page blanche.

### 1.2 Identité visuelle (déjà retenue)

| Élément | Choix |
| --- | --- |
| Logo | Concept **B - Trajectoire** (wordmark + trajectoire) |
| Palette | Océan `#0E3A4F` · Lagon `#1FB8A8` · Soleil `#F0A202` · Écume `#E8F1F4` · Nuit `#0B1C24` |
| Typographies | **Sora** (titres) · **Source Sans 3** (corps) · **IBM Plex Mono** (prix / métriques) |

### 1.3 Contexte pédagogique

Le projet suit le sujet officiel Liora **« Itinéraire de vacances »** : application bout en bout (cadrage → data → ML → API → production → monitoring → rapport / soutenance).  
Il doit démontrer la capacité de l’équipe à **définir un cahier des charges**, **implémenter**, **déployer** et **monitorer**.

---

## 2. Thématique principale et promesse produit

### 2.1 Problème métier

Préparer un séjour (city-break ou courte vacance) est chronophage et coûteux en énergie mentale :

- les voyageurs empilent des lieux (Maps, Instagram, blogs) **sans ordre cohérent** ;
- les journées deviennent trop chargées ou géographiquement absurdes ;
- le **coût réel** (transport + activités) reste flou jusqu’au dernier moment ;
- les outils du marché sont souvent **freemium / Pro** ou peu transparents sur l’optimisation.

### 2.2 Solution ORYVANEO

À partir d’une **ville** (avec code postal), de **dates / horaires** et de **centres d’intérêt**, ORYVANEO propose :

1. **Itinéraire jour par jour** - lieux regroupés (clustering) puis ordonnés (plus court chemin / TSP approx.) pour réduire les trajets inutiles.  
2. **Devis type agence** - transport aller-retour estimé + activités estimées + total lisible.  
3. **Parcours utilisateur + espace client** - composer, sauvegarder, retrouver et suivre ses séjours (parité attendue avec le marché).  
4. **Preuves data** - km évités, sources citées (DATAtourisme), métriques de run (MLflow), pipeline reproductible.

### 2.3 Ce qui nous démarque (USP)

Les concurrents (Wanderlog, TripIt, Google Maps, OTA, marketplaces d’activités…) offrent déjà souvent un **compte** et un **espace client**.  
**ORYVANEO ne revendique pas l’espace client comme différenciateur.** La différenciation porte sur :

| Pilier | Contenu détaillé |
| --- | --- |
| **Prix bas** | Positionnement **volontairement inférieur** aux offres freemium / Pro du marché, afin de **valoriser le prix du service** : accessible aux budgets serrés, devis lisible, pas de surcouche premium opaque pour débloquer l’essentiel. |
| **Services** | Optimisation spatiale **explicite** (clustering + ordre), **km évités mesurables**, devis **transport + activités** unifié, ancrage **DATAtourisme**, posture **agence data** (transparence plutôt que boîte noire). |

**Formule de positionnement :**  
même confort de parcours client que le marché · prix gardé bas pour faire parler le service · services d’optimisation visibles et justifiés.

### 2.4 Périmètre / hors périmètre (formation)

| Dans le périmètre | Hors cœur (ou phase ultérieure) |
| --- | --- |
| Itinéraire multi-jours, carte, devis informatif | Réservation / paiement réel obligatoire |
| Espace client (séjours sauvegardés) | Marketplace d’hébergements complète |
| Pipeline DE + ML + monitoring | Application native mobile |
| Zone(s) pilote(s) France | Road-trip multi-pays dès le jour 1 |

---

## 3. Clientèle cible (détail)

### 3.1 Fil rouge

ORYVANEO s’adresse aux personnes qui **souhaitent partir en vacances sans forcément trop dépenser**.  
Le **prix** compte autant que le **programme** : étudiants, familles, jeunes actifs, couples et voyageurs « malins » qui cherchent le meilleur rapport **coût / expériences**.

### 3.2 Segments et tranches d’âge

| Segment | Âge indicatif | Situation typique | Attentes produit | Critères de succès |
| --- | --- | --- | --- | --- |
| **Étudiants / jeunes actifs** | ~18–28 ans | Budget serré, city-breaks 3–5 jours, préparation via réseaux | Beaucoup de lieux pour peu d’argent, devis clair | Total séjour compréhensible ; programme réaliste |
| **Jeunes couples / groupes d’amis** | ~25–40 ans | Séjours courts, comparent plusieurs destinations | Composer vite, partager / retrouver le plan | Espace client utile ; jours bien cadencés |
| **Familles** | parents ~30–50 ans (+ enfants) | Contrainte budget + rythme de journée | Éviter les zigzags et les journées trop denses / trop chères | Moins de trajets ; activités adaptées ; coût anticipé |
| **Voyageurs malins** | 18–55+ | Cherchent le rapport qualité/prix, pas le luxe | Transparence des coûts et de l’optimisation | Preuves (km, sources) ; prix du service bas |

### 3.3 Douleurs communes

- Outils **chers** ou freemium qui verrouillent les fonctions utiles.  
- Absence de vision claire du **coût transport + activités**.  
- Listes de POI **sans ordre** ; trajets en zigzag ; fatigue dès le 2ᵉ jour.  
- Manque de confiance dans les « suggestions IA » non explicables.  
- Difficulté à **retrouver** un ancien séjour / un brouillon de planning.

### 3.4 Attentes communes

- Composer un séjour en quelques minutes.  
- Disposer d’un **espace client** pour sauvegarder et reprendre.  
- Voir un **devis bas / lisible** et des **services d’optimisation** concrets.  
- Pouvoir comparer avant de réserver ailleurs (train, billets, activités).  
- Comprendre *pourquoi* un ordre de journée est proposé (distances, regroupements).

### 3.5 Persona illustration

**Léa, ~24 ans** - étudiante / jeune active, part 3–5 jours quand le budget le permet.  
Outils actuels : Maps, Instagram, articles « top 10 », parfois une OTA.  
Elle veut un plan simple, un prix clair, et pouvoir retrouver son séjour dans un espace client.

### 3.6 Cible secondaire (après MVP)

Offices de tourisme / petites agences : outil d’aide à la construction d’itinéraires data, avec métriques et sources citées.

---

## 4. Pourquoi ce projet a été choisi

| Motif | Argumentaire |
| --- | --- |
| Alignement école | Sujet catalogue Liora officiel, validable par le jury / mentor |
| Problème réel | Préparation de séjour = douleur quotidienne pour des millions de voyageurs |
| Différenciation nette | **Prix bas** + **services** d’optimisation (pas « encore une carte ») |
| Couverture Data Eng. | Ingestion, stockage relationnel + graphe, ML, API, Docker, CI, monitoring |
| Parcours crédible | Espace client attendu par le marché ; démo déjà amorcée |
| Avance utile | CDC Partie 1, marque, front, API devis : on recrute pour **accélérer l’exécution** |

**Synthèse :**  
ORYVANEO a été choisi parce qu’il force un **pipeline Data Engineering complet**, un **parcours client professionnel**, et une **proposition de valeur** claire pour des voyageurs qui veulent partir sans trop dépenser.

---

## 5. Ce qui est déjà positionné (bloc par bloc)

### Bloc A - Cadrage et marché

- Pivot acté vers le sujet **Itinéraire de vacances** (sortie du seul angle budget Amadeus).  
- Discovery : besoins, Experience Map, KPIs, cartographie des ressources.  
- Veille technologique et réglementaire.  
- Benchmark concurrents + USP.  
- SWOT, MVP, challenger du MVP, roadmap.  
- Modèle **agence** : transport + activités + jours optimisés.  
- Positionnement commercial : **prix bas** (sous le marché) + **services** forts.

### Bloc B - Produit et parcours utilisateur

| Élément | Détail |
| --- | --- |
| Problématiques P0 | Clustering des journées + ordre de visite / plus court chemin |
| Entrées | Ville (CP), dates/horaires départ-retour, centres d’intérêt, ville de départ |
| Sorties | Devis (transport, activités, total), jours, métriques (km évités) |
| Parcours cible | Découverte → composition → devis → **espace client** (historique, préférences, reprise) |
| État démo | Parcours sans compte (preuve produit) |
| À construire | Espace client (auth, profil, séjours sauvegardés) |
| Paiement / résa | Hors cœur V1 formation (devis informatif d’abord) |

### Bloc C - Marque et expérience

- Identité ORYVANEO, slogans, palette, logo Trajectoire.  
- Front démo : Home → devis séjour → détail d’un jour.  
- Pages transparence : mentions légales, RGPD, politique de cookies.  
- Footer : Séjour / Transparence / Contact.

### Bloc D - Technique déjà amorcée

- Scaffold Python, FastAPI, tests, CI GitHub Actions.  
- Domaine `PackageQuote` (transport, activités, planning).  
- API `GET /api/v1/packages/quote`.  
- Fixtures villes FR : Lyon, Nantes, Bordeaux, Marseille.  
- Charte CSS et assets logo.

### Bloc E - Ouvert pour l’équipe (cœur du recrutement)

| Chantier | Objectif |
| --- | --- |
| Ingestion DATAtourisme | Catalogue POI réel, nettoyé, documenté |
| PostgreSQL + Neo4j | Stockage métier + graphe de proximité / distances |
| Clustering + TSP + MLflow | Jours cohérents, ordre optimal, expériences tracées |
| Carte interactive | Visualisation jour par jour (Leaflet / MapLibre) |
| Espace client | Auth, profil, séjours sauvegardés, reprise du parcours |
| Industrialisation | Docker Compose, jobs (Airflow/cron), Prometheus/Grafana |
| Livrables école | Rapport technique 20–30 pages, soutenance, GitHub propre |

---

## 6. Stack et outils prévus

| Couche | Outils | Rôle |
| --- | --- | --- |
| Langage & qualité | Python, Pytest, Ruff, Bandit | Code maintenable et testé |
| Collecte / ETL | Requests, Beautiful Soup / Pandas (+ PySpark si volume) | Ingestion et nettoyage |
| Données | DATAtourisme, fixtures transport, APIs open selon besoin | Sources métier |
| Stockage | PostgreSQL, SQLAlchemy, Alembic, Neo4j | Relationnel + graphe |
| ML / optimisation | scikit-learn, OR-Tools / algo graphe, MLflow | Clustering, ordre, tracking |
| Serving | FastAPI, front HTML/JS + carte | API et interface |
| Parcours client | Auth/session (à figer), pages espace client, persistance séjours | Parité marché |
| Ops | Docker Compose, GitHub Actions, Airflow ou cron | Déploiement et automatisation |
| Observabilité | Prometheus, Grafana | Monitoring formation / prod démo |
| Collaboration | GitHub, docs CDC markdown, Miro / slides jury | Travail d’équipe et soutenance |

---

## 7. Démarches et méthode de travail

### 7.1 Enchaînement global (aligné Liora)

1. **Valider** le CDC Partie 1 avec le mentor (brouillon déjà rédigé).  
2. **Répartir** les briques : ETL · graphe/ML · API/Docker · front/carte/espace client · docs.  
3. **Livrer un MVP technique** : data réelle → clustering → API → carte → parcours client.  
4. **Industrialiser** : Compose one-shot, jobs, monitoring, CI verte.  
5. **Soutenir** : rapport 20–30 pages + démo jury (composer → devis → retrouver en espace client).

### 7.2 Jalons indicatifs

| Jalon | Résultat attendu |
| --- | --- |
| J1 | CDC Partie 1 relu / validé mentor |
| J2 | Dataset pilote propre + schémas Postgres/Neo4j |
| J3 | Itinéraire calculé (script) + métriques MLflow |
| J4 | API + carte + devis connectés |
| J5 | Espace client minimal (sauvegarde séjour) |
| J6 | Compose + monitoring + CI |
| J7 | Rapport + soutenance |

### 7.3 Zone pilote proposée

Une métropole française (ex. **Lyon** ou **Nantes**) pour maîtriser la qualité data avant d’élargir.

### 7.4 Principes de travail

- Décisions produit écrites (CDC) avant d’élargir le scope.  
- Mesurer ce qui est promis (km, temps de calcul, fraîcheur).  
- Préférer la **transparence** à la feature spectacle.  
- Garder le **prix du service** bas et justifié dans le discours produit.

---

## 8. Organisation d’équipe et profils recherchés

Équipe cible : **3 à 4 Data Engineers**.  
Profil recherché : personnes capables de **livrer un système bout en bout**, pas uniquement un notebook exploratoire.

| Rôle suggéré | Responsabilités principales | Livrables typiques |
| --- | --- | --- |
| **Data / ETL** | Ingestion DATAtourisme, qualité, Postgres | Scripts, schémas, doc sources |
| **Graphe & ML** | Neo4j, clustering, TSP, MLflow | Expériences, métriques, modèles |
| **API & plateforme** | FastAPI, Docker, CI, monitoring, socle espace client | API, Compose, dashboards |
| **Produit & front data** | Carte, UX devis, parcours / espace client, docs / soutenance | Front, parcours, slides / rapport |

Compétences appréciées : Python, SQL, git, curiosité tourisme/data, rigueur documentation, capacité à expliquer des choix techniques à un jury.

---

## 9. Pourquoi rejoindre ORYVANEO

1. **Sujet concret et attractif** (voyage) avec une vraie profondeur Data Engineering.  
2. **Clientèle claire** : étudiants, familles, voyageurs qui veulent partir sans trop dépenser.  
3. **Différenciation nette** : prix bas pour valoriser le service + optimisation explicite.  
4. **Parcours professionnel** : espace client comme le marché, pas un prototype jetable.  
5. **Avance déjà prise** : cadrage, marque, démo - moins de flou, plus d’exécution.  
6. **Place pour s’approprier une brique** visible en soutenance (ETL, graphe, ML, carte ou espace client).

---

## 10. Modalités de candidature

**Pour postuler / manifester son intérêt**, indiquer :

1. la **brique** préférée (ETL, graphe/ML, API/ops, front/espace client) ;  
2. la **disponibilité** et le rythme envisageable ;  
3. **un projet data** dont vous êtes fier (lien ou courte description).

| Contact | Valeur actuelle |
| --- | --- |
| E-mail projet | `contact@oryvaneo.fr` *(à confirmer / remplacer par coordonnées réelles)* |
| GitHub | https://github.com/BaptisteChesneau/ORYVANEO |
| Téléphone (placeholder) | 01 86 95 20 30 *(à remplacer)* |

---

## 11. Annexes et références

| Document | Contenu |
| --- | --- |
| `docs/cdc/README.md` (store projet) | Index CDC Partie 1 |
| `docs/pivot-itineraire-liora.md` | Décisions de pivot |
| `docs/cdc/02b-concurrents-marche.md` | Benchmark concurrents |
| `docs/cdc/07-modele-agence-couts.md` | Modèle coûts agence |
| `docs/cdc/01-discovery.md` | Discovery / clientèle |
| PR GitHub #3 | Front démo actuel |

---

**Diffusion figée :** [`fiche-annonce-equipe.pdf`](fiche-annonce-equipe.pdf)  
Version destinée au partage externe ; toute évolution officielle passe par le porteur de projet.  
Source éditable équipe : ce fichier Markdown.
