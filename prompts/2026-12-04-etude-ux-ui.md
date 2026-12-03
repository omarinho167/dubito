# Prompt de reprise · Étude UX et UI complète de Dubito (D-152)

> À coller tel quel au début d'un nouveau chat Claude Code, dans le dossier Dubito.

---

Tu reprends Dubito (jeu de bluff de cartes multijoueur, Unity + Mirror + Steam, tribunal en 3D stylisée). Je ne suis pas développeur : je valide, tu conçois et tu pilotes Codex. Le chantier est **DA.7, la conception complète de l'expérience joueur**. Hier, avec Codex, on a fait une première passe (fiche DA.7, inventaire de 23 maquettes, 3 images Flow), mais j'estime que la phase conceptuelle n'est **pas terminée** : on avançait encore à l'aveugle. Ta mission dans ce chat : **une vraie étude UX ET UI**, puis **l'architecture complète de l'expérience** (pages, liens entre elles, interactions, réponses du jeu), décrite avec des **schémas pros lisibles par l'IA**, puis un **catalogue de maquettes beaucoup plus riche** que les 23 actuelles. **Aucune image n'est générée avant que j'aie validé l'étude, les schémas et le catalogue** (D-152).

## 0. Avant de commencer

1. Lis `AGENTS.md`, puis le skill `dubito-route`, puis `dubito-conception` et `dubito-ask-owner`. Ils priment sur ce prompt s'il y a conflit (sauf D-152 à D-154 ci-dessous, plus récents).
2. Lis dans cet ordre : `docs/ROADMAP.md` (ligne DA.7), `docs/fiches/DA.7-refonte-conceptuelle.md`, `docs/fiches/DA.7-inventaire-maquettes.md`, `docs/UX.md`, `docs/RULES.md` (seule source de vérité des règles), `docs/VISION.md`, `docs/ASSETS.md` §5–8, `docs/DECISIONS.md` (au moins D-86 à D-154), les recherches `docs/research/2026-11-28-INTERFACE-PRINCIPES.md`, `2026-12-01-*` et `2026-12-03-*`, `art/style/ui/da7/NOTES.md`, `art/style/PROMPTS.md`.
3. Regarde les images : `docs/review/2026-12-03-*`, `art/style/ui/da7/*.png`, `art/style/ui/U-*.png`, `art/ui/*` (et les planches dans `art/style/_planches/`).
4. Vérifie qu'aucune app Codex de bureau ne tourne (processus `OpenAI.Codex`) avant de lancer un agent Codex.

## Décisions qui cadrent ce chat

- **D-152** : étude complète avant toute nouvelle image. La retouche des boutons (D-151) attend et entre dans le nouveau catalogue. Les choix validés (sélection sans marque D-140, disposition B D-147/D-149, main groupée D-150, matières des boutons D-151) sont **la base** : tu ne les remets en cause que si la recherche montre un vrai problème, **avec sources**, et en me posant la question avant tout changement.
- **D-153** : les éléments isolés générés servent de **référence de style pour tous**, et **pour certains** d'une version propre sur fond uni, détourable, utilisable comme texture dans Unity. C'est l'étude qui dit lesquels (et comment les rendre détourables : fond uni, marges, taille, 9-slice, etc. — à rechercher).
- **D-154** : sources de recherche en **anglais et en français** (pas de forums d'autres langues).
- Les règles du jeu ne changent pas. Si l'étude révèle un trou dans RULES, tu t'arrêtes et tu me poses la question (skill `dubito-rule-change`).

## Phase 1 · Recherche UX et UI (Internet, large et profonde)

Objectif : savoir ce qui marche, ce qui agace et ce qui manque dans les interfaces de jeux comparables, **avec des preuves**, pas des généralités.

Sources à couvrir (anglais + français), en datant ce que tu cites et en préférant le récent :

- **Pros** : talks GDC (UI/UX, onboarding, jeux de cartes, jeux sociaux), articles Game Developer, Game UI Database (captures d'interfaces réelles), Interface In Game, Nielsen Norman Group (wireflows, feedback, états), Game Accessibility Guidelines, Xbox Accessibility Guidelines, Steamworks (overlay, invitations, Steam Deck pour mémoire), docs Unity UI Toolkit / uGUI (contraintes de réalisation).
- **Communautés** : Reddit (r/gamedesign, r/gamedev, r/truegaming, r/IndieDev, r/UI_Design, r/userexperience, r/boardgames, r/tabletopsimulator), TIGSource, itch.io (devlogs et commentaires), GameDev.net, Hacker News, Discords publics de dev, forums français (JV.com forums, Gamekult, communautés de dev FR).
- **Joueurs, là où ça fait mal** : **avis Steam négatifs et discussions Steam** des jeux proches — Liar's Bar, Buckshot Roulette, Inscryption, Balatro, Tabletop Simulator, Card Shark, Poker Night, Pummel Party, Jackbox, Among Us, Golf With Your Friends, et tout bluff/cartes multijoueur trouvé en route. Cherche les plaintes précises : lisibilité des cartes, « je n'ai pas compris qui a joué », lobby/invitations, timers, triche, AFK, déconnexions, menus lents, revanche.
- **Bonus** : vidéos/teardowns UX (YouTube « UI breakdown », « game UX review »), Mobbin/Dribbble/Behance pour les composants de menus de jeux.

Axes à couvrir (un fichier de recherche par axe ou par groupe d'axes, `docs/research/2026-12-04-<SUJET>.md`, format de `dubito-conception` : question, ce qu'on retient, options comparées, incertitudes, sources en liens) :

1. Parcours multijoueur entre amis : accueil → créer/rejoindre → salon → partie → résultat → revanche ; invitations Steam, codes, attente, départs, hôte qui part.
2. HUD d'un jeu de table en 1re personne : diegétique / spatial / fixe, lisibilité à 720p, qui joue, quoi a été annoncé, chrono, comptes publics.
3. Jeux de cartes : main (petite et énorme), sélection, confirmation, pose, révélation, ramassage ; ce que font les meilleurs (Balatro, Inscryption, Hearthstone, Marvel Snap, Gwent, Slay the Spire…).
4. Actions risquées et irréversibles : maintien vs confirmation, annulation, prévention des clics accidentels.
5. Feedback et « juice » sobre : états des boutons (repos, survol, appui, maintien, désactivé avec raison, en attente, refusé), sons, réduction des animations.
6. Messages, erreurs et états réseau : priorité, durée, empilement, désynchronisation.
7. Onboarding et règles : page Règles, premier tour, aide contextuelle, sans tutoriel lourd.
8. Accessibilité : daltonisme, taille de texte, contraste, mouvement réduit, noms longs.
9. Direction UI « tribunal » : matières (bois, laiton, parchemin, velours), typographie, comment éviter le kitsch et garder la lisibilité ; ce qui rend une UI de jeu « pro » vs « asset store ».
10. Production des éléments UI avec image IA : ce qui marche pour obtenir des boutons/cadres/icônes réutilisables (fond uni, cohérence de série, 9-slice, retouche), retours de devs qui l'ont fait.

**Répartition** : je paie Claude et Codex, exploite-les au maximum (D-35). Lance **plusieurs agents Codex (`codex:sol`) en parallèle sur des axes différents**, chacun avec un brief complet et **son propre fichier de sortie** (deux agents n'écrivent jamais le même fichier). Codex cherche sur Internet et cite ses sources. Tu peux aussi utiliser tes sous-agents pour fouiller le web. Toi, tu synthétises et tu vérifies (sources réelles, pas inventées). Ne réécris jamais à un agent Codex qui travaille : arrête-le puis relance-en un neuf.

**Livrable de phase** : les fichiers de recherche + une synthèse courte (10 à 20 conséquences concrètes pour Dubito, chacune sourcée). Puis **questions à choix multiples** sur les conséquences qui demandent mon arbitrage.

## Phase 2 · Quels schémas utiliser (recherche + outillage)

Je veux des schémas **pros**, **lisibles par l'IA** (source texte, versionnée dans git, que Claude et Codex peuvent lire et modifier) **et lisibles par moi** (rendu en image).

1. Recherche sur Internet quels types de schémas servent vraiment à spécifier un jeu / une app : carte de navigation (sitemap / screen flow), **wireflow** (écrans + flèches), user flow / parcours, **machines à états / statecharts** (états d'un écran, d'un bouton, du tour), diagrammes de séquence (client ↔ hôte pour une action), storyboards d'animation, matrice écrans × états, journey map. Lesquels utilisent les studios et les designers UX de jeux ?
2. Compare les outils « texte → schéma » : Mermaid (rendu natif GitHub, `stateDiagram-v2`, `sequenceDiagram`, `flowchart`, `journey`), D2, PlantUML (y compris ses maquettes Salt), Graphviz, statecharts XState/Stately, Excalidraw/tldraw (fichiers JSON), LikeC4, ou autre trouvé en route (projets GitHub récents). Critères : lisible et éditable par une IA, rendu propre en PNG/SVG en local, installation sur Windows, maintenance active, capable de relier une capture de maquette à un nœud.
3. **Tu as le droit d'installer** ce qu'il faut (npm, binaire, projet GitHub), après m'avoir dit quoi et sa licence (règle 8 d'AGENTS pour les assets ; pour les outils, une ligne dans la question suffit). Fais un **essai réel** sur un petit morceau de Dubito (ex. Douter : survol → maintien → envoi → accepté/refusé → révélation) dans 2 ou 3 formats, rendus en image, et montre-les-moi pour que je choisisse.
4. Note la recherche dans `docs/research/2026-12-04-SCHEMAS-UX.md` et le choix dans DECISIONS. Si l'outil demande une commande de rendu, documente-la dans le skill concerné (pas dans les docs de conception).

## Phase 3 · Architecture de l'expérience (ce qu'on avait convenu)

À partir de RULES, UX, des décisions et de la recherche, décris **toute** l'expérience V1 :

- **Inventaire des pages / écrans / surcouches** : accueil, rejoindre, salon (hôte / invité), règles, options, partie (et chacun de ses états : tour à soi, tour d'un autre, ouverture, sélection, maintien du doute, révélation, verdicts, ramassage, défausse, dernier doute, récap Tab), résultat (hôte / invité), messages, erreurs, chargements, transitions. Ajoute ce qui manque (ex. écran titre, chargement, pause/échap en partie, quitter en pleine partie, overlay Steam, première partie).
- **Carte de navigation** : comment on passe d'une page à l'autre, retours, sorties, cas d'erreur.
- **Pour chaque écran** : ce qu'il montre, ce que le joueur peut faire (souris + clavier), ce que le jeu répond (immédiat local / après accord de l'hôte), annulation, refus, ce que voit **chaque siège** (actif, répondant, accusé, témoin), et les variantes 2 / 4 / 6 joueurs, 720p / 1080p, petite main / 40-51 cartes, noms longs, mouvement réduit.
- **Machines à états** des éléments clés : tour de jeu, bouton Douter, sélection de cartes, salon, connexion.
- **Séquences réseau** pour les actions publiques (qui voit quoi, quand).
- **Storyboards d'animation** (texte d'abord) pour les gestes publics : pose, doute (marteau), révélation, ramassage, victoire.

**Une information à un seul endroit** (règle 1 d'AGENTS) : avant d'écrire, propose-moi où vivent ces documents (ex. UX.md pour le texte, un dossier `docs/flows/` pour les schémas, fiche DA.7 pour le plan) et ce qui remplace ou fusionne l'inventaire actuel. Ne recopie pas RULES : fais des liens (`RULES §4.2`).

**Livrable de phase** : les schémas rendus + les docs, présentés par morceaux digestes (pas un pavé), avec questions à choix multiples à chaque arbitrage.

## Phase 4 · Catalogue de maquettes v2 (on pousse loin)

On peut faire **bien plus que 23 maquettes** : j'ai Google Flow + Nano Banana Pro (offre Google AI Plus, D-129 : limite réelle inconnue, environ 50/jour selon les sources ; vérifie avec `flow_status`, une variante par appel). Prévois :

1. **Revue de l'existant** : liste chaque maquette/planche déjà faite (`art/style/ui/`, `art/ui/`, `docs/review/`, `art/style/ui/da7/`) avec un verdict : **garder comme référence**, **obsolète** (contredit une décision : laquelle), **à refaire**. Rien n'est supprimé sans mon accord ; propose plutôt un rangement (ex. `_archive/`).
2. **Écrans complets** : un par état important de la phase 3, avec les variantes de point de vue et de nombre de joueurs qui changent vraiment la lecture.
3. **Planches de composants et éléments isolés** : chaque bouton dans chaque état, badges ×N, jauge de maintien, chrono (normal / 10 dernières secondes / pause), sceau, plaques de nom (nom long, actif, parti), messages et toasts, champs, curseurs de réglage, cases, listes, icônes (prêt, hôte, déconnecté, son, Steam…), cadres de panneaux, curseurs souris, cartes (face, dos, sélection, survol), séparateurs et ornements, logo/titre, écran de chargement. Pour chacun, dis si c'est **référence** ou **asset détourable** (D-153) et à quelles dimensions.
4. **Storyboards** des animations (3 à 6 images clés par geste) pour guider l'animation et le tournage.
5. Pour chaque entrée : ID stable, objectif, ce qui doit être lisible, référence à réutiliser, prompt prévu (dans `art/style/PROMPTS.md`), critère d'acceptation (textes exacts, faces visibles par siège, lisibilité à 720p).
6. **Ordre de production par lots** (8 générations max par lot, la retouche D-151 dans le premier lot), **budget total** et **budget par jour**, avec ce qu'on fait si Google refuse (limite atteinte).

**Livrable de phase** : la fiche/catalogue mis à jour (méthode `dubito-conception`) + questions : nombre d'images, priorités, budget, ordre. **C'est seulement après ma validation de ce catalogue** que la production Flow commence (skill `dubito-art-direction`).

## Façon de travailler

- **Pose-moi beaucoup de questions**, toujours en **choix multiples** (2 à 4 options, ta recommandation en premier, avec la raison en une ligne). Chaque réponse importante devient une entrée de `docs/DECISIONS.md`.
- Avance phase par phase ; à la fin de chaque phase, résume en quelques lignes ce que tu as trouvé et ce que tu proposes, puis demande ma validation avant la suivante.
- Montre-moi les images et schémas (je suis le seul juge de ce qui se voit à l'écran).
- Commit et push sans me demander, avec des messages clairs. Pas d'avancement dans les docs de conception (ROADMAP : une ligne).
- Quand une phase importante est finie, fais relire par l'autre agent (`dubito-cross-review`).
- Calcul lourd sur le GPU si jamais il y en a (règle 9).

Commence par la lecture (§0), puis propose-moi en quelques lignes ton plan pour la phase 1 (axes, répartition Claude / agents Codex, fichiers de sortie) et pose tes premières questions.
