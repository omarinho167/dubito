---
name: dubito-art-direction
description: Prépare et contrôle les lots Flow de Dubito avec Nano Banana Pro. À utiliser pour les maquettes DA.7, matières et composants d'interface, storyboards, références 3D et planches de comparaison.
---

# Direction artistique de Dubito (Nano Banana Pro)

Utiliser le MCP `google-flow` et le skill `google-flow-image` pour les appels et la connexion. Les briefs, références et budgets de Dubito sont dans les sources ci-dessous.

## Sources (ne rien recopier ici)

- Étape en cours : `docs/ROADMAP.md`, phase DA.
- Choisir le bloc de l'étape et du type d'image demandé dans [PROMPTS.md](../../../art/style/PROMPTS.md).
- Contraintes : `docs/VISION.md` (pas Liar's Bar), `docs/ASSETS.md` (contenu de chaque asset), `docs/UX.md` (lisibilité à la table).
- Décisions déjà prises : `docs/DECISIONS.md` (D-67 et suivantes).

## Maquettes, composants et storyboards DA.7

1. Ouvrir le [catalogue DA.7](../../../docs/fiches/DA.7-inventaire-maquettes.md) et les [maquettes de l’interface en partie validées](../../../art/style/ui/da7/NOTES.md#maquettes-de-linterface-en-partie-validées). Suivre le [plan de production](../../../docs/fiches/DA.7-inventaire-maquettes.md#ordre-de-production) et D-184. Réutiliser les vues pour les états voisins. Pour une nouvelle image justifiée, préciser l’état, le siège, les informations visibles et le critère de revue. Pour la scène de table, prendre une capture du tribunal Unity selon D-173 et appliquer D-175 aux repères de siège. Pour la révélation, suivre l’écran commun D-186.
2. Compléter le [bloc DA.7 du catalogue](../../../art/style/PROMPTS.md#da7--bloc-commun-du-catalogue-v2) avec la situation de l'ID. Utiliser des exemples de cartes, de comptes et de valeur cohérents avec cet état. Composer ensuite les libellés, indices et comptes exacts en calques maîtrisés. Ranger les bruts dans `art/style/ui/da7/_gen/` et conserver l'ID dans le nom des images de revue.
3. Appliquer D-163 avant toute intégration. Les écrans, boutons entiers et planches de composants guident le rendu. Produire les matières planes et petits ornements autorisés séparément, sur fond uni. Les formes réutilisables sont construites par script et les états sont rendus par Unity. Les [planches M et K du catalogue](../../../docs/fiches/DA.7-inventaire-maquettes.md#planches-de-matières-et-déléments-détourables) et la [recherche DA](../../../docs/research/2026-12-04-DA-UI-ET-ELEMENTS-IA.md) détaillent la méthode.
4. Pour la revue du lot, suivre `dubito-visual-review` et les mesures du catalogue. Renseigner les notes avec les ID, les résultats Flow et les décisions de revue. Garder les références validées pour le lot suivant. Appliquer la séquence de validation de la fiche et des décisions du lot.

## Générer dans Flow

- Vérifier la connexion, la formule du compte et l'usage dans `flow_status`. Pour DA.7, prendre le budget et le repli du catalogue, avec Google AI Plus (D-129). Vérifier le coût affiché et conserver les résultats si Flow refuse le quota. Reprendre au premier ID manquant quand il revient.
- Projet Flow : `Dubito DA` (un seul projet pour toute la phase, les références y restent).
- Assembler le bloc commun de `PROMPTS.md` et le prompt de l'image. Le format, les références et le dossier viennent de l'étape en cours.
- **Toujours `count: 1`** (une variante à la fois ; pour ajuster, on régénère avec un prompt corrigé), pour économiser le quota Flow (D-111, remplace D-84). `resolution: "1k"`, puis 2K pour l'image validée.
- Pour les planches d'exploration DA.1, sortie brute dans `art/style/<direction>/_gen/`, avec `name_prefix` = `<direction>-<lettre>` (ex. `3-neon-A`).
- Références locales (`references`) : seulement des images du dépôt ou validées (ex. image B validée pour garder le même personnage en C). Jamais d'image d'un jeu existant.

## Analyser avant la revue

Ouvrir chaque image. Appliquer les contrôles du catalogue aux maquettes DA.7 et ceux du tableau aux planches d'exploration et aux références de personnage.

| Critère | Ce qu'on regarde |
|---|---|
| Fidélité | tout ce que le prompt demande est là, rien d'ajouté d'important |
| Interdits | **éliminatoire** si texte, logo, filigrane, personnage connu, ambiance Liar's Bar (bar sombre, animaux, arme) |
| Lisibilité de jeu | table, cartes et visages lisibles de loin, lumière principale au-dessus de la table |
| Personnages | formes simples et trapues, visage et mains expressifs, pas de cheveux fins ni de vêtements flottants |
| Modélisable | image B : face et profil, pose en A, fond uni, membres séparés (prête pour Meshy, DA.3) |
| Cohérence | A, B et C d'une même direction semblent venir du même jeu |
| Originalité | ne ressemble pas à un jeu existant |

Garder les 1 ou 2 meilleures variantes par image (total le plus haut, aucun éliminatoire).

## Itérer

- Changer **une seule chose** à la fois (une phrase du prompt de l'image, ou une référence). Ne jamais toucher au bloc commun pendant une comparaison : sinon la comparaison n'est plus juste.
- 3 tours au plus par image ; ensuite montrer le meilleur au propriétaire et dire ce qui résiste.
- Un changement de prompt qui marche et qui servira encore va dans `PROMPTS.md` (avec l'accord du propriétaire s'il change une direction).

## Présenter les planches d'exploration

- Copier les variantes gardées sous les noms de `PROMPTS.md` (`A-table.png`, `A-table-2.png`…), dans `art/style/<direction>/` ; convertir en PNG si Flow a donné un JPG.
- Planche de comparaison (une ligne par direction, une colonne par image) :

```powershell
python .agents/skills/dubito-art-direction/scripts/planche.py art/style/_planches/<date>-<sujet>.png art/style/1-salon art/style/3-neon --title "DA.1"
```

- `art/style/<direction>/NOTES.md` : 5 lignes au plus, les notes du tableau et pourquoi ces variantes. Le prompt exact se retrouve dans `_gen/flow-manifest.jsonl`.
- Présenter avec `dubito-visual-review` : la planche, puis une question à choix multiples (`dubito-ask-owner`), la recommandation en premier.

## Valider

- Seul le propriétaire valide (AGENTS règle 7). Sa réponse devient une entrée de `docs/DECISIONS.md`.
- Image validée : version 2K avec `flow_download_media` (`resolution: "2k"`, id lu dans le manifeste), rangée à côté sous `<nom>-2k.png`.
- Cocher l'étape de la ROADMAP quand son critère de fin est atteint.

## Références de cartes et de personnages

Pour un modèle, suivre les vues et proportions de `dubito-3d-pipeline`. Pour un jeu de cartes, Flow produit les références des figures et du sceau selon ASSETS, puis `dubito-card-faces` compose les faces et le dos.

## Passer en 3D avec Meshy

Méthode, réglages, coûts et scripts : skill **`dubito-3d-pipeline`** (vues multiples, Meshy 7.1 par l'API, rig avec os des doigts, finition Blender, Unity). Règles qui restent ici :

- **Jamais de crédit Meshy sans image validée par le propriétaire.** Images : toujours Nano Banana (Flow), jamais la génération d'images de Meshy.
- Annoncer le coût prévu avant un lot (`get_balance`) ; résultat raté : relances gratuites de la tâche d'abord.

## Claude et Codex

Les deux peuvent appeler le MCP ; le serveur fait passer les générations une par une. Pour un gros lot, le confier à Codex avec un brief complet (directions, prompts, dossier, nombre d'images, budget du jour) et vérifier les images avant de les présenter.
