# Architecture MVC - ORYVANEO

Organisation du code selon **Modèle / Vue / Contrôleur**.

```
src/oryvaneo/
├── models/              # M - données & règles métier
│   └── package.py       # Activity, DayPlan, TransportLeg, PackageQuote
├── views/               # V - présentation
│   ├── pages/           # HTML par page
│   ├── partials/        # header.html, footer.html
│   └── static/
│       ├── css/         # brand, shared, CSS par page
│       ├── js/
│       │   ├── models/  # api.js (accès API côté navigateur)
│       │   ├── shared/  # layout.js
│       │   └── *.js     # contrôleurs de page (logique UI)
│       ├── libs/        # bibliothèques tierces
│       └── assets/
├── controllers/         # C - orchestration requêtes
│   ├── pages.py         # routes HTML + partials
│   └── packages.py      # API /api/v1/packages/quote
└── app.py               # assemblage MVC
```

| Couche | Rôle | Exemples |
| --- | --- | --- |
| **Modèle** | État et calculs métier | `build_demo_quote`, Pydantic |
| **Vue** | Ce que voit l’utilisateur | HTML, CSS, partials, assets |
| **Contrôleur** | Reçoit la requête, appelle le modèle, choisit la vue/réponse | `pages.py`, `packages.py`, JS de page |

Compatibilité : `oryvaneo.domain`, `oryvaneo.api`, `oryvaneo.web` restent des **shims** vers MVC.
