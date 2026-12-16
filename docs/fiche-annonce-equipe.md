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

## 5. Blocs de travail et avancement (détail)

### 5.1 Tableau de bord global

Légende : **Fait** · **En cours** · **À faire** · **Hors scope V1**

| Bloc | Intitulé | Avancement estimé | Statut | Commentaire |
| --- | --- | --- | --- | --- |
| **A** | Cadrage & marché | **~85 %** | Fait (validation mentor restante) | CDC Partie 1 rédigé, positionnement figé |
| **B** | Produit & parcours | **~45 %** | En cours | Parcours démo OK ; espace client à construire |
| **C** | Marque & expérience | **~80 %** | Fait / polish | Charte, logo, front, pages légales |
| **D** | Technique amorcée | **~45 %** | En cours | MVC en place ; API devis + front structuré ; data réelle à brancher |
| **E** | Chantiers équipe | **~5 %** | À faire | Cœur du recrutement (data, ML, carte, ops, compte) |
| **F** | Livrables école | **~15 %** | En cours | Docs CDC forts ; rapport / soutenance plus tard |

**Lecture :** le projet est **très avancé sur le cadrage et la vitrine**, **partiellement avancé sur le produit démo**, et **ouvert sur le pipeline Data Engineering réel** - c’est précisément là que les coéquipiers apportent le plus de valeur.

```
Cadrage A  ████████████████░░░░  ~85%
Marque  C  ████████████████░░░░  ~80%
Produit B  █████████░░░░░░░░░░░  ~45%
Tech    D  █████████░░░░░░░░░░░  ~45%
École   F  ███░░░░░░░░░░░░░░░░░  ~15%
Équipe  E  █░░░░░░░░░░░░░░░░░░░   ~5%
```

### 5.2 Matrice livrables × maturité

| Livrable | Maturité | Preuve / emplacement |
| --- | --- | --- |
| Pivot sujet Liora | Fait | `docs/pivot-itineraire-liora.md` |
| Discovery + KPIs | Fait (brouillon) | `docs/cdc/01-discovery.md` |
| Veille techno / réglementaire | Fait (brouillon) | `docs/cdc/02-veille.md` |
| Benchmark concurrents + USP | Fait (brouillon) | `docs/cdc/02b-concurrents-marche.md` |
| SWOT | Fait (brouillon) | `docs/cdc/03-swot.md` |
| MVP + challenger + roadmap | Fait (brouillon) | `docs/cdc/04` à `06` |
| Modèle agence (coûts) | Fait (brouillon) | `docs/cdc/07-modele-agence-couts.md` |
| Validation mentor CDC | À faire | Check-in Liora |
| Charte + logo | Fait | `docs/brand*` · assets static |
| Front Home / devis / détail | Fait (démo) | PR #3 · `views/pages/*.html` |
| Pages Comment / Exemples | Fait | `/comment-ca-marche`, `/exemples` |
| Header / footer HTML | Fait | `views/partials/` + `layout.js` |
| Structure 1 page = 1 CSS + 1 JS | Fait | `views/static/css|js` |
| Architecture MVC | Fait | `models/` · `views/` · `controllers/` |
| Pages légales | Fait | `/mentions-legales`, `/rgpd`, `/cookies` |
| API devis fixtures | Fait | `GET /api/v1/packages/quote` |
| Modèle PackageQuote | Fait | `src/oryvaneo/models/package.py` |
| Tests + CI | Fait (socle) | Pytest · GitHub Actions |
| Ingestion DATAtourisme | À faire | - |
| PostgreSQL + Neo4j réels | À faire | - |
| Clustering + TSP + MLflow | À faire | - |
| Carte interactive | À faire (placeholder démo) | panneau « Carte démo » |
| Espace client / auth | À faire | - |
| Docker Compose complet | À faire | - |
| Monitoring Prometheus/Grafana | À faire | - |
| Rapport 20–30 p. + soutenance | À faire | - |

---

### Bloc A - Cadrage et marché (~85 %)

**Objectif du bloc :** comprendre le besoin, cadrer le marché, figer le MVP et le discours.

| Sous-livrable | Statut | Détail |
| --- | --- | --- |
| Choix du sujet catalogue | **Fait** | Itinéraire de vacances (Liora) |
| Pivot hors budget-first Amadeus | **Fait** | Décisions écrites dans le pivot |
| Discovery (Why/What/Value) | **Fait** | Persona, Experience Map, KPIs |
| Clientèle low-spend | **Fait** | Continuum **Étudiants → familles** (+ couples, voyageurs malins) |
| Veille techno & réglementaire | **Fait** | Document CDC 02 |
| Benchmark concurrents | **Fait** | Wanderlog, TripIt, Maps, OTA… + USP |
| SWOT | **Fait** | Forces / faiblesses / opportunités / menaces |
| MVP priorisé | **Fait** | Clustering + plus court chemin = P0 |
| Challenger du MVP | **Fait** | Risques et alternatives documentés |
| Roadmap / epics | **Fait** | Jalons J1–J7 |
| Modèle agence coûts | **Fait** | Transport + activités + jours optimisés |
| USP prix bas + services | **Fait** | Ancré fiche + CDC |
| Fiche annonce équipe | **Fait** | MD + PDF figé |
| Validation mentor | **À faire** | Relire / valider Partie 1 |
| Entretiens terrain (5–8) | **À faire** | Guide prêt ; passations à mener |

**Reste A :** validation mentor, entretiens utilisateurs pour remplacer les hypothèses.

---

### Bloc B - Produit et parcours utilisateur (~45 %)

**Objectif du bloc :** un parcours crédible de bout en bout, comparable au marché, différencié sur le prix et les services.

#### B1. Cible produit (figée)

| Élément | Décision | Statut |
| --- | --- | --- |
| Problématiques P0 | Clustering des journées + ordre de visite | **Fait** |
| Entrées | Ville (CP), dates/horaires, envies, ville de départ | **Fait** (démo) |
| Sorties | Devis + jours + km évités | **Fait** (démo fixtures) |
| Parcours cible | Découverte → composition → devis → espace client | **Partiel** |
| Paiement / résa réelle | Hors cœur V1 formation | **Hors scope V1** |

#### B2. Parcours utilisateur cible (étapes)

| Étape | Intention | Statut actuel |
| --- | --- | --- |
| 1. Arrivée / inspiration | Comprendre la promesse (itinéraire + devis) | **Fait** (hero Home) |
| 2. Composition du séjour | Saisir départ, destination, dates, envies | **Fait** (formulaire) |
| 3. Devis transparent | Voir transport, activités, total, km évités | **Fait** (page résultats) |
| 4. Exploration jour par jour | Détail activités d’une journée | **Fait** (page détail) |
| 5. Carte interactive | Visualiser l’ordre et les clusters | **Placeholder** |
| 6. Espace client | Compte, sauvegarde, historique, reprise | **À faire** |
| 7. Relance / modification | Recalculer avec d’autres critères | **Partiel** (re-soumission form) |
| 8. Export / partage | PDF / lien (post-MVP possible) | **À faire** |

#### B3. Espace client (spécification d’avancement)

| Fonction | Priorité | Statut |
| --- | --- | --- |
| Création de compte / connexion | P0 parcours marché | **À faire** |
| Profil (préférences, budget indicatif) | P1 | **À faire** |
| Sauvegarde d’un devis / séjour | P0 | **À faire** |
| Liste « Mes séjours » | P0 | **À faire** |
| Reprise d’un séjour sauvegardé | P0 | **À faire** |
| Préférences d’intérêts mémorisées | P1 | **À faire** |
| Notifications / alertes prix | P2 | **À faire** (plus tard) |

**Reste B :** espace client complet + carte interactive + raffinement UX mobile.

---

### Bloc C - Marque et expérience (~80 %)

**Objectif du bloc :** une identité professionnelle, crédible pour recruter et pour le jury.

| Sous-livrable | Statut | Détail |
| --- | --- | --- |
| Nom ORYVANEO | **Fait** | Marque posée |
| Slogans | **Fait** | Produit / marque / recrutement |
| Palette océan-lagon-soleil | **Fait** | Variables CSS |
| Typographies Sora / Source Sans 3 / IBM Plex Mono | **Fait** | Charte |
| Logo Trajectoire (fond transparent) | **Fait** | Assets static |
| Home (hero, formulaire) | **Fait** | Démo live |
| Pages Comment / Exemples | **Fait** | HTML dédiées |
| Résultats devis | **Fait** | Coûts + jours |
| Détail jour | **Fait** | Récap + activités |
| Header / footer HTML partagés | **Fait** | `views/partials/` |
| Mentions légales / RGPD / cookies | **Fait** | Routes + pages |
| Footer contact / transparence / séjour | **Fait** | Structure pro |
| Favicon | **À faire** | 404 console actuel |
| Contenu légal « avocat-ready » | **Partiel** | Stubs pédagogiques |
| Coordonnées contact réelles | **À faire** | Placeholders |

**Reste C :** polish (favicon, contacts réels), maquette espace client.

---

### Bloc D - Technique déjà amorcée (~45 %)

**Objectif du bloc :** socle exécutable, testé, déployable localement, prêt à brancher la data réelle.

| Sous-livrable | Statut | Détail |
| --- | --- | --- |
| Architecture **MVC** | **Fait** | `models/` · `views/` · `controllers/` |
| Package Python `oryvaneo` | **Fait** | `oryvaneo.app` |
| Modèle `PackageQuote` | **Fait** | `models/package.py` |
| Contrôleurs pages + API | **Fait** | `controllers/pages.py`, `packages.py` |
| Vues HTML / CSS / JS par page | **Fait** | 1 page = 1 CSS + 1 JS |
| Calcul devis fixtures | **Fait** | Transport + activités |
| Schedule + codes postaux | **Fait** | `depart_at` / `return_at` |
| API `GET /api/v1/packages/quote` | **Fait** | JSON résumé |
| Front branché API | **Fait** | `js/models/api.js` |
| Tests Pytest + Ruff + CI | **Fait** | Socle vert |
| Auth / sessions | **À faire** | - |
| Persistence DB | **À faire** | - |
| Jobs d’ingestion | **À faire** | - |

**Preuves code :** `src/oryvaneo/models/`, `views/`, `controllers/`, `docs/architecture-mvc.md`, `tests/`.

**Reste D :** data réelle + compte + carte + Compose.

---

### Bloc E - Chantiers ouverts pour l’équipe (~5 %)

**Objectif du bloc :** livrer le cœur Data Engineering du sujet Liora.  
C’est le **principal espace de contribution** des nouveaux membres.

| Chantier | Avancement | Livrable attendu | Profil naturel |
| --- | --- | --- | --- |
| E1 Ingestion DATAtourisme | **0–5 %** | Scripts + dataset pilote documenté | Data / ETL |
| E2 PostgreSQL (modèle + migrations) | **0 %** | Schéma UML / Alembic | Data / ETL |
| E3 Neo4j (POI + distances) | **0 %** | Graphe + requêtes | Graphe & ML |
| E4 Clustering multi-jours | **0 %** | Algo + métriques cohérence | Graphe & ML |
| E5 Ordre / TSP dans la journée | **0 %** | Ordre + km économisés réels | Graphe & ML |
| E6 MLflow tracking | **0 %** | Expériences versionnées | Graphe & ML |
| E7 API itinéraire réel | **10 %** | Remplacer fixtures progressivement | API & plateforme |
| E8 Carte Leaflet / MapLibre | **5 %** | Jours colorés, ordre numéroté | Produit & front |
| E9 Espace client | **0 %** | Auth + mes séjours | API + front |
| E10 Docker Compose | **0 %** | One-shot local | API & plateforme |
| E11 Airflow / cron | **0 %** | Rafraîchissement POI | API & plateforme |
| E12 Prometheus / Grafana | **0 %** | Dashboards fraîcheur / latence | API & plateforme |

**Dépendances utiles :** E1 → E2/E3 → E4/E5 → E7/E8 ; E9 peut avancer en parallèle dès le modèle « séjour sauvegardé » défini ; E10–E12 après les services stables.

---

### Bloc F - Livrables école et gouvernance (~15 %)

| Élément | Statut | Notes |
| --- | --- | --- |
| CDC Partie 1 (docs) | **Fait** (brouillon) | À valider mentor |
| Fiche annonce + PDF | **Fait** | Diffusion groupes |
| PR front démo | **Ouverte** | Ne pas merger sans demande explicite |
| Rapport final 20–30 pages | **À faire** | Après implémentation |
| Slides soutenance | **À faire** | - |
| Journal de décisions / risques | **Partiel** | Pivot + CDC |
| Composition équipe définitive | **À faire** | Objectif de cette annonce |

---

### 5.3 Ce que l’équipe gagne à rejoindre maintenant

1. **Ne pas repartir de zéro** : cadrage, marque, démo et API déjà là.  
2. **Choisir une brique visible** (E1 à E12) avec un livrable clair pour la soutenance.  
3. **Contribuer là où le % est bas** : data réelle, ML, carte, espace client, ops.  
4. **Garder le fil conducteur produit** : prix bas + services + parcours client.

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
