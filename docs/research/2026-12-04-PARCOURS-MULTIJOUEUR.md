# Parcours multijoueur entre amis, de l'invitation à la revanche

Comment un groupe de 2 à 6 amis passe-t-il de l'écran titre à la table, puis à la revanche, sans se perdre ni se séparer ?
Que montrent les jeux entre amis, les avis Steam négatifs et la documentation Steamworks sur les invitations, le salon, les départs et la relance ?

Recherche du 2026-12-03 et 2026-12-04, en complément de l'[audit des menus](2026-12-03-DOUTE-ET-MENUS.md) et de l'[étude d'expérience](2026-12-03-DUBITO-EXPERIENCE-ET-TOURNAGE.md), qui traitaient déjà les erreurs de code, les rôles hôte/invité et la revanche au niveau des principes. Ici, on apporte les preuves externes et le comportement Steam.

## Ce qu'on retient

- **Le premier problème est d'entrer.** Dans les avis négatifs, on lit surtout des connexions impossibles, des chargements sans fin et des invitations qui échouent. La complexité des règles y apparaît peu. Plusieurs studios ont corrigé des écrans « Connexion… » sans issue (Lethal Company, PEAK, Phasmophobia, Among Us).
- **Deux portes d'entrée, toujours.** Les jeux récents proposent l'invitation Steam **et** un code copiable (Buckshot Roulette, PEAK, Liar's Bar, Among Us). L'overlay peut être désactivé par le joueur : R.E.P.O. a dû corriger un bouton d'invitation qui ne faisait alors rien. Le code est le filet de sécurité, ce que D-66 a déjà constaté.
- **Masquer le code** est une demande récurrente des streamers. Among Us, PEAK et Jackbox ont ajouté cette option.
- **Steam fait une partie du travail** : rejoindre depuis la liste d'amis, lancer le jeu sur une invitation (`+connect_lobby`), afficher l'état d'un ami en partie (rich presence) et montrer le groupe dans la liste d'amis. Le jeu doit seulement le brancher et décider quoi faire quand l'invitation arrive pendant une partie.
- **Le départ de l'hôte est la plainte la plus nette sur les jeux de table proches de Dubito.** Dans Liar's Bar et Buckshot Roulette, l'hôte qui perd quitte la partie, et elle s'arrête pour tous. Liar's Bar a ajouté la migration d'hôte en novembre 2024 pour cette raison. RULES §7 fait le choix inverse : c'est un **point à arbitrer**, au moins pour sauver le salon.
- **La revanche doit être immédiate.** Deux avis récents sur Liar's Bar reprochent le retour obligatoire au salon, le « prêt » à refaire et le rechargement entre deux manches courtes. D-63 prévoit exactement ce retour : **point à arbitrer**.
- **Un message d'erreur doit dire quoi faire.** Phasmophobia a remplacé « Game Full » par « contrat en cours, réessaie à la fin » (novembre 2026). C'est la règle de NN/g : problème précis, langage simple, action proposée, saisie conservée.
- **Attendre sans retour fait fuir.** Au-delà d'environ 1 s, il faut montrer que ça travaille. Au-delà de 10 s, il faut un état de progression et un moyen d'annuler (NN/g).
- **L'expulsion par l'hôte doit rester au salon.** Un joueur de Buckshot Roulette a été expulsé au moment de gagner. Jackbox limite l'expulsion en cours de partie. Lethal Company et R.E.P.O. ont ajouté une liste des joueurs avec expulsion.
- **Reconnexion** : Pummel Party permet de revenir pendant 20 minutes, et des joueurs de PEAK, Golf With Your Friends et R.E.P.O. la réclament. Dubito l'exclut en V1 (VISION). On le garde en V2 et on rend le départ très clair.
- **Remote Play Together** s'active automatiquement pour les jeux marqués « multijoueur local ». Il ne convient pas à Dubito, où chaque main est privée.

## Constats sourcés

### Méthode et poids des preuves

- **Avis Steam négatifs.** L'endpoint JSON `appreviews` redirige désormais vers l'accueil de la boutique (essai du 2026-12-03, code 302). Les avis ont donc été lus par les pages publiques `steamcommunity.com/app/<id>/negativereviews/` : environ 200 avis anglais par jeu (les plus utiles et les plus récents), soit **2 495 avis** pour 13 jeux. On a aussi lu environ 400 avis depuis les pages françaises de 4 jeux, dont une partie est écrite en anglais. Un tri par mots-clés (host, lobby, join, invite, disconnect, rejoin, rematch, code…) a isolé les extraits. Les comptes ci-dessous sont **indicatifs** : un avis négatif sur 200 ne mesure pas une fréquence, et la plupart des plaintes portent sur la triche ou le contenu, pas sur le parcours.
- **Notes de version officielles** : lues par l'API publique Steam News (`ISteamNews/GetNewsForApp`), titre et date à l'appui.
- **Preuve** = plusieurs jeux ou une doc officielle disent la même chose. **Opinion isolée** = un seul avis ou un seul forum.

| Thème (avis négatifs) | Jeux où il apparaît |
|---|---|
| Déconnexions | Among Us (17), PEAK (14), R.E.P.O. (9), Lethal Company (5), Pummel Party (4), Liar's Bar (3), Jackbox PP3 (3)… |
| Départ de l'hôte qui arrête tout | Liar's Bar (2), Buckshot Roulette (2), Lethal Company, R.E.P.O., Among Us |
| Impossible de rejoindre ou chargement sans fin | Liar's Bar (2), Fall Guys (2), Among Us, Buckshot Roulette, Lethal Company, Tabletop Simulator |
| Retour au salon et revanche pénibles | Liar's Bar (2), Among Us (2), Fall Guys |
| Reconnexion demandée | Among Us, PEAK (2), Pummel Party, Golf With Your Friends, R.E.P.O., Lethal Company |
| « Bien seulement entre amis » | présent dans les 13 jeux (Liar's Bar 14, Among Us 13, Lethal Company 12…) |

La dernière ligne confirme le public visé par Dubito : ces jeux plaisent entre amis et déçoivent avec des inconnus. Le parcours « entre amis » est donc le cœur du sujet.

### 1. Entrer : invitation Steam, code, liste d'amis

**Ce que font les jeux**

- Buckshot Roulette invite par Steam ou par un identifiant de salon généré pour chaque salon (annonce de la bêta multijoueur, 2024-10-28). [Steam News Buckshot](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=2835570&count=100&maxlength=0&feeds=steam_community_announcements)
- Liar's Bar a ajouté la copie de l'identifiant du salon pour le partager (2024-10-08). [Steam News Liar's Bar](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3097560&count=60&maxlength=0&feeds=steam_community_announcements)
- PEAK a ajouté des codes de salon le 2026-09-02, copiables depuis le menu pause et saisis via « Join Game » au menu principal. Les invitations Steam restent possibles, et une option masque le code pour les streamers. Les correctifs des 2026-09-14, 2026-09-28 et 2026-10-02 traitent ensuite des codes invalides qui bloquaient sur l'écran de chargement ou cassaient les boutons du menu. [Steam News PEAK](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3527290&count=100&maxlength=0&feeds=steam_community_announcements)
- Among Us : mode streamer où le code est remplacé par « Click to copy » (2022-06-21). Message « Room Code Copied » corrigé (2024-10-22). Depuis 2025, on peut voir les réglages d'un salon avant d'y entrer par code (feuille de route 2025-02-18). [Steam News Among Us](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=945360&count=100&maxlength=0&feeds=steam_community_announcements)
- Jackbox Party Pack 8 et 9 : code masquable, salon protégé par mot de passe, nombre maximal de joueurs ([PP8, 2021-09-22](https://www.jackboxgames.com/streaming-moderation-accessibility-features-jackbox-party-pack-eight/)). Connexion par QR code qui préremplit le code ([PP9, 2022-08-25](https://www.jackboxgames.com/the-ability-to-kick-players-and-other-new-features-coming-to-party-pack-9/)). On rejoint en saisissant le code affiché chez l'hôte, puis l'hôte lance ([How to play](https://www.jackboxgames.com/how-to-play), consulté le 2026-12-03).
- R.E.P.O. : le bouton d'invitation ouvre la fenêtre d'invitation Steam plutôt que l'overlay Amis (v0.2.0, 2025-06-26). Ce bouton ne faisait rien quand l'overlay Steam était désactivé (corrigé en v0.2.1, 2025-07-09). L'écran de démarrage manquait quand le jeu était lancé par une invitation (v0.3.1, 2025-11-14). [Steam News R.E.P.O.](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3241660&count=100&maxlength=0&feeds=steam_community_announcements)

**Ce dont les joueurs se plaignent**

- Liar's Bar : impossible de se connecter aux parties ou expulsion après avoir attendu les autres ([avis, 2024-12-10](https://steamcommunity.com/id/SenApai07/recommended/3097560/)). Impossible de retrouver ses amis après la suppression du choix de région ([avis, 2026-07-04](https://steamcommunity.com/id/le_toubib_qc/recommended/3097560/)). Une minute pour trouver un salon, puis encore une pour peut-être s'y connecter ([avis, 2026-10-30](https://steamcommunity.com/id/UClmBXHsltWTl-AQUsf_Q9Tw/recommended/3097560/)).
- Among Us : en 2020, près d'une heure d'essais pour rejoindre sa première partie avec des amis ([avis FR, 2020-09-23](https://steamcommunity.com/profiles/76561198179344502/recommended/945360/)). Il est impossible de retrouver la bonne personne dans le salon, car seul un identifiant technique est affiché ([avis FR, 27 août](https://steamcommunity.com/profiles/76561199759223986/recommended/945360/)).
- Buckshot Roulette : les parties à 3 ou 4 ne se lancent pas ([avis FR, 2025-10-29](https://steamcommunity.com/profiles/76561199349410556/recommended/2835570/)). Le bouton de départ a disparu ([avis, 2024-12-20](https://steamcommunity.com/profiles/76561199527895184/recommended/2835570/)).

**Ce que dit Steamworks** (docs non datées, consultées le 2026-12-03)

- Types de salon : **privé** (accès sur invitation seulement), **amis seulement** (amis et invités, absent des listes publiques), **public** et **invisible**. L'hôte peut fermer l'accès au salon (`SetLobbyJoinable`) et fixer la limite de membres. [ISteamMatchmaking](https://partner.steamgames.com/doc/api/ISteamMatchmaking)
- Si le jeu est fermé, une invitation acceptée le lance avec `+connect_lobby <id>`. Si le jeu tourne déjà, il reçoit `GameLobbyJoinRequested_t`, et c'est au jeu de décider s'il y obéit. `ActivateGameOverlayInviteDialog` ouvre l'overlay sur la fenêtre d'invitation du salon. [Matchmaking](https://partner.steamgames.com/doc/features/multiplayer/matchmaking)
- La clé de rich presence `connect` active le bouton « Rejoindre » dans la liste d'amis et sur le profil. `GameOverlayActivated_t` signale l'ouverture de l'overlay, et la doc ne prévoit une pause que pour les jeux solo. [ISteamFriends](https://partner.steamgames.com/doc/api/ISteamFriends)

### 2. Attente et connexion

- Lethal Company : un client qui n'arrivait pas à se connecter voyait un chargement sans fin, et l'hôte devait relancer (v40, 2023-11-11). [Steam News Lethal Company](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=1966720&count=100&maxlength=0&feeds=steam_community_announcements). Un joueur demande encore de ne plus perdre de temps sur des parties invalides ([avis, 2026-05-29](https://steamcommunity.com/profiles/76561198040828368/recommended/1966720/)).
- Phasmophobia : des joueurs restaient sur « Connecting » en rejoignant par invitation d'un ami (correctif 0.14.2.1, 2025-10-16). [Steam News Phasmophobia](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=739630&count=100&maxlength=0&feeds=steam_community_announcements)
- Among Us : des joueurs restaient sur l'écran de recherche après une coupure réseau (2025-05-20). [Steam News Among Us](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=945360&count=100&maxlength=0&feeds=steam_community_announcements)
- Recommandation pro : au-delà d'environ 1 s, signaler que le système travaille. Au-delà d'environ 10 s, donner une indication de progression et un moyen clair d'interrompre. [NN/g, Response Times (1993, mis à jour en 2014)](https://www.nngroup.com/articles/response-times-3-important-limits/)

### 3. Salon : qui est là, qui attend quoi

- Among Us : un équipier qui attend l'hôte peut ouvrir un résumé des réglages choisis (2024-06-18). Les boutons d'expulsion ont été rendus plus visibles (2022-10-18). Le chargement attend désormais tous les joueurs du salon (2022-06-21). [Steam News Among Us](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=945360&count=100&maxlength=0&feeds=steam_community_announcements)
- Buckshot Roulette : les joueurs du salon sont prévenus quand l'hôte change un réglage. Ils voient la catégorie modifiée, pas la valeur (2024-11-16). [Steam News Buckshot](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=2835570&count=100&maxlength=0&feeds=steam_community_announcements)
- Pummel Party : les invités voient combien de joueurs ont fini de charger (1.13.2, 2023-09-13). [Steam News Pummel Party](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=880940&count=100&maxlength=0&feeds=steam_community_announcements)
- Lethal Company : liste des joueurs en jeu, avec lien vers le profil Steam et expulsion par l'hôte (v40, 2023-11-11). Un joueur décrit l'envers : l'hôte expulse deux inconnus pour faire de la place à son ami oublié ([avis, 2024-02-27](https://steamcommunity.com/profiles/76561198239727208/recommended/1966720/)).
- R.E.P.O. : expulsion depuis le salon ou en cours de niveau, sans retour possible. Mot de passe pour les salons privés. Clic sur l'avatar pour ouvrir le profil Steam (v0.2.0, 2025-06-26). [Steam News R.E.P.O.](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3241660&count=100&maxlength=0&feeds=steam_community_announcements)
- Jackbox : l'expulsion se fait au salon. En cours de partie, elle n'est permise que si le nombre de joueurs reste au-dessus du minimum ([PP9, 2022-08-25](https://www.jackboxgames.com/the-ability-to-kick-players-and-other-new-features-coming-to-party-pack-9/)). Abus constaté ailleurs : un joueur de Buckshot Roulette a été expulsé deux fois juste avant de gagner ([avis, 2026-09-28](https://steamcommunity.com/profiles/76561199526527178/recommended/2835570/)). C'est une opinion isolée, mais le mécanisme est clair.
- Phasmophobia : quand l'hôte quittait le salon, les autres ne pouvaient plus lancer (corrigé en 0.19.0.0, 2026-08-25). [Steam News Phasmophobia](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=739630&count=100&maxlength=0&feeds=steam_community_announcements)

### 4. Pendant la partie : départs, hôte, overlay

- **Hôte qui part** (preuve : plusieurs jeux) :
  - Liar's Bar : la partie s'arrête quand l'hôte quitte, souvent parce qu'il perd ([avis, 2025-12-10](https://steamcommunity.com/id/FruitNDoggie/recommended/3097560/) ; [avis, 2024-10-22](https://steamcommunity.com/profiles/76561199748601640/recommended/3097560/)).
  - Le studio de Liar's Bar annonce en 2024-10-14 qu'il travaille sur la migration d'hôte. Il la livre le 2024-11-27 et la justifie par les parties qui s'arrêtaient au départ de l'hôte. Le 2024-12-27, il corrige une partie bloquée pendant une migration. [Steam News Liar's Bar](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3097560&count=60&maxlength=0&feeds=steam_community_announcements)
  - Buckshot Roulette : si l'hôte part, la partie se termine. Un hôte mort n'a rien à faire et attend la fin ([avis, 2025-01-21](https://steamcommunity.com/id/imfalling123/recommended/2835570/) ; [avis, 2024-12-14](https://steamcommunity.com/id/deivedux/recommended/2835570/)).
  - Jackbox PP9 : si l'hôte perd la connexion, la salle n'est pas détruite. Le jeu se met en pause 5 minutes et garde joueurs et données ([2022-08-25](https://www.jackboxgames.com/the-ability-to-kick-players-and-other-new-features-coming-to-party-pack-9/)).
  - Steam : si le propriétaire d'un salon Steam le quitte, un autre membre en devient propriétaire automatiquement ([ISteamMatchmaking](https://partner.steamgames.com/doc/api/ISteamMatchmaking)). Le **groupe** peut donc survivre au départ de l'hôte, même si la **partie** Mirror s'arrête.
- **Invité qui part** :
  - Liar's Bar a dû corriger l'ordre du tour qui se dérèglait quand un autre joueur que l'hôte partait (2024-10-08). [Steam News Liar's Bar](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3097560&count=60&maxlength=0&feeds=steam_community_announcements)
  - Among Us a dû corriger le texte quand plusieurs joueurs se déconnectent en même temps (2024-08-13). [Steam News Among Us](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=945360&count=100&maxlength=0&feeds=steam_community_announcements)
- **Reconnexion** :
  - Pummel Party : un joueur déconnecté peut revenir pendant 20 minutes. Un bot le remplace en attendant, et le menu propose de rejoindre la partie (1.14.1, 2024-07-29). [Steam News Pummel Party](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=880940&count=100&maxlength=0&feeds=steam_community_announcements). Avant cela, des joueurs demandaient une pause pour attendre le joueur déconnecté ([avis, 2018-12-24](https://steamcommunity.com/id/bradtwo/recommended/880940/)).
  - D'autres joueurs réclament une période de grâce ([PEAK, 2026-09-25](https://steamcommunity.com/profiles/76561199183759257/recommended/3527290/)) ou un retour en partie ([Golf With Your Friends, 2021-08-15](https://steamcommunity.com/id/laggylemon/recommended/431240/) ; [R.E.P.O., 2026-11-12](https://steamcommunity.com/id/_thesaw/recommended/3241660/)).
  - Jackbox PP3 : une déconnexion empêche de voir le score final ([avis, 2020-06-27](https://steamcommunity.com/profiles/76561197961754477/recommended/434170/)).
- **Remote Play Together** : il permet de jouer « comme assis devant le même ordinateur ». Il s'active automatiquement pour les jeux marqués multijoueur ou coopération en local, ou écran partagé, et le développeur peut le couper. [Steam Remote Play](https://partner.steamgames.com/doc/features/remoteplay)

### 5. Fin, revanche, retour au salon

- Liar's Bar : un joueur demande pourquoi il faut revenir au salon, refaire « prêt » et recharger la carte après chaque main ([avis, 2026-09-10](https://steamcommunity.com/id/meanter/recommended/3097560/)). Un autre demande d'arrêter le retour au salon après chaque partie de 30 secondes ([avis, 2026-07-11](https://steamcommunity.com/id/kawaiidev/recommended/3097560/)).
- Among Us :
  - des joueurs restaient bloqués au salon après « Play Again » (2022-12-09, [Steam News](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=945360&count=100&maxlength=0&feeds=steam_community_announcements)) ;
  - des amis ne pouvaient plus rejoindre le salon après une partie, et le groupe devait recréer un salon ([avis, 2020-09-13](https://steamcommunity.com/id/kyrila/recommended/945360/)) ;
  - en 2026, des bots font croire à l'hôte que la partie n'existe plus ([avis, 2026-11-28](https://steamcommunity.com/profiles/76561199234598915/recommended/945360/)).
- Fall Guys : un joueur demande de pouvoir revenir au menu depuis n'importe quel écran, y compris les chargements ([avis, 2026-08-23](https://steamcommunity.com/id/linex240/recommended/1097150/)).

### 6. Messages d'erreur

- Phasmophobia : un joueur invité pendant une partie en cours ne voit plus « Game Full ». On lui dit que le contrat est en cours et qu'il pourra rejoindre à la fin (0.20.0.0, 2026-11-24). [Steam News Phasmophobia](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=739630&count=100&maxlength=0&feeds=steam_community_announcements)
- NN/g recommande :
  - placer le message près de sa cause ;
  - ne pas reposer sur la couleur seule ;
  - nommer le problème précis en langage simple et proposer l'étape suivante ;
  - conserver la saisie et prévenir l'erreur quand c'est possible.

  [NN/g, Error-Message Guidelines (2023-05-14)](https://www.nngroup.com/articles/error-message-guidelines/)

### 7. Ce qui reste une opinion ou une piste faible

- La rétention entre amis (« qui ramène qui ») n'est mesurée par aucune source ouverte ici. Les talks GDC trouvés sur la conception sociale ne traitent pas du salon. Les deux articles Game Developer lus sont anciens (1998, 2014) et généraux ([lobbying, 1998](https://gamedeveloper.com/design/the-rules-of-the-game-multi-player-lobbying) : l'attente est le premier ennemi du salon ; [qualité de vie, 2014](https://www.gamedeveloper.com/business/quality-of-life-features-for-creating-multiplayer-communites) : identifiants simples plutôt que codes difficiles à taper).
- Board Game Arena propose une revanche en fin de partie. Les seules sources trouvées sont des rapports de bugs, non ouverts : on ne s'appuie pas dessus.
- Un fil Liar's Bar signale une liste de salons qui ne charge pas pour un nouveau joueur ([discussion, 2024-11-23](https://steamcommunity.com/app/3097560/discussions/0/4635988093614243408)). C'est un témoignage isolé.

## Conséquences pour Dubito

1. **Deux portes d'entrée visibles dans le salon : « Inviter (Steam) » et le code.**
   - Le code reste affiché avec « Copier », qui devient « Code copié » au même endroit.
   - Une option « Masquer le code » (Options) affiche « •••• — Afficher / Copier ».
   - Si l'overlay ne s'ouvre pas, un message près du bouton renvoie au code : « L'overlay Steam est indisponible. Partage le code à la place. »
   - Sources : Buckshot Roulette, PEAK, Liar's Bar, Among Us (mode streamer), Jackbox PP8 ; correctif R.E.P.O. sur l'overlay désactivé ; D-66.
2. **Rejoindre sans passer par le menu.**
   - Lancé par une invitation (`+connect_lobby`), le jeu passe l'écran titre et affiche « Connexion à la table de Hugo… ».
   - Une invitation reçue en salon ou en partie (`GameLobbyJoinRequested_t`) demande d'abord : « Quitter ta table pour rejoindre Hugo ? ». En pleine partie, la confirmation rappelle le point 9.
   - Sources : [Matchmaking](https://partner.steamgames.com/doc/features/multiplayer/matchmaking), [ISteamFriends](https://partner.steamgames.com/doc/api/ISteamFriends) ; correctif R.E.P.O. sur le lancement par invitation.
3. **Rich presence lisible par les amis.**
   - Exemples : « Au salon de Hugo (3/6) », « En partie — 4 joueurs », « Résultats — revanche possible ».
   - Les joueurs d'une même table apparaissent groupés (`steam_player_group` et sa taille).
   - « Rejoindre » n'est actif que quand on peut entrer.
   - Textes en jetons localisés.
   - Sources : [Enhanced Rich Presence](https://partner.steamgames.com/doc/features/enhancedrichpresence), [ISteamFriends](https://partner.steamgames.com/doc/api/ISteamFriends), R.E.P.O. v0.3.0.
4. **Le salon Steam suit l'état de la table.**
   - Le salon est de type « amis seulement » ; le code reste valable pour les non-amis.
   - La limite de membres suit le réglage « Places max ».
   - L'accès est fermé au lancement, puis rouvert à l'écran de résultat, pour qu'un ami arrivé en retard entre pour la revanche.
   - Sources : [ISteamMatchmaking](https://partner.steamgames.com/doc/api/ISteamMatchmaking) ; respecte RULES §7 (on ne rejoint pas une partie commencée). Le choix entre « amis seulement » et « privé » relève du propriétaire.
5. **États de connexion bornés.**
   - Après environ 1 s, le bouton cliqué affiche « Connexion… » et propose « Annuler ».
   - Après un délai maximal à fixer en test (voir Incertitudes), on revient au champ du code, saisie conservée, avec la raison.
   - Aucun écran de chargement sans sortie.
   - Sources : NN/g Response Times ; Lethal Company v40, PEAK 2.4.c/2.5.a, Phasmophobia 0.14.2.1, Among Us 2025-05-20.
6. **Messages d'erreur qui disent quoi faire.** Ils s'affichent près du champ ou du bouton, avec texte et icône. Exemples :
   - « Hugo et ses amis sont en pleine partie. Tu pourras entrer à la fin : Hugo peut te réinviter. »
   - « La table de Hugo est complète (6/6). »
   - « Ce code ne correspond à aucune table ouverte. Vérifie le code reçu. »
   - « Steam n'est pas lancé. Ouvre Steam puis relance Dubito. »

   Sources : Phasmophobia 0.20.0.0, NN/g Error-Message Guidelines ; complète l'[audit des menus](2026-12-03-DOUTE-ET-MENUS.md).
7. **Salon qui répond à « qui attend quoi ? ».**
   - Chaque place montre l'avatar et le nom Steam, la couleur de siège et un statut écrit : Prêt, Pas prêt, Connexion…
   - Les réglages de l'hôte (chrono, places) sont visibles en lecture seule pour les invités.
   - Un changement s'annonce sur une ligne : « Hugo a réglé le chrono sur 60 s ».
   - À côté de Lancer, l'hôte lit ce qui bloque : « En attente de Léa (pas prête) ».
   - Sources : Among Us 2024-06-18, Buckshot Roulette 2024-11-16, Pummel Party 1.13.2 ; avis FR Among Us sur l'identifiant technique ; [D-63](../DECISIONS.md).
8. **« Retirer du salon » pour l'hôte, au salon seulement.**
   - Jamais pendant la partie : l'exclusion en jeu reste celle de RULES §5.
   - Le joueur retiré lit : « Hugo t'a retiré du salon. »
   - Sources : Lethal Company v40, R.E.P.O. v0.2.0, Jackbox PP9 ; avis Buckshot Roulette sur l'expulsion avant la victoire.
   - **À arbitrer : UX §6** (nouvelle commande). RULES n'est pas touché.
9. **Quitter en pleine partie : une confirmation qui dit la conséquence.**
   - Invité : « Quitter ? Tes cartes seront retirées du jeu et tu ne pourras pas revenir dans cette partie. »
   - Hôte : « Quitter arrêtera la partie pour les 4 autres joueurs, sans vainqueur. »
   - Sources : RULES §7 ; avis Liar's Bar et Buckshot Roulette sur l'hôte qui quitte quand il perd ; NN/g (prévenir l'erreur).
10. **Départ de l'hôte : sauver au moins le groupe.**
    - Aujourd'hui, RULES §7 renvoie tout le monde au menu.
    - Proposition : la partie s'arrête toujours, sans vainqueur. Le salon Steam, dont la propriété passe automatiquement à un autre membre, devient le nouveau salon. Le nouveau propriétaire devient hôte et peut relancer.
    - Message pour tous : « Hugo (hôte) a quitté la partie. Elle est terminée, sans vainqueur. Léa devient l'hôte du salon. »
    - Option minimale : retour au menu avec ce même message, et rien d'autre.
    - Sources : ISteamMatchmaking ; migration d'hôte de Liar's Bar (2024-11-27) ; pause hôte de 5 min chez Jackbox PP9 ; avis Liar's Bar et Buckshot Roulette.
    - **À arbitrer : RULES §7** (« retour au menu ») et **VISION** (pas de migration d'hôte). La partie en cours n'est pas migrée.
11. **Départ d'un invité : un message à la place unique (D-134) et un siège qui se vide visiblement.**
    - Message : « Léa a quitté la table : ses cartes sont retirées du jeu. »
    - Le doute éventuel est résolu d'abord (RULES §7).
    - Sources : correctifs Liar's Bar (2024-10-08) et Among Us (2024-08-13).
12. **Revanche en un geste depuis l'écran de résultat.**
    - Chaque joueur coche « Revanche » ; sa place affiche ✓ ou « Parti ».
    - L'hôte lance dès que 2 joueurs ou plus ont accepté, sans repasser par le salon ni recharger le tribunal. Les places sont retirées au hasard (RULES §3).
    - Un bouton « Retour au salon » sert à changer les réglages ou à attendre un nouvel ami.
    - Sources : deux avis Liar's Bar de 2026, avis et correctif Among Us sur « Play Again », UX §5.
    - **À arbitrer : D-63** (la revanche ramène au salon, prêts remis à zéro).
13. **L'overlay ne met jamais la partie en pause.**
    - Le chrono continue pendant l'overlay.
    - À sa fermeture pendant son tour, un message en tête : « À toi — 12 s ».
    - Sources : [ISteamFriends](https://partner.steamgames.com/doc/api/ISteamFriends) (la pause sur overlay est prévue pour le solo) ; RULES §5 (le chrono ne s'arrête pas).
14. **Ne pas déclarer de multijoueur local sur la page Steam**, pour que Remote Play Together ne s'active pas automatiquement.
    - Raison : Dubito repose sur des mains privées par joueur (RULES §9), alors que Remote Play Together partage la partie « comme devant le même ordinateur ».
    - Source : [Steam Remote Play](https://partner.steamgames.com/doc/features/remoteplay).

## Incertitudes à tester en playtest

- **Code** : longueur et alphabet (sans 0/O, 1/I), copie-collage depuis Discord, saisie à la voix (« c'est quoi le code ? »). Mesurer le temps entre l'arrivée de l'invitation et la place au salon, pour l'invitation Steam et pour le code.
- **Délai de connexion** : à partir de quand un joueur pense que « ça ne marche pas » ? Choisir le délai maximal du point 5 (entre 10 et 20 s) sur observation.
- **Prêt** : le bouton Prêt (D-63) aide-t-il ou retarde-t-il entre amis qui se parlent sur Discord ? Comparer avec un départ libre de l'hôte.
- **Revanche** : comparer la revanche directe (point 12) et le retour au salon (D-63). Compter les revanches lancées et le temps entre résultat et première pose.
- **Départ de l'hôte** : comment le groupe réagit-il à une partie perdue sans vainqueur ? Relance-t-il ? La variante « le salon survit » (point 10) change-t-elle ce comportement ?
- **Ami en retard** : attend-il volontiers la fin d'une partie qui peut être longue (RULES §6, sans durée maximale) ? Faudrait-il un jour une place de spectateur ? Ce serait une question de périmètre, hors V1.
- **Overlay pendant son tour** : combien de tours sont sautés parce qu'un joueur invitait quelqu'un ? Le message de retour suffit-il ?
- **Retirer du salon** : la commande crée-t-elle de la gêne entre amis ? Est-elle utilisée seulement contre un joueur absent ?
- **Remarque de méthode** : l'endpoint JSON des avis Steam redirige vers l'accueil de la boutique depuis cet environnement (2026-12-03). Il faut le revérifier avant une prochaine étude.

## Sources

Docs Steamworks et pros (consultées le 2026-12-03, sans date de publication sauf mention) :

- [Steamworks, Matchmaking & Lobbies](https://partner.steamgames.com/doc/features/multiplayer/matchmaking) : `+connect_lobby`, `GameLobbyJoinRequested_t`, fenêtre d'invitation de l'overlay, données de salon.
- [Steamworks, ISteamMatchmaking](https://partner.steamgames.com/doc/api/ISteamMatchmaking) : types de salon, accès au salon, limite de membres, propriété transmise au départ du propriétaire, états d'entrée, de sortie, de déconnexion et d'expulsion.
- [Steamworks, ISteamFriends](https://partner.steamgames.com/doc/api/ISteamFriends) : clés `status` et `connect`, bouton « Rejoindre », `GameRichPresenceJoinRequested_t`, `GameOverlayActivated_t`.
- [Steamworks, Enhanced Rich Presence](https://partner.steamgames.com/doc/features/enhancedrichpresence) : `steam_display`, jetons localisés, `steam_player_group` et sa taille.
- [Steamworks, Remote Play](https://partner.steamgames.com/doc/features/remoteplay) : Remote Play Together, activation automatique pour le multijoueur local.
- [NN/g, Error-Message Guidelines, 2023-05-14](https://www.nngroup.com/articles/error-message-guidelines/) : règles des messages d'erreur.
- [NN/g, Response Times: The 3 Important Limits, 1993 (mis à jour en 2014)](https://www.nngroup.com/articles/response-times-3-important-limits/) : seuils de 0,1, 1 et 10 s.
- [Jackbox, nouveautés Party Pack 9, 2022-08-25](https://www.jackboxgames.com/the-ability-to-kick-players-and-other-new-features-coming-to-party-pack-9/) : expulsion encadrée, pause de 5 min pour l'hôte, QR code.
- [Jackbox, Party Pack 8, streaming et modération, 2021-09-22](https://www.jackboxgames.com/streaming-moderation-accessibility-features-jackbox-party-pack-eight/) : code masquable, mot de passe, nombre maximal de joueurs.
- [Jackbox, How to play](https://www.jackboxgames.com/how-to-play) (consulté le 2026-12-03) : code affiché par l'hôte, lancement par l'hôte.
- [Game Developer, The Rules of the Game: Multi-Player Lobbying, 1998-09-04](https://gamedeveloper.com/design/the-rules-of-the-game-multi-player-lobbying) : l'attente au salon est le problème principal (source ancienne).
- [Game Developer, Quality of Life Features for Creating Multiplayer Communities, 2014-09-09](https://www.gamedeveloper.com/business/quality-of-life-features-for-creating-multiplayer-communites) : identifiants simples (source ancienne).

Notes de version officielles (API Steam News, lues le 2026-12-03) :

- [Liar's Bar](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3097560&count=60&maxlength=0&feeds=steam_community_announcements) : copie de l'identifiant et expulsion au salon (2024-10-08), migration d'hôte annoncée (2024-10-14) puis livrée (2024-11-27), correctif de migration (2024-12-27), écrans du salon refaits (2026-01-14).
- [Buckshot Roulette](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=2835570&count=100&maxlength=0&feeds=steam_community_announcements) : invitation Steam ou identifiant de salon (2024-10-28), salon prévenu des réglages changés (2024-11-16).
- [PEAK](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3527290&count=100&maxlength=0&feeds=steam_community_announcements) : codes de salon et option streamer (2026-09-02), correctifs des codes invalides (2026-09-14, 2026-09-28, 2026-10-02).
- [Among Us](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=945360&count=100&maxlength=0&feeds=steam_community_announcements) : mode streamer (2022-06-21), « Play Again » bloqué (2022-12-09), réglages visibles par les invités (2024-06-18), coupures et textes (2024-08-13, 2025-05-20), réglages visibles avant d'entrer par code (2025-02-18).
- [Phasmophobia](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=739630&count=100&maxlength=0&feeds=steam_community_announcements) : « Connecting » bloqué par invitation (2025-10-16), lancement impossible après le départ de l'hôte (2026-08-25), message « contrat en cours » au lieu de « Game Full » (2026-11-24).
- [Lethal Company](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=1966720&count=100&maxlength=0&feeds=steam_community_announcements) : liste des joueurs avec expulsion, chargement sans fin corrigé (2023-11-11).
- [R.E.P.O.](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3241660&count=100&maxlength=0&feeds=steam_community_announcements) : invitation, expulsion et mot de passe (2025-06-26), overlay désactivé (2025-07-09), rich presence groupée (2025-10-30), écran de lancement par invitation (2025-11-14).
- [Pummel Party](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=880940&count=100&maxlength=0&feeds=steam_community_announcements) : chargement visible par les invités (2023-09-13), reconnexion sous 20 min (2024-07-29).

Avis Steam négatifs cités (pages publiques `negativereviews`, lues le 2026-12-03) :

- Liar's Bar :
  - [2024-10-22](https://steamcommunity.com/profiles/76561199748601640/recommended/3097560/) : l'hôte qui perd dissout le salon.
  - [2024-12-10](https://steamcommunity.com/id/SenApai07/recommended/3097560/) : connexion impossible, expulsion après l'attente.
  - [2025-12-10](https://steamcommunity.com/id/FruitNDoggie/recommended/3097560/) : la partie s'arrête avec l'hôte.
  - [2026-07-04](https://steamcommunity.com/id/le_toubib_qc/recommended/3097560/) : impossible de retrouver ses amis.
  - [2026-07-11](https://steamcommunity.com/id/kawaiidev/recommended/3097560/) : retour au salon après chaque partie.
  - [2026-09-10](https://steamcommunity.com/id/meanter/recommended/3097560/) : retour au salon, « prêt » et rechargement à chaque main.
  - [2026-10-30](https://steamcommunity.com/id/UClmBXHsltWTl-AQUsf_Q9Tw/recommended/3097560/) : deux attentes successives pour entrer.
- Buckshot Roulette :
  - [2024-12-14](https://steamcommunity.com/id/deivedux/recommended/2835570/) : tout dépend de la présence de l'hôte.
  - [2024-12-20](https://steamcommunity.com/profiles/76561199527895184/recommended/2835570/) : bouton de départ absent.
  - [2025-01-21](https://steamcommunity.com/id/imfalling123/recommended/2835570/) : le départ de l'hôte termine la partie.
  - [2025-10-29, FR](https://steamcommunity.com/profiles/76561199349410556/recommended/2835570/) : parties à 3 ou 4 qui ne se lancent pas.
  - [2026-09-28](https://steamcommunity.com/profiles/76561199526527178/recommended/2835570/) : expulsé juste avant de gagner.
- Among Us :
  - [2020-09-13](https://steamcommunity.com/id/kyrila/recommended/945360/) : amis bloqués hors du salon après une partie, « Game not found ».
  - [2020-09-23, FR](https://steamcommunity.com/profiles/76561198179344502/recommended/945360/) : près d'une heure pour rejoindre.
  - [27 août, FR](https://steamcommunity.com/profiles/76561199759223986/recommended/945360/) : identifiant technique au lieu d'un nom reconnaissable.
  - [2026-11-28](https://steamcommunity.com/profiles/76561199234598915/recommended/945360/) : relance impossible, « la partie n'existe pas ».
- Lethal Company :
  - [2024-02-27](https://steamcommunity.com/profiles/76561198239727208/recommended/1966720/) : expulsions par l'hôte.
  - [2026-05-29](https://steamcommunity.com/profiles/76561198040828368/recommended/1966720/) : parties invalides, reconnexions à des parties où l'on a été expulsé.
- [PEAK, 2026-09-25](https://steamcommunity.com/profiles/76561199183759257/recommended/3527290/) : période de grâce après une déconnexion.
- Pummel Party :
  - [2018-12-24](https://steamcommunity.com/id/bradtwo/recommended/880940/) : pas de retour possible, pause demandée.
  - [2019-03-01](https://steamcommunity.com/profiles/76561198010526874/recommended/880940/) : déconnexions et sauvegarde inutilisable.
- [Golf With Your Friends, 2021-08-15](https://steamcommunity.com/id/laggylemon/recommended/431240/) : retour en partie demandé.
- [R.E.P.O., 2026-11-12](https://steamcommunity.com/id/_thesaw/recommended/3241660/) : pas de reconnexion.
- [Jackbox Party Pack 3, 2020-06-27](https://steamcommunity.com/profiles/76561197961754477/recommended/434170/) : score final perdu par déconnexion.
- [Fall Guys, 2026-08-23](https://steamcommunity.com/id/linex240/recommended/1097150/) : sortie vers le menu depuis tout écran.
- [Liar's Bar, discussion « more than 4 players », 2024-11-23](https://steamcommunity.com/app/3097560/discussions/0/4635988093614243408) : liste de salons qui ne charge pas (témoignage isolé).
