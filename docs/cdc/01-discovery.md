# 1 - Discovery (comprendre le besoin)

> Livrable Liora : Experience Map **et** guide d’entretien + données / analyses / KPIs.  
> Cible : voyageurs qui veulent **partir sans trop dépenser** (étudiants, familles, jeunes actifs…).  
> Persona illustration : **Léa**, ~24 ans, budget limité, city-break 4 jours.

## 1.1 Why / What / Value

| | Contenu |
| --- | --- |
| **Why** | Les voyageurs perdent du temps à empiler POI dans Maps / blogs sans ordre cohérent ; journées trop chargées ou trajets zigzags. |
| **What** | Une app qui, à partir d’une ville (ou zone), d’une durée et de centres d’intérêt, propose un **itinéraire jour par jour** optimisant trajet + visite. |
| **Value** | Moins de friction de préparation, programme réaliste, transparent sur distances / durées ; base data ouverte (DATAtourisme). |

## 1.2 Clientèle cible (tranches / segments)

| Segment | Âge indicatif | Enjeu |
| --- | --- | --- |
| Étudiants / jeunes actifs | ~18-28 | Budget serré, city-breaks |
| Jeunes couples / amis | ~25-40 | Séjours courts, devis clair |
| Familles | parents ~30-50 | Coût maîtrisé + journées réalistes |
| Voyageurs malins | 18-55+ | Rapport prix / expériences |

**Persona illustration - Léa (city-break low cost)**

- ~24 ans, étudiante / jeune active, part 3-5 jours quand le budget le permet.  
- Outils actuels : Google Maps, Instagram, articles « top 10 », parfois GetYourGuide.  
- Douleurs : liste de lieux sans ordre ; trajets mal estimés ; coût transport + activités flou ; freemium cher.  
- Attente : plan **simple**, devis **prix bas / lisible**, espace client pour retrouver ses séjours.

## 1.3 Experience Map (parcours actuel → cible)

| Étape | Faire / penser / ressentir (aujourd’hui) | Opportunité ORYVANEO |
| --- | --- | --- |
| Inspiration | Scroll réseaux, FOMO, idées dispersées | Entrée par **ville + centres d’intérêt** |
| Collecte POI | 15 onglets Maps / blogs | Catalogue POI DATAtourisme filtré |
| Organisation | Drag manuel, oubli de distances | **Clustering** → journées cohérentes |
| Optimisation trajet | Rarement faite | **Plus court chemin** dans chaque journée |
| Vérif. horaires | Souvent oubliée | Enrichissement horaires (si dispo) - post-MVP |
| Sur place | Improvisation, stress | Export / vue carte jour J |
| Après | « On a mal cadencé » | KPI : note itinéraire, trajets totaux |

## 1.4 Guide d’entretien (à mener - 5 à 8 personnes)

**Profils :** voyageurs 20-40 ans ; 1-2 agents / offices tourisme si accessibles.

1. Comment préparez-vous un séjour de 3-7 jours dans une ville inconnue ?  
2. Combien de temps y consacrez-vous avant le départ ?  
3. Qu’est-ce qui vous frustre le plus (trajets, horaires, trop de lieux…) ?  
4. Utilisez-vous une carte partagée ? Avec qui ?  
5. Accepteriez-vous un ordre de visite **proposé** si vous pouvez le modifier ?  
6. Quelles infos sont indispensables (durée visite, ouverture, ticket, accessibilité) ?  
7. Budget outil : gratuit vs freemium - seuil acceptable ?  
8. Données perso / localisation : jusqu’où êtes-vous à l’aise ?

*Les réponses réelles remplaceront les hypothèses de cette discovery.*

## 1.5 Données utiles pour analyser le problème

| Famille | Exemples | Usage |
| --- | --- | --- |
| POI | DATAtourisme (label, geo, commune, types) | Cœur catalogue |
| Thèmes | Extraire depuis URL / taxonomie (text mining) | Filtre centres d’intérêt |
| Horaires / durée visite | Compléments scrapés ou ouverts | Réalisme journées |
| Notes / avis | Sources ouvertes ou partenaires (CGU) | Ranking optionnel |
| Transport local | Distances à vol d’oiseau puis graphe / OSRM | Coût trajet |
| Météo | API open-meteo (post-MVP) | Indoor / outdoor |

## 1.6 KPIs retenus (état actuel → cible produit)

| KPI | Type | Pourquoi | Baseline (hyp.) | Cible MVP |
| --- | --- | --- | --- | --- |
| Temps de trajet total / séjour | Modèle | Mesure l’optimisation | Non mesuré (manuel) | −20 % vs ordre aléatoire seed |
| Cohérence spatiale des journées | Modèle | Clustering utile | - | Score silhouette / distance intra-cluster |
| Temps de calcul d’un itinéraire | Technique | UX interactive | - | < 3 s pour ≤ 40 POI |
| Fraîcheur POI (âge max dataset) | Technique | Confiance data | - | < 7 jours après pipeline auto |
| Note utilisateur de l’itinéraire | Business | Valeur perçue | - | ≥ 4/5 sur démos internes |
| Part d’itinéraires acceptés sans modif. | Business | Pertinence | - | Mesure exploratoire en soutenance |

## 1.7 Cartographie des ressources (équipe formation)

| Ressource | État |
| --- | --- |
| Compétences | Data Eng. (Python, SQL, ETL, ML, Docker, CI) - 3-4 personnes |
| Infra | GitHub, Docker local ; cloud limité formation |
| Data | DATAtourisme (licence à respecter) ; pas de budget API payantes au jour 1 |
| Mentor / Project Leader | Check-in / sprint Liora |
| Hors équipe | Mentor ≠ membre ; pas de budget marketing |

## 1.8 Besoins priorisés (roadmap produit)

| Priorité | Besoin |
| --- | --- |
| P0 | Ville + durée + intérêts → journées clusterisées + ordre optimisé + carte |
| P1 | Horaires / durée visite dans le scoring |
| P2 | Recommandation de POI supplémentaires |
| P3 | Météo, budget séjour, avis hébergements |
