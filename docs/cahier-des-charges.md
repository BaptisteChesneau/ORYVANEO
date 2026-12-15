# ORYVANEO — Cahier des charges (brouillon)

> Statut : **brouillon — à valider avec mentor**  
> Équipe cible : 3–4 personnes · Formation Data Engineering  
> Prototype : **sans réservation ni paiement réel**

## 1. Contexte et objectifs

**ORYVANEO** est une agence de voyages low cost intelligente. Le client indique un **budget** ; la plateforme propose les meilleures combinaisons **transport + hébergement** sur un périmètre Europe (départs France, 3–14 nuits).

| Objectif | Mesure de succès |
| --- | --- |
| Démontrer le fil rouge formation (5 étapes) | Livrables intermédiaires + soutenance |
| Recommander des offres économiques | Top-N combinaisons scorées / budget |
| Pipeline data reproductible | CI verte, docs, dépôt propre |

## 2. Besoins métier

- Saisie budget, dates (ou flexibilité), ville de départ, durée (3–14 nuits), préférences simples.
- Affichage de combinaisons transport + hébergement avec prix estimé et détail des sources.
- Transparence : origine des tarifs, date de fraîcheur, hypothèses (pas de résa réelle).
- Vue « data » pour la soutenance : volumes collectés, qualité, modèle, monitoring.

**Hors besoin métier V1 :** paiement, billetterie, compte client avancé, app mobile native, multi-langues hors FR.

## 3. Besoin Data Engineering

Collecter, centraliser, nettoyer et exploiter des **données tarifaires multi-sources** pour recommander les combinaisons les plus économiques sous contrainte de budget.

Questions ouvertes (risques) : accès API Amadeus / équivalents, quotas, CGU scraping, qualité des prix (latence, disponibilité).

## 4. Sources de données (périmètre)

| Source | Type | Usage prévu | Statut |
| --- | --- | --- | --- |
| API voyage (ex. Amadeus) | API officielle | Vols / offres | **À obtenir** (clés, sandbox) |
| Jeux CSV / fixtures | Fichiers | Dev, tests, démo hors quota | À constituer |
| Données ouvertes / partenaires formation | Divers | Enrichissement (geo, aéroports) | Selon catalogue |
| Scraping sites tarifaires | Web | **Hors scope tant que non autorisé** | Interdit par défaut projet |

Règle : **pas de scraping de sites tarifaires** sans validation mentor + respect CGU. Priorité aux API et jeux de données contrôlés.

## 5. Architecture — 5 étapes formation

| Étape | Contenu | Livrable type |
| --- | --- | --- |
| **1. Collecte** | Connecteurs API, CSV, nettoyage (Pandas) ; schémas bruts | Scripts + notebook/rapport collecte |
| **2. Stockage** | PostgreSQL (+ évent. NoSQL cache), SQLAlchemy, Alembic | Schéma, migrations, seed |
| **3. ML + MLflow** | Features, modèle de scoring / ranking, OR-Tools pour combinaison budget | Expériences MLflow, métriques |
| **4. Déploiement** | FastAPI (API reco) + front léger ; Docker | Images + README run |
| **5. Automatisation & monitoring** | Airflow (ou équivalent), GitHub Actions, Prometheus/Grafana, Pytest/Ruff/Bandit | Pipelines + dashboards |

Flux logique : `Sources → Ingestion → Store → Features / ML → API reco → UI démo → Monitoring`.

## 6. Stack prioritaire (équipe 3–4)

Python · Requests · Beautiful Soup *(uniquement sources autorisées)* · Pandas · NumPy · PySpark *(si volume)* · Airflow · PostgreSQL · SQLAlchemy · Alembic · Scikit-learn · MLflow · OR-Tools · FastAPI · Flask *(outils internes si besoin)* · Power BI / Dash · GitHub Actions · Docker · Prometheus · Grafana · Pytest · Ruff · Bandit.

Front démo : stack légère (à trancher en équipe ; cohérente avec charte `docs/brand-identity.md`).

## 7. Hors scope (V1 formation)

- Réservation et paiement réels
- Scraping non autorisé de comparateurs / OTAs
- Couverture mondiale hors Europe
- Séjours hors 3–14 nuits
- SLA production 24/7, multi-tenant commercial
- App store / native

## 8. Livrables attendus

| Livrable | Quand |
| --- | --- |
| Charte + logo validés | Avant UI publique |
| Cahier des charges validé mentor | Début projet |
| Rendus intermédiaires (étapes 1–5) | À chaque jalon |
| API + UI prototype (démo budget → offres) | Fin de parcours |
| Rapport final + dépôt GitHub propre | Soutenance |
| Slides soutenance | Soutenance |

## 9. Risques API et mitigation

| Risque | Impact | Mitigation |
| --- | --- | --- |
| Pas de clé Amadeus / quota bas | Bloque collecte réaliste | Sandbox + CSV fixtures + mocks dès le jour 1 |
| Prix obsolètes / incomplets | Mauvaises reco | Timestamps, TTL, message « estimation » |
| CGU / scraping | Juridique / éthique | API only ; scraping = décision mentor écrite |
| Coût cloud | Budget formation | Docker local, services gratuits limités |
| Charge équipe 3–4 | Scope trop large | Couper front fancy ; prioriser pipeline + API |

## 10. Critères d’acceptation (prototype)

1. Un utilisateur peut saisir budget + départ + durée et obtenir une liste de combinaisons scorées.
2. Les données affichées ont une provenance et une date de collecte.
3. Le pipeline (collecte → store → modèle → API) est documenté et rejouable.
4. CI (lint/tests) et monitoring minimal sont en place.
5. Aucune transaction réelle.

## 11. Décisions en attente

- Validation slogan / palette / logo (Baptiste)
- Accès API tarifaires
- Composition équipe + vœux catalogue
- Validation CDC avec mentor
- Choix exact front démo
