# Produit ORYVANEO

Synthèse produit alignée sur le sujet Liora **Itinéraire de vacances** et le CDC Partie 1.

## Promesse

> Choisissez une ville, une durée et vos centres d’intérêt : ORYVANEO propose un **itinéraire jour par jour**, des journées géographiquement cohérentes, un ordre de visite qui réduit les trajets, et un **devis transparent** (transport + activités).

Sans réservation, sans paiement, sans compte obligatoire (MVP formation).

## Slogans

| Type | Formulation |
| --- | --- |
| Marque | Voyagez plus loin, dépensez moins. |
| Produit (site) | Itinéraire clair, devis transparent. |
| Recrutement | Garde le prix bas pour mieux faire briller le service. |

## USP (différenciation)

1. **Itinéraire jour par jour** - clustering spatial + ordre de visite
2. **Devis type agence** - transport AR + activités dans le même récap
3. **Preuves data** - km évités mesurables, DATAtourisme cité, MLflow (cible)
4. **Prix bas volontaire** - parité confort parcours vs marché ; prix du service sous le freemium concurrent pour faire parler l’optimisation

Détail concurrence : [`cdc/02b-concurrents-marche.md`](cdc/02b-concurrents-marche.md).  
Modèle de coûts : [`cdc/07-modele-agence-couts.md`](cdc/07-modele-agence-couts.md).

## Clientèle cible

Fil rouge : partir en vacances **sans forcément trop dépenser**. Continuum **Étudiants → familles**.

| Segment | Âge indicatif | Enjeu |
| --- | --- | --- |
| Étudiants / jeunes actifs | ~18-28 | Budget serré, city-breaks |
| Jeunes couples / amis | ~25-40 | Séjours courts, devis clair |
| Familles | parents ~30-50 | Coût maîtrisé + journées réalistes |
| Voyageurs malins | 18-55+ | Rapport prix / expériences |

Persona illustration (discovery) : **Léa**, ~24 ans - voir [`cdc/01-discovery.md`](cdc/01-discovery.md).

## Parcours utilisateur (démo actuelle)

```
Home (ville / dates / envies)
  → Résultats (devis + jours)
    → Détail jour (activités + récap)
```

Pages support : Comment ça marche · Exemples · Mentions / RGPD / Cookies.

Carte interactive Leaflet/MapLibre : **à venir** (chantier E8).  
Espace client (auth + mes séjours) : **à venir** (chantier E9).

## Périmètre formation

| Inclus | Exclus (V1) |
| --- | --- |
| Europe, départs France | Réservation / paiement réel |
| Séjours 3-14 nuits (cible) | Scraping tarifaire non autorisé |
| Prototype API + front | App native |
| Mentions source DATAtourisme | SLA commercial 24/7 |

## MVP technique (cible Liora)

| Priorité | Fonction |
| --- | --- |
| P0 | Ville + durée + intérêts → POI filtrés |
| P0 | Clustering → 1 cluster ≈ 1 jour |
| P0 | Plus court chemin / TSP dans chaque jour |
| P0 | Métriques km / temps + MLflow |
| P0 | Front carte (cible) ; démo actuelle = liste + devis fixtures |
| P1 | Horaires / durée visite |
| Hors scope | Compte payant, booking |

Détail : [`cdc/04-mvp.md`](cdc/04-mvp.md).

## Marque & UX

- Charte : [`brand-identity.md`](brand-identity.md)
- Logo B Trajectoire : [`brand/`](brand/)
- Zoning / handoff : [`ux-zoning.md`](ux-zoning.md), [`ux-figma-handoff.md`](ux-figma-handoff.md)
