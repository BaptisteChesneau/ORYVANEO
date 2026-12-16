# ORYVANEO - Charte graphique (proposition)

> Statut : **validée** (cible principale : étudiants, jeunes actifs, familles à petit budget).  
> Usage : site public, deck, maquettes, assets logo.

## Positionnement visuel

Cible = **voyageurs budget** : clair, dynamique, rassurant (pas « discount cheap »).  
Direction : **océan + soleil** - confiance + évasion + énergie prix. Pas de purple/cream générique.

## Palette (officielle)

| Nom | Hex | Usage |
| --- | --- | --- |
| Océan | `#0E3A4F` | Fond hero sombre, header, boutons primaires |
| Lagon | `#1FB8A8` | Accent principal, liens, succès, CTAs secondaires |
| Soleil | `#F0A202` | Highlights offres, badges budget, CTA fort |
| Écume | `#E8F1F4` | Fonds de page clairs, cartes légères |
| Nuit | `#0B1C24` | Texte principal sur fond clair, footer |
| Blanc | `#FFFFFF` | Surfaces, contraste logo |

### Règles d’usage

- **Ratio** : ~60 % Écume/Blanc, ~25 % Océan/Nuit, ~10 % Lagon, ~5 % Soleil.
- **Soleil** : jamais en fond large ; uniquement accents et CTA « budget ».
- **Contraste** : texte Nuit sur Écume ; texte Blanc/Écume sur Océan ; Lagon sur Océan pour liens.
- **Interdits** : violet/indigo, dégradés purple→pink, fond crème `#F4F1EA`, glow néon.

### Dégradés autorisés (atmosphere)

- Hero : Océan `#0E3A4F` → Nuit `#0B1C24` (léger, vertical).
- Accent soft : Lagon 12 % opacity sur Écume (pas de bande saturée).

## Typographies

| Rôle | Police | Fallback | Notes |
| --- | --- | --- | --- |
| Display / titres | **Sora** | `system-ui` | Expressive, géométrique ; hero et H1-H2 |
| Corps / UI | **Source Sans 3** | `system-ui` | Lisibilité ; formulaires, tableaux, labels |
| Accents chiffres / budget | **IBM Plex Mono** | `ui-monospace` | Prix, scores, métriques data |

**À éviter en production site :** Inter, Roboto, Arial, Helvetica seule, Comic Sans, stacks « AI default ».

### Échelle indicative

- Hero marque : 48-72 px (Sora Bold)
- H1 : 36-48 px · H2 : 28-32 px · H3 : 20-24 px
- Corps : 16-18 px / line-height 1.5-1.6
- Prix : 20-28 px (IBM Plex Mono Medium)

## Slogan (propositions)

| # | Slogan | Commentaire |
| --- | --- | --- |
| 1 | **Voyagez plus loin, dépensez moins.** | Clair, mémorable, dualité voyage/budget |
| 2 | Votre budget. Notre boussole. | Entrée par le budget ; ton « guide intelligent » |
| 3 | Moins cher. Plus loin. Plus malin. | Rythme ternaire ; « malin » = data/ML |
| 4 | Le voyage au juste prix. | Sobre, institutionnel ; un peu générique |
| 5 | Partez loin, gardez votre budget. | Bénéfice client direct |

### Slogan officiel (validé)

**« Voyagez plus loin, dépensez moins. »**

Les options 2-3 restent en réserve pour sous-titres ou campagnes.

## Logo

**Retenu : B - Trajectoire** (validé Baptiste).

Fichier principal (transparent) : `/cursor/stores/self/media/brand/oryvaneo-logo-b-trajectoire.png`  
Variante header sombre : `oryvaneo-logo-b-trajectoire-on-dark.png`  
Archive JPG (fond clair) : `oryvaneo-logo-b-trajectoire.jpg`

| Concept | Statut | Fichier |
| --- | --- | --- |
| A - Boussole | Archivé | `oryvaneo-logo-a-boussole.jpg` |
| B - Trajectoire | **Officiel** | `oryvaneo-logo-b-trajectoire.jpg` |
| C - Vague + signal | Archivé | `oryvaneo-logo-c-vague-signal.jpg` |

### Contraintes logo

- Wordmark **ORYVANEO** lisible (header **~52-60 px** hauteur) ; **fond transparent**, pas de pavé blanc.
- Versions : couleur (Océan + Lagon + Soleil), monochrome Nuit, inversé Blanc.
- Pas d’emoji, pas de globe clipart générique saturé.

## Tone of voice (aperçu)

- Direct, positif, transparent sur les prix.
- Pas de promesse de « gratuit » ou « toujours le moins cher au monde ».
- Tech visible en back-office / soutenance ; site client en langage métier simple.

## Checklist validation Baptiste

- [x] Slogan **Voyagez plus loin, dépensez moins.**
- [x] Palette océan / lagon / soleil (cible budget)
- [x] Typo Sora / Source Sans 3 / IBM Plex Mono
- [x] Concept logo **B - Trajectoire**
