# ORYVANEO - Questions produit avant maquettes

> Objectif : se poser les **bonnes questions** pour viser une **expérience unique**, pas une copie d’OTA générique.  
> Statut : recommandation UX (à valider Baptiste / mentor).

## 1. Qu’est-ce qui doit être unique ?

Pour ORYVANEO, l’expérience différenciante n’est **pas** le compte, ni la réservation.

| Priorité | Expérience | Pourquoi |
| --- | --- | --- |
| **1 - cœur** | **Budget d’abord** → combinaisons transport + hébergement sous plafond, avec reste de budget visible | C’est la promesse et le fil rouge data/ML |
| **2** | Transparence (prix, fraîcheur, hypothèses) | Confiance budget ; différencie du « prix magique » |
| **3** | Parcours court : 3 écrans (home → résultats → détail) | Soutenance + cible étudiants / petit budget |
| **Non-cœur V1** | Compte, favoris sync, historique cross-device, paiement | Hors CDC ; dilue le message |

**Slogan test :** si on enlève le budget-first, le site pourrait être n’importe quelle agence. L’expérience unique = *« je dis combien j’ai ; vous me montrez ce qui rentre. »*

## 2. Compte utilisateur : important ou non ?

### Recommandation V1 (formation / prototype)

**Non - pas de compte obligatoire. Pas de « Connexion » dominante dans le hero ni le header.**

| Critère | Avec compte | Sans compte (reco) |
| --- | --- | --- |
| Alignement CDC | « Compte client avancé » = **hors besoin V1** | Cohérent |
| Expérience unique | Compte = table stakes (Booking, etc.) | Focus budget → matching |
| Coût produit | Auth, mails, RGPD, sessions | Zéro friction démo |
| Soutenance | Peu valorise le fil data | Plus de temps sur ML / pipeline |

Le cahier des charges le dit déjà : *« Hors besoin métier V1 : … compte client avancé … »* (`docs/cahier-des-charges.md`).

### Quand un compte devient utile (plus tard)

Seulement si un besoin réel apparaît, **après** le cœur budget :

- Sauvegarder des recherches / alertes budget
- Reprendre une sélection sur un autre appareil
- Espace « mes idées de séjour » (toujours **sans** paiement)

Même là : compte **optionnel**, après avoir vu des résultats - jamais un mur d’inscription avant le budget.

### Ce qu’on met à la place (V1)

- Session navigateur légère (query URL : `?budget=&from=&nights=`) - déjà le prototype
- Optionnel plus tard : « garder cette recherche » via lien partageable / localStorage - **sans** auth

## 3. Checklist de questions à trancher (avant de figer les maquettes)

Répondre en une ligne chacune ; tout ce qui n’aide pas le budget-first = plus tard.

1. **Job principal** : en 10 secondes, l’utilisateur a-t-il compris qu’il part du **budget** ?
2. **Une seule promesse** : quel est *le* bénéfice (juste prix / plus loin / moins cher) - on en garde un ?
3. **Compte** : obligatoire / optionnel / absent en V1 ? → **reco : absent**
4. **Après le clic résultat** : que doit-il *faire* (comparer, comprendre le split transport/hébergement) - pas réserver
5. **Confiance** : où montre-t-on fraîcheur des prix / « pas de paiement réel » sans casser le hero ?
6. **Mobile** : le formulaire budget tient-il sans scroll de clutter ?
7. **Hors scope visible** : connexion, panier, chat, multi-devises - on les retire des maquettes V1 ?
8. **Soutenance** : y a-t-il un écran / mode « data » séparé (back-office) pour ne pas polluer le parcours client ?

## 4. Impact maquettes / prototype

| Élément | Décision proposée |
| --- | --- |
| Lien « Connexion » header | **Retirer** des maquettes V1 (ou le garder grisé « bientôt » hors flux) |
| Hero | Marque + slogan + 1 sous-texte + bande budget + CTA - inchangé |
| Parcours | Home → Résultats → Détail uniquement |
| Compte | Hors zoning V1 ; note « post-V1 optionnel » dans handoff Figma |

## 5. Décision à valider

- [ ] **V1 sans compte** (recommandé)
- [ ] Compte optionnel après résultats (favoris) - phase 2
- [ ] Compte dès V1 (déconseillé pour formation)

Réf. : `docs/cahier-des-charges.md` §2 · `docs/ux-zoning.md` · prototype `media/ux/prototype/`
