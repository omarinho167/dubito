# Roblox ou Steam pour Dubito — état des lieux (2026-12-06)

Question du propriétaire : abandonner Unity/Steam pour Roblox ? Meilleur marché ? Dev plus simple ? Avec l'envie d'une 3D poussée.

## 1. Concurrence directe sur Roblox

- **Liar's Table** (groupe Let's Make Games, créé le 19 octobre 2024) : adaptation déclarée de Liar's Bar. Environ 52 à 66 millions de visites selon la source, et **environ 640 joueurs simultanés** au moment du relevé (Rolimons). Il existe aussi une variante « VC Only » (chat vocal) et une reprise par le créateur d'origine (« Fraud Watch »).
- Détail (Rolimons) : record de **7 244 joueurs simultanés le 12 janvier 2025**, 87 % de votes positifs, 335 000 favoris, sessions de 12 minutes en moyenne, 50 joueurs maximum par serveur, dernière mise à jour il y a environ un an (version 0.16.1). La potion qui endort remplace le revolver, avec les mêmes enseignes et le Joker. Argent tiré de passes à 49–799 Robux (VIP, table plus grande, packs à thème avec salle, voix et potion ; environ 40 packs saisonniers retirés de la vente) et de +50 % de gains pour qui rejoint le groupe. **Revenus non publics** : une hypothèse de 1 % d'acheteurs à 300 Robux donne de l'ordre de **100 000 à 200 000 $ au total** pour le créateur. C'est un ordre de grandeur, pas un chiffre vérifié. La page Roblox n'est pas lisible sans compte, donc la qualité visuelle n'a pas été vue.
- Le créneau « bluff de cartes façon Liar's Bar » est donc **déjà occupé sur Roblox depuis plus de deux ans**, par un jeu gratuit, avec une fréquentation actuelle modeste.

## 2. Comparaison avec Steam

- **Liar's Bar (Steam, 6,99 $)** : record de 112 853 joueurs simultanés (21 octobre 2024), environ 550 à 990 joueurs simultanés fin novembre 2026. Ventes estimées à **2,2 millions d'exemplaires et 13,3 M$ bruts** (Raijin, estimation prudente ; VaporLens donne 3,7 M d'exemplaires).
- À fréquentation actuelle comparable (environ 600 à 900 joueurs simultanés), le jeu Steam a encaissé des millions à la vente, alors que le jeu Roblox ne gagne que les achats dans le jeu.

## 3. Argent sur Roblox

- Conversion des Robux en dollars (DevEx) : **0,0038 $ par Robux gagné**, depuis le 5 septembre 2025. Minimum de retrait : 30 000 Robux (114 $).
- Depuis le 8 juin 2026 : **+42 % (environ 0,0054 $)** sur les achats des joueurs américains de 18 ans et plus dont l'âge est vérifié (passes, abonnements, serveurs privés).
- Ordre de grandeur : le créateur touche environ 25 à 40 centimes par dollar dépensé par un joueur. Sur Steam, on touche environ 70 % du prix de vente, avant impôts et TVA.
- Roblox indique que les 18–34 ans dépensent plus de 50 % de plus que les moins de 18 ans aux États-Unis.

## 4. Public

- 132 à 144 millions de joueurs par jour en 2026.
- **26 à 29 % d'adultes parmi les joueurs dont l'âge est vérifié** (37 % aux États-Unis). Une autre source (Heise) avance 73 % de mineurs au total.
- **Environ 80 % des sessions se font sur mobile** (lettre aux actionnaires du 1er trimestre 2026). Le jeu doit donc tourner sur des téléphones modestes.
- Tendance : Roblox pousse les jeux « haute fidélité » pour adultes, avec un meilleur taux de conversion, une mise en avant dans les recommandations et des programmes Incubator et Jumpstart.

## 5. Limites pour une 3D poussée

- **20 000 triangles par mesh** : au-delà, Studio réduit le modèle automatiquement. Un personnage peut quand même être découpé en plusieurs meshes.
- **Textures : 1024 × 1024 selon la doc officielle** (une version de la doc évoque 4096, non confirmé). En pratique, on compte sur 1024. Pour comparaison, le juge Unity vise des textures PBR en 4K.
- **PBR via SurfaceAppearance** (couleur, normale, rugosité, métal), mais **pas de shaders sur mesure** ni de post-traitement au choix comme dans URP. Un fil du forum officiel signale environ 100 jeux de textures SurfaceAppearance distincts par scène (non officiel).
- Conséquence : le rendu de Liar's Bar est atteignable, mais pas le réalisme du juge v3 avec textures 4K. La qualité de la scène se joue surtout sur l'éclairage intégré, pas sur le détail des modèles.
- Pipeline existant : Meshy, Blender et Flow restent utilisables. Le skill `blender-export-pipelines` a déjà un préréglage Roblox (R15, SurfaceAppearance), mais tout doit être réduit à ces budgets.

## 6. Facilité de développement

- **Avantage net** : serveurs, salons, matchmaking, invitations, chat vocal et sauvegardes sont fournis. Ça remplace Mirror + Steam, notre partie la plus risquée (ROADMAP).
- **Outils IA** : un serveur MCP officiel est intégré à Roblox Studio (connexion rapide pour les clients Claude depuis février 2026). Rojo garde le code Luau en fichiers texte dans Git, donc Codex peut travailler comme aujourd'hui. Selon Roblox, 44 % des 1 000 premiers créateurs utilisent ces outils IA.
- **Coût du changement** : le code de jeu est à réécrire en Luau (Core + tests NUnit → Luau + tests type TestEZ ou Jest-Lua). RULES, CASES, UX et l'art Blender ou Meshy se réutilisent, une fois réduits pour l'art.

## 7. Synthèse

| | Steam (Unity, actuel) | Roblox |
|---|---|---|
| Rendu 3D possible | Élevé (URP, 4K, shaders) | Moyen (20k tris par mesh, 1K, sans shader) |
| Multijoueur | À construire (Mirror + Steam) | Fourni |
| Concurrent direct | Liar's Bar (payant, établi) | Liar's Table (gratuit, depuis 2024) |
| Revenu par joueur | Prix de vente, environ 70 % | Achats dans le jeu, 25 à 40 % |
| Public | Adultes, PC | 70 % mineurs (estim.), 80 % mobile |
| Découverte | Page Steam, liste de souhaits, streamers | Algorithme (rétention), pub payante |

**Conclusion** : Roblox simplifie fortement le réseau. En revanche, il va contre l'objectif « 3D poussée », le créneau y est déjà pris par un clone gratuit, et chaque joueur rapporte moins. Steam reste plus cohérent avec le projet. Roblox reste une **deuxième version** possible après la V1 : on réutiliserait les règles et les docs, avec une direction artistique plus légère.

## Sources

- Liar's Table : [Rolimons](https://www.rolimons.com/game/80342862330041), [Roblox Wiki](https://roblox.fandom.com/wiki/Let%CB%88s_Make_Games/Liar's_Table)
- Liar's Bar : [SteamBase](https://steambase.io/games/liars-bar/steam-charts), [Raijin](https://raijin.gg/app/3097560/Liars_Bar), [VaporLens](https://vaporlens.app/app/3097560/liars_bar/stats/details)
- DevEx : [doc officielle](https://create.roblox.com/docs/production/monetization/developer-exchange), [annonce +42 % adultes](https://about.roblox.com/newsroom/2026/04/roblox-fuels-high-fidelity-games-over-18-players-increases-qualifying-devex-rate-42)
- Âges : [Roblox, février 2026](https://about.roblox.com/newsroom/2026/02/moving-beyond-self-reported-age), [GGRecon T3 2026](https://www.ggrecon.com/articles/roblox-daily-players-fall-q3-2026/), [Heise](https://heise.de/-11168409)
- Mobile : [Icon-era (lettre T1 2026)](https://icon-era.com/statistics/roblox-player-count/), [PocketGamer.biz](https://www.pocketgamer.biz/80-of-roblox-users-are-on-mobile-contributing-46-of-robux-revenue)
- Limites 3D : [onboarding artistes](https://create.roblox.com/docs/onboarding/artists), [spécifications textures](https://create.roblox.com/docs/art/modeling/texture-specifications), [forum SurfaceAppearance](https://devforum.roblox.com/t/maximum-amount-of-surface-appearances-in-general/4420654)
- Outils IA : [Studio MCP](https://create.roblox.com/docs/studio/mcp), [Studio agentique, avril 2026](https://about.roblox.com/newsroom/2026/04/roblox-studio-going-agentic)
