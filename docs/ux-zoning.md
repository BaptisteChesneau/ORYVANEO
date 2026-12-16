# ORYVANEO - Zoning UX (desktop + mobile)

> Cible : étudiants, jeunes actifs, familles budget.  
> Principe : le client annonce son **budget** ; la plateforme propose transport + hébergement.  
> Frames de référence : **1440×900** (desktop), **390×844** (mobile).  
> Charte : `docs/brand-identity.md` · Logo B Trajectoire.

## Principes de composition

| Règle | Application |
| --- | --- |
| Une composition hero | Premier viewport = marque + 1 headline + 1 sous-texte + 1 groupe CTA + image full-bleed |
| Marque dominante | Wordmark / logo hero-level, pas un simple item de nav |
| Pas de cards dans le hero | Formulaire budget intégré en bande ou panneau, sans carte flottante |
| Pas de clutter hero | Interdits : stats, badges détachés, listing, adresse, promos |
| Couleurs | Océan `#0E3A4F`, Lagon `#1FB8A8`, Soleil `#F0A202`, Écume `#E8F1F4`, Nuit `#0B1C24` |
| Typo | Sora (titres), Source Sans 3 (UI), IBM Plex Mono (prix) |

---

## 1. Home - budget-first

### Desktop 1440

```
┌──────────────────────────────────────────────────────────────┐
│ HEADER (Océan, h~64)                                         │
│ [Logo 32h]  ORYVANEO          Rechercher  Comment ça marche  │
│                                           (pas de Connexion) │
├──────────────────────────────────────────────────────────────┤
│ HERO FULL-BLEED (min-h ~100vh − header)                      │
│ Fond : photo côte / océan + dégradé Océan→Nuit (lisibilité)  │
│                                                              │
│   LOGO / WORDMARK  (Sora Bold ~56-72)                        │
│   Headline unique : « Voyagez plus loin, dépensez moins. »   │
│   Sous-texte (1 phrase) : budget → meilleures combinaisons   │
│                                                              │
│   ┌─ BANDE BUDGET (pas une card) ─────────────────────────┐  │
│   │ Budget max [____€]  Départ [FR]  Nuits [3-14]  [CTA] │  │
│   └───────────────────────────────────────────────────────┘  │
│   CTA primaire Soleil ou Lagon : « Trouver mon séjour »      │
│                                                              │
│   (image edge-to-edge - pas d’inset, pas de collage)         │
└──────────────────────────────────────────────────────────────┘
│ SECTION 2 - Comment ça marche (1 job)                        │
│ Titre + 1 phrase · 3 étapes horizontales (sans cards lourdes)│
├──────────────────────────────────────────────────────────────┤
│ SECTION 3 - Exemples de budgets (1 job)                      │
│ Titre + 1 phrase · 3 offres illustratives (après le fold)    │
├──────────────────────────────────────────────────────────────┤
│ FOOTER Nuit - liens légaux, contact formation                │
└──────────────────────────────────────────────────────────────┘
```

**Zones nommées**

| ID | Zone | Contenu |
| --- | --- | --- |
| H1 | Header | Logo, 2-3 liens - **pas de compte V1** (voir `docs/ux-product-questions.md`) |
| Z-hero | Hero | Marque, slogan, sous-texte, bande budget + CTA |
| Z-how | Comment ça marche | Budget → matching → choix |
| Z-ex | Exemples | 3 séjours fictifs (prix mono) |
| F1 | Footer | Mentions, pas de paiement réel |

### Mobile 390

```
┌────────────────────┐
│ ≡  [Logo]          │  Header compact
├────────────────────┤
│ HERO FULL-BLEED    │
│ Marque             │
│ Headline (wrap)    │
│ Sous-texte         │
│ Budget [____€]     │  Champs empilés
│ Départ / Nuits     │
│ [ CTA full-width ] │
│ (photo fond)       │
├────────────────────┤
│ Comment ça marche  │  Étapes empilées
├────────────────────┤
│ Exemples           │
├────────────────────┤
│ Footer             │
└────────────────────┘
```

---

## 2. Résultats - liste filtrée par budget

### Desktop 1440

```
┌──────────────────────────────────────────────────────────────┐
│ HEADER (identique)                                           │
├──────────────────────────────────────────────────────────────┤
│ BARRE CONTEXTE (Écume)                                       │
│ Budget 450 € · Paris · 7 nuits · [Modifier]                  │
│ Tri : Prix ↑ | Score | Durée     Filtres : Transport | Hosp. │
├──────────────┬───────────────────────────────────────────────┤
│ FILTRES      │ LISTE RÉSULTATS                               │
│ (~240 px)    │ Rangée séjour (pas « dashboard ») :           │
│ Transport    │  [visuel] Destination · nuits · score         │
│ Hébergement  │  Prix total (Plex Mono) · reste budget        │
│ Escales      │  [Voir le détail →]                           │
│              │  … 6-8 items fictifs …                        │
│              │ Pagination simple                             │
└──────────────┴───────────────────────────────────────────────┘
│ FOOTER                                                       │
└──────────────────────────────────────────────────────────────┘
```

**Notes**

- Entrée depuis home avec query `?budget=450&from=PAR&nights=7` (prototype).
- Une seule colonne de résultats dominante ; filtres secondaires.
- Afficher clairement le **reste de budget** (transparence prix).

### Mobile 390

```
┌────────────────────┐
│ ←  Résultats       │
│ Budget 450 € · …   │
│ [Filtres] [Tri]    │  Sheet / drawer
├────────────────────┤
│ Card-list item ×n  │  Interaction = liste, OK cards ici
│ …                  │
└────────────────────┘
```

Les « cards » sont autorisées **uniquement** comme conteneurs d’interaction liste (hors hero).

---

## 3. Détail séjour

### Desktop 1440

```
┌──────────────────────────────────────────────────────────────┐
│ HEADER                                                       │
├──────────────────────────────────────────────────────────────┤
│ FIL D’ARIANE : Résultats > Lisbonne 7 nuits                  │
│                                                              │
│ TITRE séjour + prix total (Soleil accent sur badge budget)   │
│ Sous-ligne : reste budget / score économie                   │
├────────────────────────────┬─────────────────────────────────┤
│ VISUEL / CARTE (full zone) │ RÉCAP BUDGET                    │
│                            │ Transport …… €                  │
│                            │ Hébergement … €                 │
│                            │ Total ……… €  / Budget …… €      │
│                            │ [Retour résultats]              │
│                            │ (pas de paiement réel)          │
├────────────────────────────┴─────────────────────────────────┤
│ DÉTAIL TRANSPORT (vols / train fictifs)                      │
│ DÉTAIL HÉBERGEMENT                                           │
│ FOOTER                                                       │
└──────────────────────────────────────────────────────────────┘
```

### Mobile 390

```
┌────────────────────┐
│ ← Détail           │
│ Titre + prix       │
│ Visuel full-bleed  │
│ Récap budget       │
│ Transport          │
│ Hébergement        │
│ CTA sticky option. │  « Retour » / « Autre idée »
└────────────────────┘
```

---

## Parcours prototype (sans backend)

```
Home (budget) → Résultats (liste fictive) → Détail séjour
```

Données : JSON / objets JS locaux (budgets 250-800 €, départs FR, Europe, 3-14 nuits).

## Fichiers associés

| Livrable | Chemin Library |
| --- | --- |
| Wireframes | `media/ux/wireframes/` |
| Maquettes HF | `media/ux/mockups/` |
| Prototype | `media/ux/prototype/index.html` |
| Handoff Figma | `docs/ux-figma-handoff.md` |
| Hero image | `media/ux/prototype/assets/hero-ocean-soleil.jpg` |
