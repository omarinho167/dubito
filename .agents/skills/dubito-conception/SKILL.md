---
name: dubito-conception
description: Phase de conception avant toute étape de production de Dubito - recherche sur Internet (doc officielle, changelogs, forums récents) notée dans docs/research, puis fiche courte (objectif, méthode, coûts, critère de validation) validée par le propriétaire avant de dépenser temps ou crédits.
---

# Concevoir avant de produire (D-119, D-120, D-121)

Pourquoi : chaque erreur de cadrage coûte plus cher en production (crédits Meshy, quota des agents, retouches). Exemples réels : mains géantes faute de mesure, Meshy bon marché faute de recherche, rideaux à la mauvaise taille.

## 1. Rechercher (systématique)

Avant tout **nouvel outil, nouvelle technique ou choix de méthode** :

1. Relire les décisions, la fiche et les recherches liées depuis la ROADMAP. Si le choix est déjà arbitré et que la tâche l'applique, reprendre ces sources. Relancer une recherche pour un choix nouveau ou une hypothèse à vérifier.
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

Le propriétaire valide la fiche par des questions à choix multiples (`dubito-ask-owner`). Sa validation couvre le périmètre et le coût annoncés. La fiche sert ensuite de brief à Codex avec AGENTS, les skills et le critère de fin.

## Conception UX/UI de DA.7

- Utiliser la [synthèse du 4 décembre](../../../docs/research/2026-12-04-SYNTHESE-UX-UI.md) pour retrouver les recherches et les arbitrages. Une proposition issue d'une étude prend effet après validation dans DECISIONS et mise à jour de la source du comportement concerné.
- Utiliser le [catalogue DA.7](../../../docs/fiches/DA.7-inventaire-maquettes.md) pour les états, leurs transitions, les points de vue et les gestes à tourner. Suivre D-168 et D-184 pour la revue visuelle. Faire trancher les choix d’interface avant de reprendre une maquette. Suivre le [plan de production](../../../docs/fiches/DA.7-inventaire-maquettes.md#ordre-de-production) avec `dubito-art-direction`.
- Séparer les preuves demandées par la [fiche DA.7](../../../docs/fiches/DA.7-refonte-conceptuelle.md). La revue des maquettes valide la conception. Les interactions, le cadrage et la lisibilité en mouvement se vérifient ensuite en Play.

## Pendant et après

- Soumettre au propriétaire les écarts qui changent une décision validée, le périmètre, le coût ou le critère de fin. Résoudre directement les détails d'exécution couverts par la fiche.
- Quand une nouvelle décision change le travail futur, vérifier si un skill conseille encore l'ancienne méthode. Corriger la consigne et pointer vers la décision, la fiche ou la recherche qui la justifie.
