# ORYVANEO - Handoff Figma (sans API)

> Objectif : recréer ou coller rapidement les écrans dans Figma à partir des livrables Library (HTML + assets).  
> Pas besoin d’API Figma.  
> **Prompt Figma AI / Make (prêt à coller) :** `docs/figma-prompt.md`

## Frames à créer

| Frame | Taille (px) | Contenu |
| --- | --- | --- |
| `Home / Desktop` | **1440 × 900** (ou 1440 × 1024) | Hero full-bleed + sections |
| `Home / Mobile` | **390 × 844** | Même contenu empilé |
| `Results / Desktop` | **1440 × 900** | Barre contexte + filtres + liste |
| `Results / Mobile` | **390 × 844** | Liste + chips filtres |
| `Detail / Desktop` | **1440 × 900** | Titre + visuel + récap budget |
| `Detail / Mobile` | **390 × 844** | Empilé |

Organisation recommandée : page Figma `ORYVANEO UX` → sections `Zoning` / `Wireframes` / `HF` / `Prototype refs`.

## Styles Figma (alignés charte)

### Couleurs (Color styles)

| Nom | Hex |
| --- | --- |
| Océan | `#0E3A4F` |
| Lagon | `#1FB8A8` |
| Soleil | `#F0A202` |
| Écume | `#E8F1F4` |
| Nuit | `#0B1C24` |
| Blanc | `#FFFFFF` |

### Text styles

| Style | Police | Taille indicative |
| --- | --- | --- |
| Display / Marque | **Sora Bold** | 48-72 |
| H1 | Sora SemiBold | 36-48 |
| H2 | Sora SemiBold | 28-32 |
| Body | **Source Sans 3** Regular | 16-18 |
| Prix | **IBM Plex Mono** Medium | 20-28 |

Installer Sora, Source Sans 3, IBM Plex Mono via Google Fonts dans Figma (ou variables locales).

### Effets / règles

- Hero : overlay dégradé Océan→Nuit (~60-80 % opacity à gauche) sur photo full-bleed.
- Pas de cards dans le hero ; bande budget = champs + CTA à même le plan.
- Soleil uniquement accents / CTA budget (jamais fond large).
- Interdits : purple, cream `#F4F1EA`, glow néon, Inter.

## Assets à importer

| Asset | Chemin Library | Usage Figma |
| --- | --- | --- |
| Logo B Trajectoire | `media/brand/oryvaneo-logo-b-trajectoire.jpg` | Header (~32 px h) + marque hero |
| Hero côte / soleil | `media/ux/prototype/assets/hero-ocean-soleil.jpg` | Fond hero + thumbnails résultats |
| Copie mockups | `media/ux/mockups/logo.jpg`, `media/ux/mockups/hero-ocean-soleil.jpg` | Même assets, dossier maquettes |

Dans Figma : **Place image** (ou glisser-déposer) → rogner en `Fill` sur le frame hero (edge-to-edge, pas d’inset arrondi).

## Comment coller / recréer vite

### Option A - Capture HTML → Figma (le plus rapide)

1. Ouvrir localement :
   - Maquettes : `media/ux/mockups/home.html` (etc.)
   - Prototype : `media/ux/prototype/index.html`
2. Redimensionner la fenêtre à **1440** ou utiliser DevTools device **390**.
3. Capture plein écran (OS) ou extension « screenshot full page ».
4. Coller dans le frame Figma correspondant (`Cmd/Ctrl+V`) → `Flatten` si besoin.
5. Reconstruire les calques critiques (logo, texte, CTA) par-dessus pour l’éditabilité.

### Option B - html.to.design / Anima / Locofy

1. Servir le dossier (`npx serve media/ux/prototype` ou ouvrir fichier).
2. Importer l’URL `localhost` dans le plugin Figma choisi.
3. Nettoyer auto-layout ; appliquer les Color / Text styles ci-dessus.

### Option C - Recréation manuelle depuis zoning

1. Lire `docs/ux-zoning.md` (ASCII zones + règles).
2. Poser rectangles selon les zones `H1`, `Z-hero`, `Z-how`, `Z-ex`, `F1`.
3. Remplir avec styles + assets ; viser la maquette `media/ux/mockups/*.html` comme référence visuelle.

## Liens fichiers (Library)

| Livrable | Chemin |
| --- | --- |
| Zoning | `docs/ux-zoning.md` |
| Wireframes HTML | `media/ux/wireframes/` (`index.html`) |
| Maquettes HF | `media/ux/mockups/` (`home.html`, `results.html`, `detail.html`) |
| Prototype | `media/ux/prototype/index.html` |
| Charte | `docs/brand-identity.md` |

## Compte utilisateur (V1)

**Pas de frame « Connexion / Inscription » en V1.** L’expérience unique = budget → matching. Détail et checklist questions : `docs/ux-product-questions.md`. Compte optionnel = phase 2 seulement.

## Checklist import

- [ ] Frames 1440 et 390 créés pour Home / Résultats / Détail  
- [ ] Color styles hex exacts  
- [ ] Sora / Source Sans 3 / IBM Plex Mono  
- [ ] Logo B + hero photo placés  
- [ ] Hero = marque + 1 headline + 1 sous-texte + 1 CTA + image full-bleed  
- [ ] Aucune card dans le hero  
- [ ] Flux Home → Résultats → Détail documenté sur la page Prototype refs  

## Ouvrir le prototype (rappel)

```bash
cd /chemin/vers/store/media/ux/prototype
python3 -m http.server 8765
# → http://127.0.0.1:8765/
```

Ou double-clic sur `index.html` (les polices Google nécessitent le réseau).
