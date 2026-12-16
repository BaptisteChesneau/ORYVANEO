# Cahier des charges - archive (budget-first)

> **Statut : archivé logiquement.**  
> Ce document décrit l’ancien positionnement *budget → transport + hébergement*.  
> Le cadrage actif est le **CDC Partie 1 Liora** (Itinéraire de vacances).

## Où lire le CDC actif

| Ressource | Chemin |
| --- | --- |
| Index CDC Liora | [`cdc/README.md`](cdc/README.md) |
| Discovery → Roadmap | [`cdc/01-discovery.md`](cdc/01-discovery.md) … [`cdc/06-roadmap.md`](cdc/06-roadmap.md) |
| Modèle agence / coûts | [`cdc/07-modele-agence-couts.md`](cdc/07-modele-agence-couts.md) |
| Pivot | [`pivot-itineraire-liora.md`](pivot-itineraire-liora.md) |
| Contexte | [`project-context.md`](project-context.md) |
| Produit | [`produit.md`](produit.md) |

## Pourquoi conserver ce fichier

Référence historique pour comprendre l’écart avec le sujet catalogue Liora, et ce qui a été réutilisé (scaffold Python, CI, charte, logo) vs abandonné (cœur métier Amadeus / front budget-first).

## Synthèse de l’ancien brief (ne plus implémenter tel quel)

- Client indique un **budget** ; plateforme propose transport + hébergement scorés.
- Sources tarifaires type Amadeus ; scraping interdit par défaut.
- Fil rouge formation en 5 étapes (collecte → store → ML → API → ops).
- Hors scope : paiement réel, app native, couverture mondiale.

Pour toute nouvelle rédaction ou validation mentor, partir de **`docs/cdc/`**, pas de ce fichier.
