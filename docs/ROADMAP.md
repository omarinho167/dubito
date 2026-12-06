# Dubito : feuille de route

> Petites étapes, chacune vérifiable. On ne passe à l'étape suivante que quand le **critère de fin** est rempli **et validé par le propriétaire**.
> L'avancement est noté ici (case cochée + date). Le détail de ce qui a été fait va dans les commits, pas dans ce fichier.

## Phase 0 : conception

- [x] 0.1 Récupérer les anciennes docs, choisir la version des règles (juillet 2026). *(2026-11-26)*
- [x] 0.2 Trancher les trous de règles et le périmètre V1 avec le propriétaire. *(2026-11-26)*
- [x] 0.3 Recherches : stack Unity/Steam, concurrence. *(2026-11-26)*
- [x] 0.4 Relecture de la nouvelle doc par le propriétaire. *(2026-11-26)*

**Fin de phase** : le propriétaire valide RULES, CASES, UX, VISION et ARCHITECTURE.

## Phase 1 : projet Unity et moteur de règles

- [x] 1.1 Créer le projet Unity 6.3 LTS (URP) dans `unity/`, les asmdefs et le `.gitignore` ; s'assurer qu'il compile. *(2026-11-26)*
- [x] 1.2 Core : cartes, paquet, distribution, ordre du tour (`RULES §3`). Tests `C-SET-*`. *(2026-11-26)*
- [x] 1.3 Core : Jouer, Douter, Défausser (`RULES §4`). Tests `C-PLA-*`, `C-DOU-*`, `C-DEF-*`. *(2026-11-26 ; C-DOU-09/12/13 avec 1.4–1.5)*
- [x] 1.4 Core : chrono, tours sautés, exclusion (`RULES §5`). Tests `C-CHR-*`. *(2026-11-26)*
- [x] 1.5 Core : victoire, déconnexion, ordre de résolution (`RULES §6–8`). Tests `C-VIC-*`, `C-DEC-*`. *(2026-11-26 ; C-DEC-07 en phase 3)*
- [x] 1.6 Core : vues filtrées par joueur (`RULES §9`). Tests `C-PRV-*` + invariants. *(2026-11-26 ; test sur les vrais messages en 3.3)*
- [x] 1.7 Projet `dotnet test` hors Unity sur les mêmes sources. *(2026-11-26, fait avec 1.2)*

**Fin de phase** : tous les cas de CASES.md passent en test automatique. Aucun visuel nécessaire.

## Phase 2 : table 3D basique, en local sur une seule machine

- [x] 2.0 Assets de base (`ASSETS.md` §1) : faces de cartes générées, modèle de carte, table, test chaise d'après photos, mannequin Mixamo importé assis. *(2026-11-27)*
- [x] 2.1 Scène Table : table ronde, 2 à 6 sièges, caméra 1re personne avec regard limité (`UX §2`). *(2026-11-27)*
- [x] 2.2 Session locale (ARCHITECTURE §3) + cartes 3D affichées depuis la `PlayerView` : sa main en éventail (face visible), mains adverses de dos, tas au centre. *(2026-11-27)*
- [x] 2.3 Sélection des cartes au clic, panneau d'action, Douter maintenu, Défausser confirmé (`UX §4`). *(2026-11-27)*
- [x] 2.4 Mode **debug « hot-seat »** : une seule instance, on contrôle chaque siège à tour de rôle (sans réseau) pour tester les règles en 3D (UX §9). *(2026-11-27)*
- [x] 2.5 Révélation du doute, victoire en attente, fin de partie, tour sauté (`UX §5`). *(2026-11-27)*

**Fin de phase** : le propriétaire joue une partie complète à 3 sièges en hot-seat. *(validée le 2026-11-27)*

## Phase 3 : réseau local (Mirror, sans Steam)

- [x] 3.1 Protocol : commandes, vues, erreurs, version. *(2026-11-27)*
- [x] 3.2 Hôte + clients en `localhost` ; association connexion → siège. *(2026-11-27)*
- [x] 3.3 Chaque client ne reçoit que sa vue (vérification `C-PRV-*` sur les vrais messages). *(2026-11-27)*
- [x] 3.4 Salon local : Prêt, réglages de l'hôte (chrono, places max), lancer, revanche, retour au menu (`UX §6`). *(2026-11-27)*
- [x] 3.5 Déconnexions et départ de l'hôte (`RULES §7`). *(2026-11-27)*

**Fin de phase** : partie complète à 3 instances sur un PC (éditeur + 2 builds). *(validée le 2026-11-27, avec Multiplayer Play Mode : D-61)*

## Phase 4 : Steam

- [x] 4.1 Steamworks.NET + FizzySteamworks, App ID 480, filtre de lobby Dubito. *(2026-11-27)*
- [x] 4.2 Créer un salon, inviter un ami via l'overlay, rejoindre, noms Steam. *(2026-11-27 ; overlay d'invitation à revoir, D-66)*
- [x] 4.3 Test sur deux PC, deux comptes, deux réseaux différents. *(2026-11-27)*

**Fin de phase** : partie complète entre deux PC via invitation Steam. *(validée le 2026-11-27, invitation par code de salon ; overlay : D-66)*

## Phase DA : direction artistique (conception)

Choisir le style avant le contenu de la V1 (D-67). Prompts et dépôt des images : `art/style/PROMPTS.md`.

- [x] DA.1 Exploration : 4 directions générées avec Nano Banana Pro (même scène pour chacune), planche de comparaison, choix du propriétaire. *(Validé le 2026-11-29 : comique entre amis, humains stylisés, 3D Unity de base, spot sur la table, tribunal ; D-70 à D-78, D-96.)*
- [x] DA.2 Charte : fiche de style (palette, matières, formes, lumière) dans ASSETS + charte d'interface (Claude Design). *(Validé le 2026-11-29 : charte ASSETS §6 (D-95), interface dans le canevas Design (D-99, D-100).)*
- [x] DA.3 Pipeline personnage : le juge (D-83), image → Meshy AI → nettoyage et squelette dans Blender → Unity, assis à la table. *(Validé le 2026-11-28 ; défauts à reprendre : doigts sans os, cartes au-dessus des mains, perruque et lunettes, ombres.)*
  - Mains du juge modélisées et riggées (15 os par main) : refusées par le propriétaire (« horrible »), le personnage sera repensé après DA.6.
- [x] DA.6 Conception complète avant toute production (D-87, D-94). Faits : références (`docs/research/2026-11-28-ETUDE-LIARS-BAR.md`), fiche personnage (ASSETS §5), vue cible (D-93). Reste, dans l'ordre : (a) ~~charte de style~~ validée (ASSETS §6, D-95), (b) ~~décor du tribunal~~ validé (ASSETS §7, D-96), (c) ~~cartes au style tribunal~~ validées (D-97, D-102 : lettres J, Q, K à appliquer à la production), (d) ~~interface~~ validée (canevas Design, D-99, D-100), (e) ~~expressions et 6 variantes~~ validées (D-103), (f) ~~outils et budget~~ validés (D-104, D-106). Ensuite seulement : test court du pipeline. Critère de fin : chaque point validé par le propriétaire. *(Conception validée le 2026-11-29 : D-87 à D-108 ; maquettes de tous les écrans dans `art/style/ui/`.)*
- [ ] DA.4 (après la 3D du jeu, D-106) Animation depuis une vidéo iPhone : une réaction assise filmée → outil vidéo vers animation → Blender → Unity.
- [x] DA.5 Outils et budget retenus (abonnements), d'après la recherche datée dans `docs/research/`. *(Validé le 2026-11-29 : Nano Banana Pro (Flow), Meshy Pro mensuel, outil Design de Claude, Blender, Unity, RGB MoCap + FlowHMR pour l'animation, D-104, D-106.)*

**Fin de phase** : style validé, et un personnage de ce style, animé, assis à la table dans Unity.

- [x] **DA.7 — Conception complète de l’expérience joueur.** [Fiche et critère de fin](fiches/DA.7-refonte-conceptuelle.md), [catalogue](fiches/DA.7-inventaire-maquettes.md) et [cinq maquettes de l’interface en partie validées](../art/style/ui/da7/NOTES.md#maquettes-de-linterface-en-partie-validées) (D-183 à D-187). Relecture croisée faite, départ qui arrête la partie (D-189 à D-194). Suite selon la [reprise](reprise-DA.7.md). *(2026-12-06)*

## Phase 3D : production de la 3D du jeu (D-109)

> **Priorité depuis le 2026-12-06 (D-195)** : finir 3D.5 et 5.1 dans le jeu, sans nouvelle étude.

Produire le contenu 3D de la vue cible (D-93) selon ASSETS §5–7, avant l'animation (DA.4). Méthode : image Nano Banana validée → Meshy (détaillé) ou Codex dans Blender (simple) → Unity.

- [ ] 3D.1 Juge refait : même juge, grandes mains à 5 doigts séparés (ASSETS §5), modèle Meshy, squelette avec os des doigts, paquet de cartes tenu d'une main.
  - 2026-11-30 : juge refait (D-118) avec la méthode `dubito-3d-pipeline` : vues Flow validées, Meshy 7.1 multi-vues Ultra + PBR 4K, rig Meshy avec os des doigts (`art/characters/juge-v3/`). 2026-12-01 : mains de Snow greffées (D-124) et manchettes réajustées (D-126), validées sur images par le propriétaire (branche `wip/juge-v3-d124`). Branche fusionnée dans master. Reste : validation en Play.
- [x] 3D.2 Objets détaillés par Meshy : chaise, lampe en laiton, marteau, banc du juge, horloge. *(Validé le 2026-11-30, D-115 ; lampe, marteau et horloge faits dans Blender, D-113.)*
- [x] 3D.3 Décor simple par Codex dans Blender : table en bois verni, sol, murs, balustrades, rideaux, fenêtres, bancs du public. *(Validé le 2026-11-30, D-117 ; table, rideaux et bancs du public par Meshy, D-114, D-116.)*
- [x] 3D.4 Cartes : dos au sceau, figures illustrées, lettres J, Q, K (changement de règle D-102 appliqué partout). *(Validé le 2026-11-30, D-112.)*
- [ ] 3D.5 Scène Unity : salle assemblée, lumière (spot ambre), caméra plus large (D-90), 6 couleurs de veste.
  - 2026-12-06 : vestes aux couleurs de D-103 par siège (matériau `M_Veste`), capture `art/style/_planches/2026-12-06-vestes-4j.png` ; reste la validation en Play.
  - Reprise le 2026-12-06 (D-195). Avant : Fait : salle assemblée par `DubitoCourtroomBuilder` (place du joueur face au banc du juge), lumière de nuit, champ de vision 68°, vue à 4 joueurs. Reste : 6 couleurs de veste (piste : recolorer la seule veste dans `T_Juge_BaseColor.png`, pixels sombres entre 6 et 60, en évitant pupilles et fond), vues à 2 et 6 joueurs, réglage de la lumière, validation en Play.

**Fin de phase** : la vue depuis un siège ressemble à la vue cible, validée par le propriétaire en Play.

## Phase 5 : V1 jouable

- [ ] 5.1 Interface en partie, menus, écran Règles, options (volume, sensibilité, réduction des animations) et messages d’erreur ([UX](UX.md), [références DA.7](../art/style/ui/da7/NOTES.md#maquettes-de-linterface-en-partie-validées)).
  - 2026-12-01 : habillage du prototype Unity validé sur image (D-130 à D-137). La suite de l’interface se prépare dans la fiche DA.7 ci-dessus.
  - 2026-12-06 : cinq maquettes DA.7 intégrées (repères texte, barre du pupitre, révélation plein écran commune, menu Échap) ; captures `art/style/ui/da7/unity/`. Reste : validation en Play, écran Options.
  - 2026-12-06 : accueil, Rejoindre, erreurs de connexion, Options, Règles et salon refaits d’après U-menu, U-regles et U-salon (catalogue A, J, C, S, R, O). Reste : validation en Play de tout 5.1.
- [ ] 5.2 Sons simples (`UX §7`).
  - 2026-12-06 : sons branchés (ASSETS §9, D-196) et écran Options dans le menu Échap (volume, sensibilité, réduction des animations). Reste : écoute et validation en Play.
- [ ] 5.3 Personnages stylisés simples (placeholders) aux places.
- [ ] 5.4 Playtests avec des amis, réglage des points `RULES §11`.

**Fin de phase** : 3 parties complètes à 4+ joueurs sans bug bloquant.

## Plus tard

Les idées de `RULES §10` et `VISION` (« Pour plus tard »).
