# 5 - Challenger le MVP

> Risques, éthique, validation, formation/handicap, concurrence, pricing optionnel.

## 5.1 Cartographie des risques

| Risque | Impact | Prob. | Prévention |
| --- | --- | --- | --- |
| POI mal géolocalisés / doublons | Itinéraires absurdes | H | Dedup, bounding box, tests unitaires geo |
| Horaires absents / obsolètes | Journées irréalistes | H | MVP sans contrainte horaire stricte ; flag « non vérifié » |
| Licence / schéma DATAtourisme change | Casse ingestion | M | Couche d’adaptation, fixtures locales |
| Clustering k mal choisi | Jours déséquilibrés | M | MLflow compare k ; borne min/max POI/jour |
| Temps calcul trop long | UX morte | M | Limite nb POI ; precompute distances ; cache |
| Scraping refusé | Moins d’enrichissement | M | MVP DATAtourisme only |
| Scope creep budget/résa | Échec fil rouge | M | Hors scope écrit + revue mentor |
| Secrets dans le dépôt | Sécurité | L | `.env`, CI secrets scan basique |

## 5.2 Éthique & interprétabilité

- Montrer **métriques** (distance avant/après) plutôt qu’une boîte noire.  
- Éviter de « sur-recommander » des lieux payants sans transparence.  
- Pas de scoring qui discrimine des quartiers sans justification métier.  
- Documenter les biais du catalogue (couverture DATAtourisme ≠ exhaustivité).

## 5.3 Validation auprès du public cible

| Méthode | Quand |
| --- | --- |
| Entretiens guide Discovery (5-8) | Avant / pendant CDC |
| Démo interne équipe + mentor (carte) | Fin étape ML / API |
| Grille note 1-5 (KPI) | Chaque démo |
| Jeu de fixtures « gold » (ville pilote) | Tests régression |

## 5.4 Formation & recrutement (cadre Liora)

- Compétences à monter : Neo4j Cypher, clustering spatial, Docker multi-services.  
- Budget externe : 0 € prévu (stack open-source).  
- **Handicap - grille entretien technique (proposition) :**  
  - Proposer tiers-temps / pause sur live-coding.  
  - Alternative écrite au whiteboard.  
  - Canal avec référent handicap formation si besoin.  
  - Évaluer sur livrables async autant que sur oral chronométré.

## 5.5 Concurrence (optionnel - synthèse)

Maps / Wanderlog gagnent sur polish ; ORYVANEO gagne sur **pipeline DE reproductible**, data ouverte citée, métriques d’optimisation pédagogiques - positionnement **formation + demo technique**, pas concurrent grand public.

## 5.6 Pricing (optionnel)

Hors périmètre commercial V1. Si un jour : freemium (ville limitée gratuite / export PDF payant) - **non implémenté**.

## 5.7 Démarche

Chaque risque P0/P1 a un owner dans la roadmap et un test ou monitoring associé (voir `06-roadmap.md` et étape monitoring Liora).
