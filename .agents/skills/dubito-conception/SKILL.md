---
name: dubito-conception
description: Phase de conception avant toute étape de production de Dubito - recherche sur Internet (doc officielle, changelogs, forums récents) notée dans docs/research, puis fiche courte (objectif, méthode, coûts, critère de validation) validée par le propriétaire avant de dépenser temps ou crédits.
---

# Concevoir avant de produire (D-119, D-120, D-121)

Pourquoi : chaque erreur de cadrage coûte plus cher en production (crédits Meshy, quota des agents, retouches). Exemples réels : mains géantes faute de mesure, Meshy bon marché faute de recherche, rideaux à la mauvaise taille.

## 1. Rechercher (systématique)

Avant tout **nouvel outil, nouvelle technique ou choix de méthode** :

1. Relire `docs/research/` (une recherche existe peut-être déjà) et `docs/DECISIONS.md`.
2. Chercher sur Internet : **doc officielle et changelog d'abord** (paramètres exacts, nouveautés, dépréciations), puis forums et retours d'expérience **récents** (moins de 6 mois de préférence ; dater ce qu'on cite). Se méfier des comparatifs écrits par un vendeur.
3. Écrire `docs/research/<AAAA-MM-JJ>-<SUJET>.md` : la question, ce qu'on retient (5 à 15 lignes), les options comparées, les points incertains à tester, **les sources en liens**. Pas de copie longue.

Codex fait de même (doc officielle, forums) quand il bloque ou choisit une technique, et cite ses sources dans son rapport.

## 2. Fiche de conception (une par étape de production de la ROADMAP)

Fichier `docs/fiches/<étape>.md` (ex. `3D.1-juge.md`), une page au plus, d'après `docs/fiches/MODELE.md` :

- **Objectif** et ce que le joueur verra (renvoi à ASSETS, UX ou RULES, sans recopier).
- **Références** : images validées, décisions (`D-xx`), recherche (`docs/research/...`).
- **Méthode choisie** et alternatives écartées, avec la raison et les sources.
- **Mesures** : tailles, budgets (triangles, textures), jamais d'adjectif seul (« grandes » → « longueur du visage »).
- **Coût prévu** : crédits (Meshy, Flow), temps, qui fait quoi (Claude, Codex, propriétaire).
- **Critère de validation** chiffré ou observable, et comment il sera montré au propriétaire.
- **Risques** connus et plan de repli.

Le propriétaire valide la fiche par des questions à choix multiples (`dubito-ask-owner`) ; ses réponses vont dans DECISIONS. **Rien n'est produit ni payé avant.** La fiche sert ensuite de brief à Codex (avec AGENTS, les skills et le critère de fin).

## 3. Pendant et après

- Un écart avec la fiche (méthode, coût, taille) : s'arrêter et demander, ne pas improviser.
- Ce qu'on apprend d'utile pour la suite va dans le skill concerné (ex. `dubito-3d-pipeline`), pas dans la fiche.
