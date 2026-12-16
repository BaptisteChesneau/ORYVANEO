# Avancement projet

Tableau de bord consolidé (mise à jour avec l’architecture MVC et le front démo).  
Source détaillée diffusion : [`fiche-annonce-equipe.md`](fiche-annonce-equipe.md).

## Vue d’ensemble

| Bloc | Intitulé | % | Statut |
| --- | --- | --- | --- |
| A | Cadrage & marché | ~85 % | Fait (validation mentor restante) |
| B | Produit & parcours | ~45 % | Démo OK ; espace client à faire |
| C | Marque & expérience | ~80 % | Charte, pages, header/footer HTML |
| D | Technique | ~45 % | MVC + API + front structuré |
| E | Chantiers équipe | ~5 % | Data / ML / carte / ops à construire |
| F | Livrables école | ~15 % | CDC fort ; rapport plus tard |

## Bloc A - Cadrage

- CDC Partie 1 Liora complet sous [`cdc/`](cdc/)
- Pivot documenté : [`pivot-itineraire-liora.md`](pivot-itineraire-liora.md)
- Discovery, veille, SWOT, MVP, challenger, roadmap, modèle coûts

**Reste :** validation mentor.

## Bloc B - Produit & parcours

- Parcours Home → Résultats → Détail
- Devis transport + activités (fixtures)
- USP km évités affichée

**Reste :** carte interactive, édition fine, espace client.

## Bloc C - Marque & expérience

| Sous-livrable | Statut |
| --- | --- |
| Charte océan / lagon / soleil | Fait |
| Logo B Trajectoire | Fait |
| Home / Comment / Exemples | Fait |
| Résultats / Détail | Fait |
| Header / footer HTML partagés | Fait |
| Mentions / RGPD / cookies | Fait (stubs) |
| Favicon | À faire |
| Contacts réels | À faire |

## Bloc D - Technique

| Sous-livrable | Statut |
| --- | --- |
| Architecture MVC | Fait |
| `PackageQuote` + API quote | Fait |
| Front 1 page = 1 CSS + 1 JS | Fait |
| Tests + Ruff + CI | Fait |
| Auth / sessions | À faire |
| Persistence DB | À faire |
| Jobs ingestion | À faire |

## Bloc E - Ouvert pour l’équipe

| Chantier | Livrable | Profil |
| --- | --- | --- |
| E1 DATAtourisme | Ingestion + dataset pilote | Data / ETL |
| E2/E3 Postgres + Neo4j | Schémas + graphe | Data / Graphe |
| E4-E6 Clustering + TSP + MLflow | Jours + ordre + tracking | Graphe & ML |
| E8 Carte | Leaflet / MapLibre | Front |
| E9 Espace client | Auth + mes séjours | API + front |
| E10-E12 Ops | Compose, jobs, monitoring | API & plateforme |

## Bloc F - Livrables école

| Livrable | Statut |
| --- | --- |
| CDC Partie 1 | Brouillon prêt |
| Documentation projet intégrale | En cours / cet arbre `docs/` |
| Rapport final 20-30 p. | Plus tard |
| Slides soutenance | Plus tard |
| Fiche intro / fiche groupe | SAV-12 / SAV-13 |
