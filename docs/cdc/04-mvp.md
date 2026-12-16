# 4 - MVP (Minimum Viable Product)

> Argumentaire priorisé - pas un catalogue d’idées.  
> Problématiques retenues : **clustering journées** + **ordre de visite / plus court chemin**.

## 4.1 Promesse MVP

> « Choisissez une ville, une durée et vos centres d’intérêt : ORYVANEO vous propose un itinéraire **jour par jour sur carte**, avec des journées géographiquement cohérentes et un ordre de visite qui réduit les trajets. »

Sans réservation, sans paiement, sans compte obligatoire.

**Différenciation marché** (voir [`02b-concurrents-marche.md`](02b-concurrents-marche.md)) :  
parité Wanderlog/Maps sur *jours + carte*, USP = **clustering explicite**, **km évités mesurables**, **DATAtourisme cité**, pipeline DE / MLflow visible - pas une super-app réservation.

## 4.2 Fonctionnalités

| ID | Fonctionnalité | Priorité | Lien KPI |
| --- | --- | --- | --- |
| F1 | Sélection ville / zone pilote + durée (jours) + intérêts | P0 | Entrée produit |
| F2 | Liste POI filtrés (DATAtourisme) | P0 | Fraîcheur, couverture |
| F3 | Clustering spatial → 1 cluster ≈ 1 jour | P0 | Cohérence journées |
| F4 | Plus court chemin / TSP approx. dans chaque jour | P0 | Temps trajet total |
| F5 | API `POST /itinerary` (JSON jours + géométries) | P0 | Temps calcul < 3 s |
| F6 | Dashboard / front carte (jours colorés, ordre numéroté) | P0 | Note utilisateur démo |
| F7 | Affichage métriques (km/temps estimé, nb POI/jour) | P0 | Transparence |
| F8 | MLflow : log params clustering + métriques | P0 | Validation Liora ML |
| F9 | Horaires / durée visite dans le scoring | P1 | Réalisme |
| F10 | Suggest POI complémentaires | P2 | Reco |
| F11 | Météo indoor/outdoor | P3 | Enrichissement |
| F12 | Compte / paiement / résa | **Hors scope** | - |

## 4.3 Parcours MVP (happy path)

1. Utilisateur ouvre l’app → choisit **Lyon** (ex.), **4 jours**, intérêts **culture + gastronomie**.  
2. Backend charge POI filtrés → cluster en 4 groupes → ordonne chaque groupe.  
3. Carte affiche J1-J4 ; panneau liste ordonnée + distances.  
4. Utilisateur peut relancer avec d’autres intérêts (pas d’édition fine drag&drop en V1).

## 4.4 Infrastructure data (itération MVP)

| Composant | Rôle |
| --- | --- |
| Ingestion DATAtourisme | CSV/JSON bruts + nettoyage Pandas |
| PostgreSQL | Tables `poi`, `run`, `itinerary` |
| Neo4j | Nœuds POI, relations `NEAR` / distances |
| scikit-learn | Clustering (ex. k-means / agglomerative sur lat/lon) |
| OR-Tools ou algo graphe | Ordre dans le cluster |
| MLflow | Expériences |
| FastAPI | Serving |
| Front carte | Leaflet / MapLibre + charte ORYVANEO |
| Docker Compose | Postgres, Neo4j, API, MLflow, front |

## 4.5 Cadre réglementaire dans le MVP

- Mentions source DATAtourisme.  
- Pas de PII.  
- Scraping hors MVP sauf validation mentor.  
- Contrastes charte (accessibilité de base).

## 4.6 Ce qu’on écarte volontairement

- Multi-villes / road-trip national  
- Booking / paiement  
- App native  
- Temps réel trafic  
- Social / partage comptes  
- Ancien parcours budget-first (PR #3 non mergée)

## 4.7 Ressources par brique

| Brique | Profil |
| --- | --- |
| Ingestion + ETL | 1 DE |
| Neo4j + ML + MLflow | 1 DE |
| API + Docker + CI | 1 DE |
| Front carte + docs CDC | 1 DE / partagé |
