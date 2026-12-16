# Documentation ORYVANEO

Index de la documentation **complète** du projet (formation Data Engineering · sujet Liora *Itinéraire de vacances*).

> Statut global : **vivant** - synchronisé dépôt GitHub ↔ store projet.  
> Langue : français · Pas de tiret cadratin dans les rédactions.

---

## Démarrer ici

| Document | Contenu |
| --- | --- |
| [Guide de démarrage](guide-demarrage.md) | Install, run local, tests, CI |
| [Contexte projet](project-context.md) | Identité, pivot Liora, décisions |
| [Produit](produit.md) | Promesse, USP, clientèle, parcours |
| [Avancement](avancement.md) | Tableau de bord blocs A-F |

## Cahier des charges (Partie 1 Liora)

Index détaillé : [`cdc/README.md`](cdc/README.md)

| # | Étape | Fichier |
| --- | --- | --- |
| 1 | Discovery | [`cdc/01-discovery.md`](cdc/01-discovery.md) |
| 2 | Veille | [`cdc/02-veille.md`](cdc/02-veille.md) |
| 2b | Concurrents & USP | [`cdc/02b-concurrents-marche.md`](cdc/02b-concurrents-marche.md) |
| 3 | SWOT | [`cdc/03-swot.md`](cdc/03-swot.md) |
| 4 | MVP | [`cdc/04-mvp.md`](cdc/04-mvp.md) |
| 5 | Challenger | [`cdc/05-challenger.md`](cdc/05-challenger.md) |
| 6 | Roadmap | [`cdc/06-roadmap.md`](cdc/06-roadmap.md) |
| 7 | Modèle agence / coûts | [`cdc/07-modele-agence-couts.md`](cdc/07-modele-agence-couts.md) |

Ancien CDC budget-first (archivé logiquement) : [`cahier-des-charges.md`](cahier-des-charges.md).  
Pivot sujet : [`pivot-itineraire-liora.md`](pivot-itineraire-liora.md).  
Sources école : [`liora/`](liora/).

## Technique

| Document | Contenu |
| --- | --- |
| [Architecture](architecture.md) | Vue d’ensemble pipeline + app |
| [Architecture MVC](architecture-mvc.md) | `models/` · `views/` · `controllers/` |
| [API](api.md) | Endpoints, contrats JSON, exemples |
| [Contribution](contribution.md) | Branches, CI, conventions |

## Marque & UX

| Document | Contenu |
| --- | --- |
| [Identité de marque](brand-identity.md) | Palette, typos, slogan, logo |
| [Assets logo](brand/) | PNG / JPG Trajectoire |
| [UX zoning](ux-zoning.md) | Structure des écrans |
| [UX questions produit](ux-product-questions.md) | Décisions UI ouvertes |
| [UX handoff Figma](ux-figma-handoff.md) | Passage maquettes → front |
| [Prompt Figma](figma-prompt.md) | Brief génération / reprise |
| [UX media](ux/) | Pointeurs exports |

## Équipe & diffusion

| Document | Contenu |
| --- | --- |
| [Fiche annonce équipe](fiche-annonce-equipe.md) | Recrutement coéquipiers DE |
| [Fiche annonce PDF](fiche-annonce-equipe.pdf) | Version figée diffusion |
| Fiche d’intro | À venir (SAV-12) |
| Fiche du groupe | À venir après constitution (SAV-13) |

## Arborescence `docs/`

```
docs/
├── README.md                 ← cet index
├── guide-demarrage.md
├── project-context.md
├── produit.md
├── avancement.md
├── architecture.md
├── architecture-mvc.md
├── api.md
├── contribution.md
├── brand-identity.md
├── brand/                    ← logos
├── cahier-des-charges.md     ← archive budget-first
├── pivot-itineraire-liora.md
├── cdc/                      ← CDC Partie 1 Liora
├── liora/                    ← sujets école
├── fiche-annonce-equipe.md
├── fiche-annonce-equipe.pdf
├── ux-*.md · figma-prompt.md
└── ux/
```

## README racine

Le [`README.md`](../README.md) du dépôt résume installation + front démo.  
Toute la profondeur produit / CDC / API vit ici sous `docs/`.
