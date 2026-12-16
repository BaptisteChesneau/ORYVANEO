# Benchmark concurrentiel - planificateurs d’itinéraires

> Objectif : comparer des **offres marché réelles**, identifier les manques, et en déduire des **services ORYVANEO** à la hauteur **et** différenciants (sujet Liora *Itinéraire de vacances*).  
> Sources publiques 2024-2025 (fiches produit / comparatifs apps) - à actualiser avant soutenance.  
> Complète `02-veille.md`.

## 1. Périmètre concurrentiel

| Concurrent | Positionnement | Concurrent direct ? |
| --- | --- | --- |
| **Wanderlog** | Planificateur all-in-one : jours, carte, suggestions, budget, collab, AI Pro | **Oui** (parcours le plus proche) |
| **TripIt** | Organiseur de réservations (vols/hôtels via e-mail) | Adjacent (après booking, peu de découverte POI) |
| **Google Maps / My Maps** | Navigation + listes manuelles | **Oui** côté carte / habitudes |
| **Roadtrippers** | Road-trips, stops, coût essence | Adjacent (route A→B, pas city-break densifié) |
| **Komoot** | Outdoor / rando / vélo, routing sport | Adjacent (loisirs nature) |
| **GetYourGuide / Civitatis** | Marketplace d’activités | Adjacent (achat d’expériences, pas d’optimisation multi-jours) |
| **Citymapper** | Transit urbain temps réel | Adjacent (nav, pas séjour) |

Hors scope commercial V1 ORYVANEO : réservation / paiement (comme le CDC).

## 2. Grille de comparaison (fonctionnalités)

Légende : ● fort · ◐ partiel · ○ faible / absent

| Critère | Wanderlog | TripIt | Google Maps | Roadtrippers | **ORYVANEO cible** |
| --- | --- | --- | --- | --- | --- |
| Itinéraire **jour par jour** | ● | ◐ | ○ | ◐ | ● |
| Carte colorée par jour | ● | ○ | ◐ | ● | ● |
| Suggestions d’attractions | ● | ○ | ● | ● | ● (DATAtourisme) |
| **Optimisation multi-jours auto** (clustering) | ◐ (souvent manuel / AI opaque) | ○ | ○ | ◐ (route) | **● (explicite)** |
| Plus court chemin / ordre dans la journée | ◐ | ○ | ◐ (2 points) | ● (route) | **● (mesurable)** |
| Transparence algo / métriques (km économisés) | ○ | ○ | ○ | ○ | **● USP** |
| Sources data ouvertes citées | ○ | ○ | ○ | ○ | **● USP (DATAtourisme)** |
| Import réservations / vols | ◐ | ● | ○ | ○ | ○ (hors MVP) |
| Collab groupe | ● | ◐ | ◐ | ◐ | ○ puis P2 |
| Budget / dépenses | ● | ○ | ○ | ◐ (fuel) | ○ (hors cœur ; option P3) |
| Compte / espace client | Souvent | Oui | Google | Oui | **Oui (parcours cible)** ; démo sans compte d’abord |
| Offline | Pro | Pro | ◐ | Pro | ○ local démo |
| Expliquabilité ML / MLflow | ○ | ○ | ○ | ○ | **● (fil rouge DE)** |
| Stack ouverte / reproductible | ○ | ○ | ○ | ○ | **● USP formation + confiance** |

## 3. Forces & faiblesses (regard critique)

### Wanderlog
- **+** UX mature, carte par jour, collab, découverte, budget, AI.  
- **−** Boîte noire ; data propriétaire ; freemium ; peu d’ancrage **données ouvertes FR** ; optimisation spatiale pas présentée comme métrique vérifiable.  
- **Leçon** : viser le même niveau de clarté *jour + carte*, sans tenter de tout copier (collab, AI chat, budget).

### TripIt
- **+** Excellent sur l’organisation post-réservation.  
- **−** Faible découverte POI / carte riche / optimisation de visite.  
- **Leçon** : ne pas se battre sur l’inbox des billets en V1.

### Google Maps
- **+** Habitude utilisateur, trafic, couverture.  
- **−** Aucun « séjour de N jours » intelligent ; listes manuelles.  
- **Leçon** : exporter / renvoyer vers Maps en P2 ; le cœur ORYVANEO = **avant** la navigation.

### Roadtrippers / Komoot
- **+** Forts sur un mode de déplacement précis.  
- **−** Moins adaptés au **city-break dense** FR (POI DATAtourisme).  
- **Leçon** : rester focalisé **urbain / séjour**, pas road-trip US.

## 4. Trous de marché → services « à la hauteur » et « ultra uniques »

### Services **à la hauteur** (parité avec le marché - table stakes)

Sans ça, on n’est pas crédible face à Wanderlog / Maps :

1. **Entrée simple** : ville + durée + intérêts  
2. **Vue jour par jour** + liste ordonnée de lieux  
3. **Carte** avec distinction visuelle des jours  
4. **Temps / distances** entre étapes (même approximatifs)  
5. **Mobile responsive**, sans friction compte en V1  
6. **Relancer** avec d’autres intérêts  

### Services **ultra uniques** (différenciation ORYVANEO)

Ce que les concurrents grand public ne vendent **pas** (ou pas de façon transparente) :

| # | Service unique | Pourquoi c’est unique | Preuve à montrer |
| --- | --- | --- | --- |
| U1 | **Clustering spatial explicite** → 1 cluster = 1 jour | Wanderlog laisse souvent le drag manuel / AI opaque | Métrique cohérence + silhouette / distance intra-cluster |
| U2 | **Score « km évités »** vs ordre aléatoire / liste brute | Aucun concurrent grand public ne le met en avant | Avant / après sur le détail |
| U3 | **Data ouverte FR citée** (DATAtourisme) + fraîcheur | Différence licence / confiance / pédagogie | Badge source + âge dataset |
| U4 | **Pipeline Data Engineering visible** (ETL → Neo4j → MLflow → API) | Positionnement formation + B2B offices tourisme | Schéma + runs MLflow |
| U5 | **Graphe Neo4j** comme moteur métier (pas seulement une UI) | Différence technique durable | Cypher / plus court chemin |
| U6 | **Sans compte / sans paiement** en V1 | Moins de friction que freemium US | Parcours démo immédiat |
| U7 | **Explicabilité** : « pourquoi ce jour / cet ordre » | Rare côté apps voyage | Texte + métriques sous chaque journée |

### Ce qu’on assume de **ne pas** copier (volontairement)

- Inbox réservations type TripIt  
- Marketplace billetterie type GetYourGuide  
- Social / collab temps réel type Wanderlog (P2+)  
- AI chat générique sans métrique  

→ Moins de surface, **plus de profondeur** sur l’optimisation spatiale transparente.

## 5. Proposition de valeur (synthèse pitch)

> **ORYVANEO** ne remplace pas Google Maps ni Wanderlog sur tout le voyage.  
> Il est **le moteur qui construit un séjour urbain FR cohérent** : journées géographiquement saines, ordre de visite mesurable, données ouvertes traçables - **sans réserver à votre place**.

## 6. Impacts produit (priorisation)

| Priorité | Service | Origine |
| --- | --- | --- |
| P0 | Parité : formulaire + jours + carte démo + détail lieux | Table stakes |
| P0 | U1 + U2 + U3 (clustering, km évités, source data) | USP |
| P1 | Horaires / durée visite dans le scoring | Sujet Liora + écart Wanderlog |
| P1 | Export vers Google Maps | Habitude marché |
| P2 | Collab légère / partage lien | Parité Wanderlog partielle |
| P3 | Budget séjour / météo | Optionnel Liora « pour aller plus loin » |

## 7. Risques concurrentiels

| Risque | Mitigation |
| --- | --- |
| Wanderlog ajoute une « AI optimize days » opaque | Nous montrons **les chiffres** (km, clusters) |
| Perception « encore une app voyage » | Message : **moteur data FR + explicabilité**, pas super-app |
| Couverture POI inférieure à Google | Zone pilote excellente > couverture mondiale médiocre |
| Utilisateurs veulent réserver | Partenariat / liens externes plus tard - pas le cœur V1 |

## 8. Sources (à noter en bas de page rapport)

- Comparatifs Wanderlog / TripIt / Roadtrippers (blogs produit & presse voyage 2024)  
- Fiches App Store / Play (notes, positionnement)  
- Documentation DATAtourisme (licence)  
- Sujet Liora `docs/liora/sujet-itineraire-de-vacances.pdf`

*Les chiffres de notes / pricing évoluent : re-vérifier avant le rapport final.*
