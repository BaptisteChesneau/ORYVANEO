# 6 - Roadmap

> Epics, livrables, ressources, tests, maintenance - cohérent avec le CDC et le sujet Liora (étapes 7-14).

## 6.1 Vue d’ensemble

```
Partie 1 CDC (1-6) ──► Collecte (7) ──► Stockage/ETL (8) ──► ML+carte (9)
        ──► API+Docker (10) ──► Auto/CI (11) ──► Monitoring (12)
        ──► Lancement (13) ──► Soutenance + rapport (14)
```

Zone pilote proposée : **une métropole FR** (ex. Lyon ou Nantes) - à figer en équipe.

## 6.2 Epics & livrables

| Epic | Contenu | Livrable visible | Ressources |
| --- | --- | --- | --- |
| E0 Cadrage | Docs `docs/cdc/*`, contexte, mentor | CDC validable | Tous |
| E1 Collecte | DATAtourisme + nettoyage + doc | CSV/JSON + script | 1 DE |
| E2 Stockage | Postgres UML + Neo4j + ETL | Schémas + compose | 1-2 DE |
| E3 ML | Clustering + ordre + MLflow | Expériences + métriques | 1 DE |
| E4 Viz | Carte jour par jour | Dashboard / front | 1 DE |
| E5 API | FastAPI + tests | OpenAPI + pytest | 1 DE |
| E6 Ops | CI existante + Airflow/cron + monitoring | DAG + Grafana | 1 DE |
| E7 Rapport | Rapport 20-30 p. + slides | PDF + soutenance | Tous |

## 6.3 Jalons (indicatif formation)

| Jalon | Résultat |
| --- | --- |
| J1 | CDC Partie 1 relu mentor |
| J2 | Dataset pilote propre + schéma |
| J3 | Itinéraire calculé en notebook / script |
| J4 | API + carte démo |
| J5 | Compose one-shot + CI verte |
| J6 | Monitoring minimal + rapport draft |
| J7 | Soutenance |

## 6.4 Indicateurs de suivi

- CI verte sur `main`  
- Nb POI valides zone pilote  
- Temps calcul p95 `/itinerary`  
- Âge max des données POI  
- Couverture tests API  

## 6.5 Stratégie de tests

| Niveau | Contenu |
| --- | --- |
| Unitaire | Parsing DATAtourisme, distances, dedup |
| Intégration | ETL → Postgres/Neo4j |
| API | Contrats JSON, cas limites (0 POI, 1 jour) |
| Non-régression | Fixture « gold » itinéraire |
| Manuel | Parcours carte (accessibilité contraste) |

## 6.6 Maintenance

| Type | Actions |
| --- | --- |
| Préventive | Job refresh POI ; alertes fraîcheur |
| Curative | Runbook redémarrage Compose ; rollback image |
| Évolutive | P1 horaires ; nouvelles villes |

## 6.7 Hors roadmap MVP (backlog)

Budget séjour, avis TripAdvisor-like, météo, multi-villes, comptes utilisateurs, fermeture PR #3 (si Baptiste le demande).

## 6.8 Cohérence DevOps

Git dès le jour 1 · GitHub Actions (lint/test) · Docker Compose · (plus tard) Airflow + Prometheus/Grafana · secrets hors Git.
