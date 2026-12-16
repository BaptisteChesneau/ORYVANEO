# Prompt Figma - ORYVANEO

Copier-coller dans Figma AI / Figma Make (ou générateur de frames). Une seule passe ou découper par section.

---

## Prompt complet

```
Design a travel product UI kit and screen flow for ORYVANEO, a smart low-cost travel agency.

PRODUCT POSITIONING
- Brand: ORYVANEO
- Slogan: « Voyagez plus loin, dépensez moins. »
- Unique experience: BUDGET-FIRST. User enters max budget; system recommends transport + lodging combinations under that cap and shows remaining budget.
- Not a generic Booking/Expedia clone. No booking/payment. Training prototype.
- Target: students, young professionals, budget families. Tone: clear, optimistic, trustworthy - not “cheap/discount trash”.
- Language: French UI copy.
- V1: NO user account, NO “Connexion” / “Sign in” in header or hero. Optional account later only for favorites/alerts.

BRAND SYSTEM (strict)
Colors (create Figma color styles):
- Océan #0E3A4F - header, primary surfaces, dark hero base
- Lagon #1FB8A8 - links, secondary CTA, success accents
- Soleil #F0A202 - primary budget CTA and budget highlights only (never large backgrounds)
- Écume #E8F1F4 - page backgrounds
- Nuit #0B1C24 - body text on light
- Blanc #FFFFFF - surfaces

Typography (create text styles):
- Display / brand: Sora Bold 48-72
- H1/H2: Sora SemiBold 36-48 / 28-32
- Body/UI: Source Sans 3 Regular 16-18
- Prices: IBM Plex Mono Medium 20-28
Avoid Inter, Roboto, Arial. No purple/indigo themes, no cream #F4F1EA, no neon glow, no emoji.

Logo: wordmark ORYVANEO + “trajectory” mark (arc path from orange start dot to teal end circle). Place ~32px tall in header; large brand wordmark in hero.

FRAMES TO CREATE (page: “ORYVANEO UX”)
Sections: Zoning | Wireframes | High-fidelity | Prototype links

Desktop 1440×900 and Mobile 390×844 for each:
1) Home
2) Results
3) Detail

A) ZONING (gray blocks, labels only)
- Home: header | full-bleed hero plane | brand + slogan + one short line + budget form (budget, departure, nights, CTA) | optional below-fold “how it works” only - NO cards in hero, NO stats strip, NO promo badges overlay
- Results: header | context bar (budget chip, route, nights, sort) | filters | list of trip rows
- Detail: header | title + score + remaining budget | visual | budget recap (transport, lodging, total, announced budget) | transport/lodging details

B) WIREFRAMES (low-fi, black/gray lines, placeholder boxes)
Same structure; real French labels; no color except grayscale.

C) HIGH-FIDELITY MOCKUPS
Home / Desktop (hero rules - critical):
- One composition, edge-to-edge hero photo (coastal sunset / ocean travel atmosphere) as dominant background - NOT inset card, NOT side panel collage
- Dark ocean→night gradient overlay on left for text readability
- First viewport only: brand ORYVANEO (hero-level), slogan, one supporting sentence, one CTA group (budget fields + Soleil button “Trouver mon séjour”)
- No floating badges, no cards in hero, no stats
- Sample defaults: budget 450 €, départ Paris, 7 nuits
- Header: logo + links “Comment ça marche”, “Exemples”, “Explorer” - no login

Results / Desktop:
- Dark header with logo + “Modifier la recherche”
- Context: Budget 450 € · Paris → Europe · 7 nuits · Tri prix
- Left filters (illustrative): Vol, Train, Hostel/studio, Hôtel 3★+
- List rows (not heavy card chrome unless needed for interaction): destination, SCORE A/B, transport+lodging line, price in mono, “reste X €”
- Sample: Prague 307 €, Valence 371 €, Porto 398 €, Lisbonne 412 €, Barcelone 445 €

Detail / Desktop (example Lisbonne):
- Breadcrumb Résultats > Lisbonne · 7 nuits
- Title + Score A + reste budget 38 € on 450 € (Soleil on remaining amount)
- Large destination visual + “Récap budget” panel: Transport 168 €, Hébergement 244 €, Total 412 €, Budget annoncé 450 €
- CTA Lagon “Retour résultats”
- Footer note: « Prototype formation - aucune réservation ni paiement réel. »
- Section Transport details below

Mobile: stack same content; budget form vertical; filters as chips; list full width.

D) PROTOTYPE
Connect: Home CTA → Results; result row → Detail; Detail back → Results; Modifier → Home.
Hotspots on primary buttons only.

OUTPUT
- Auto-layout where sensible
- Named layers
- Color + text styles applied
- Separate frames for Zoning / Wireframe / HF per screen
- Keep visual hierarchy: brand first on home, budget CTA as strongest action
```

---

## Variante courte (si limite de tokens)

```
ORYVANEO - agence low cost intelligente. FR. Budget-first (pas de compte V1).
Charte: Océan #0E3A4F, Lagon #1FB8A8, Soleil #F0A202, Écume #E8F1F4, Nuit #0B1C24. Typos Sora / Source Sans 3 / IBM Plex Mono.
Frames 1440 et 390: Home (hero full-bleed marque+slogan+formulaire budget, pas de cards), Résultats (liste sous plafond + reste €), Détail (récap transport/hébergement).
Slogan: Voyagez plus loin, dépensez moins. CTA Soleil « Trouver mon séjour ». Prototype Home→Résultats→Détail.
```
