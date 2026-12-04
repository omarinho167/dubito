# Avis Steam négatifs et discussions des jeux proches de Dubito : leçons UX et multijoueur

Que reprochent les joueurs Steam aux jeux de cartes, de bluff et de table entre amis, côté interface, salon et expérience multijoueur ?
Qu'aiment-ils au contraire, et qu'est-ce que Dubito doit changer, confirmer ou préserver ?

Recherche du **4 décembre 2026** (collecte du 3 au 4 décembre), dans le cadre de l'étude UX de [D-152](../DECISIONS.md) et [D-154](../DECISIONS.md). Elle complète [CONCURRENCE.md](CONCURRENCE.md) et l'[étude Liar's Bar](2026-11-28-ETUDE-LIARS-BAR.md), sans les répéter. Les numéros entre crochets renvoient à la section 8.

## 1. Ce qu'on retient

1. **Le départ de l'hôte qui tue la partie** est la plainte multijoueur la plus votée de Liar's Bar en octobre et novembre 2024. Les avis de l'époque totalisent plusieurs centaines de votes « utile ». Le studio a ajouté la migration d'hôte le 27 novembre 2024 [N3, N4]. Dubito a choisi exactement ce qui a été reproché : `RULES §7`, pas de migration en V1.
2. **Quitter en perdant** est la deuxième plaie : Liar's Bar, Among Us, Buckshot Roulette et Bogos Binted. Ce sont souvent des joueurs éliminés ou déjà sûrs de perdre. Dubito l'atténue par conception, puisque personne n'est éliminé (VISION). Il faut le préserver.
3. **Un joueur bloqué ou absent fige toute la table** dans les jeux sans chrono (Buckshot Roulette, Liar's Bar). Les joueurs réclament un chrono réglé par l'hôte [BD1]. À l'inverse, un chrono imposé avec exclusion automatique exclut des joueurs lents ou en situation de handicap [U4, U6, E10].
4. **Revanche** : devoir refaire un salon après chaque partie est une plainte récurrente et très concrète (Exploding Kittens 2, Cheater's Table, Liar's Bar). D-63 va déjà dans le bon sens : il faut le tenir.
5. **Rejoindre doit être sans friction** : un compte tiers, un lanceur, un salon désynchronisé, aucune invitation ou un code périmé suffisent à faire rembourser le jeu (UNO, Exploding Kittens 2, Town of Salem 2, Buckshot Roulette).
6. **Les animations lentes et non sautables, ainsi que les répliques répétées**, usent vite (Poker Night 2, Exploding Kittens 2, Liar's Bar, Buckshot Roulette). Une caméra qui suit d'office un personnage empêche aussi d'observer les autres [P3].
7. **Mauvais clics irréversibles** : défausser au lieu de jouer (Balatro), impossible d'annuler un geste (Buckshot Roulette), clic droit ou touche Entrée qui déconnecte (UNO, Liar's Bar).
8. **Pouvoir lire hors de son tour** : texte des cartes, rappel des règles, vue du spectateur. Ce manque revient dans Exploding Kittens 2, Card Shark, Golf With Your Friends et Liar's Bar.
9. **Repérer les joueurs sans compter sur la couleur** est une demande forte. L'avis Among Us le plus voté de notre échantillon y est consacré (plus de 6 000 votes) [AU3]. Pummel Party et Buckshot Roulette sont aussi cités.
10. **Le français et l'AZERTY** reviennent souvent dans les avis rédigés en français (Liar's Bar, Among Us, Pummel Party, Jackbox).
11. **Rares plaintes de caméra ou de nausée** : moins de 1 % des avis. La caméra assise et limitée n'est pas un risque prioritaire.
12. **Ce que les joueurs aiment** : se disputer et s'accuser entre amis, des règles comprises tout de suite, des moments de tension qui créent des histoires, des personnages qui réagissent, une interface vive (Balatro) et des parties courtes.

## 2. Méthode et corpus

**Collecte.** L'endpoint JSON `store.steampowered.com/appreviews/` redirigeait vers l'accueil du magasin depuis notre connexion. Nous avons donc lu les mêmes avis sur les pages publiques de la communauté : `steamcommunity.com/app/<appid>/negativereviews/` et `positivereviews/`. Le tri retenu est « les plus utiles », avec la pagination `homecontent`, par lots de 10 et au moins 1,5 s entre deux requêtes, sans identifiant. Un script local (hors dépôt) a extrait le texte, la date, le temps de jeu et le lien.
**Langues.** Le filtre `french` porte sur la langue Steam de l'auteur. Environ 217 des 339 avis ainsi obtenus sont rédigés en français, les autres en anglais.
**Discussions.** Nous avons relevé les 325 sujets récents du forum général de 6 jeux, soit 4 pages par jeu, en filtrant les titres et les premiers messages par mots-clés. Nous y avons ajouté une recherche « lobby » sur Liar's Bar et 5 fils lus en entier. La recherche interne des forums a ensuite été bloquée par Steam (HTTP 429) et nous n'avons pas insisté.
**Notes de mise à jour.** L'API publique `ISteamNews` de Liar's Bar a servi à dater les correctifs.

| Jeu | Appid | Négatifs anglais | Négatifs filtre français | Positifs anglais |
|---|---|---|---|---|
| Liar's Bar | 3097560 | 60 | 30 | 20 |
| Buckshot Roulette | 2835570 | 60 | 30 | 20 |
| Inscryption | 1092790 | 60 | 30 | 20 |
| Balatro | 2379780 | 60 | 30 | 20 |
| Tabletop Simulator | 286160 | 60 | 30 | 20 |
| Card Shark | 1371720 | 34 | 0 | 0 |
| Poker Night 2 (retiré de la vente, avis toujours visibles) | 234710 | 60 | 19 | 20 |
| Pummel Party | 880940 | 60 | 30 | 20 |
| Among Us | 945360 | 60 | 30 | 20 |
| The Jackbox Party Pack 11 | 3364070 | 22 | 1 | 20 |
| Golf With Your Friends | 431240 | 60 | 30 | 20 |
| UNO (Ubisoft) | 470220 | 60 | 30 | 20 |
| Exploding Kittens 2 | 2999030 | 60 | 5 | 20 |
| Bogos Binted? *(ajout : bluff entre amis)* | 3588490 | 60 | 0 | 20 |
| Town of Salem 2 *(ajout : déduction sociale, salons)* | 2140510 | 60 | 14 | 20 |
| Party Animals *(ajout : jeu entre amis en ligne)* | 1260320 | 60 | 30 | 20 |
| Cheater's Table *(ajout : bluff de cartes, 2026)* | 3951810 | 5 | 0 | 20 |
| Bluff Card Game *(ajout : le seul « Cheat » trouvé sur Steam)* | 4753450 | 0 | 0 | 1 |
| Liar's Dice (Online) *(ajout : bluff)* | 3533640 | 1 | 0 | 1 |
| **Total : 1 563 avis** | | **902** | **339** | **322** |

Les avis Card Shark ont été réduits à 34 par l'interruption de la collecte (redémarrage du PC). Bluff Card Game, Liar's Dice et Cheater's Table ont trop peu d'avis négatifs pour être comptés. Ils servent seulement d'exemples.

**Lecture.** Nous avons lu en entier les 180 avis négatifs de Liar's Bar et de Buckshot Roulette. Pour les autres jeux, nous avons lu l'extrait autour du mot-clé de chaque avis négatif signalé, soit environ 450 avis, et parcouru les 20 positifs les plus utiles de chaque jeu.
**Comptage.** Le tableau de la section 3 compte les avis négatifs qui contiennent au moins un mot-clé de la catégorie, en anglais ou en français (liste stricte, par exemple `host left|leaver|afk|disconnect|rejoin` pour « Départs »). Ces chiffres sont des **ordres de grandeur**. Un avis peut compter dans plusieurs catégories, et la lecture a montré quelques faux positifs, signalés sous le tableau.
**Fréquent ou anecdote.** Une plainte est dite *fréquente* si elle apparaît dans au moins 5 avis et 3 jeux. Elle est dite *ponctuelle* si un seul jeu la porte, et *anecdote* si 1 ou 2 avis seulement la portent.

## 3. Tableau : jeux × catégories de plaintes (avis négatifs, anglais + français)

Catégories : **A** salon, invitation, connexion · **B** déconnexion, hôte parti, AFK, départs · **C** lisibilité · **D** contrôles et mauvais clics · **E** rythme, attente, animations non sautables · **F** tutoriel et règles · **G** menus et options · **H** caméra et nausée · **I** sons, voix et musique · **J** répétition de la mise en scène · **K** accessibilité et langue.

| Jeu | n | A | B | C | D | E | F | G | H | I | J | K |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Liar's Bar | 90 | 19 | 9 | 2 | 1 | 6 | 2 | 2 | 1 | 28* | 2 | 2 |
| Buckshot Roulette | 90 | 6 | 2 | 2 | 4 | 5 | 0 | 4 | 2 | 4 | 9 | 4 |
| Inscryption | 90 | 0 | 1 | 8 | 3 | 12 | 5 | 2 | 0 | 8 | 4 | 1 |
| Balatro | 90 | 0 | 2 | 5 | 6 | 5 | 4 | 1 | 0 | 11 | 16 | 1 |
| Tabletop Simulator | 90 | 5 | 2 | 4 | 9 | 3 | 3 | 4 | 1 | 2 | 0 | 0 |
| Card Shark | 34 | 1 | 0 | 5 | 11 | 11 | 12 | 3 | 1 | 10 | 5 | 0 |
| Poker Night 2 | 79 | 0 | 2 | 4 | 3 | 12 | 3 | 7 | 2 | 19 | 12 | 1 |
| Pummel Party | 90 | 3 | 4 | 3 | 5 | 1 | 0 | 1 | 0 | 2 | 0 | 3 |
| Among Us | 90 | 14 | 15 | 2 | 6 | 3 | 0 | 4 | 0 | 0 | 0 | 2 |
| Jackbox Party Pack 11 | 23 | 0 | 1 | 0 | 2 | 2 | 1 | 0 | 0 | 2 | 0 | 1 |
| Golf With Your Friends | 90 | 4 | 2 | 4 | 2 | 5 | 2 | 4 | 3 | 2 | 0 | 1 |
| UNO | 90 | 26 | 8 | 0 | 1 | 7 | 3 | 6 | 0 | 1 | 0 | 0 |
| Exploding Kittens 2 | 65 | 19 | 5 | 3 | 2 | 5 | 2 | 3 | 0 | 3 | 2 | 1 |
| Bogos Binted? | 60 | 4 | 2 | 1 | 2 | 2 | 1 | 1 | 0 | 0 | 3 | 0 |
| Town of Salem 2 | 74 | 18 | 2 | 5 | 2 | 5 | 9 | 2 | 0 | 5 | 2 | 1 |
| Party Animals | 90 | 10 | 5 | 3 | 6 | 5 | 6 | 3 | 0 | 4 | 1 | 2 |
| **Total (1 235 avis)** | | **129** | **62** | **51** | **65** | **89** | **53** | **47** | **10** | **101** | **56** | **20** |

Lecture du tableau, avec les faux positifs repérés :

- \* **Liar's Bar, I** : 18 de ces avis contestent surtout les **voix générées par IA**. C'est une question d'éthique et de production, pas d'interface (hors sujet ici, mais à noter pour les sons de Dubito, D-13).
- **Hors catégorie, mais massif** : la **triche** dans Liar's Bar (environ 20 des 60 avis anglais, dont les deux avis négatifs les plus votés [S16, S17]). Les joueurs voient les cartes des autres ou les modifient. Elle n'entre pas dans le tableau, mais elle confirme l'importance de la confidentialité côté hôte (`RULES §9`, D-62).
- **UNO, A** et **Exploding Kittens 2, A** : surtout le compte tiers obligatoire (Ubisoft Connect, Bubble) et les serveurs, plus des salons désynchronisés.
- **Town of Salem 2, A** : environ un tiers de ces avis parle des serveurs Discord et de leur modération, pas du salon de jeu.
- **Balatro, J** et **Inscryption, E** : le sujet est surtout la conception du jeu (hasard, deuxième acte), rarement la mise en scène.
- **Card Shark, D/E/F** : jeu solo d'adresse. Il est utile pour « réapprendre une règle » et « chrono trop serré », pas pour le multijoueur.

## 4. Constats par catégorie

### A. Salon, invitations, connexion (fréquent : 129 avis, 12 jeux)

- **Compte ou lanceur tiers avant de jouer entre amis** : c'est la première cause de colère pour UNO et Exploding Kittens 2. Les joueurs décrivent un parcours d'une heure avant la première partie, puis renoncent ou se font rembourser [U1, E4, TS5].
- **Salon désynchronisé ou incomplet** : chacun voit une liste de joueurs différente, l'un des amis reste coincé dans le salon au lancement, et quatre joueurs n'arrivent jamais à se réunir [U2, U3].
- **Pas d'invitation entre amis** : un joueur a passé une demi-heure à chercher comment inviter dans Town of Salem 2, avant de découvrir que la fonction n'existait pas [TS1]. Dans Buckshot Roulette, les codes de salon s'échangent dans un fil du forum de plus de 1 300 réponses. Ce fil explique comment vérifier qu'un code n'est pas périmé [BD7].
- **Rejoindre une partie déjà commencée** gèle le jeu dans Liar's Bar (fil de novembre 2026) [D1]. On ne trouve pas de salon ouvert, ou on attend 30 minutes en recherche rapide [S14, S15, D8].
- **Salons publics vides** : les jeux qui se jouent entre amis (Pummel Party, Bogos Binted, Tabletop Simulator) ont des salons publics fantômes. Ce reproche vient de joueurs solitaires et concerne peu Dubito, qui n'a pas de mise en relation publique (VISION) [T4, BB3].
- **Noms des hôtes invisibles** dans la liste des salons d'Among Us : on rejoint plusieurs fois le même salon sans le savoir *(ponctuel)* [AU7].

### B. Départs, hôte parti, AFK (fréquent : 62 avis, 11 jeux, et les mieux votés du multijoueur)

- **L'hôte part, tout s'arrête** : dans Liar's Bar, on perd sa partie et sa progression quand l'hôte, souvent en train de perdre, quitte [S1, S2, S3, S4, S5, S22]. Même plainte pour Buckshot Roulette, avec un hôte qui expulse les joueurs en tête [B7, BD2]. Les forums de Liar's Bar signalent encore en novembre 2026 des joueurs bloqués après le départ de l'hôte [D2] et des parties interrompues en pleine main [D3].
- **Réponse du studio de Liar's Bar** : « l'hôte peut expulser » le 8 octobre 2024 [N1]. Le 14 octobre, il annonce la migration d'hôte, qui demande une nouvelle infrastructure [N2]. Elle arrive le 27 novembre 2024 [N3, N4], et un correctif suit en décembre [N5].
- **Quitter quand on perd ou qu'on n'a pas le bon rôle** : Among Us (dans 7 avis, dès 2020) [AU1, AU2], Liar's Bar [S5, S6] et Buckshot Roulette [BD3, BD4]. Dans Liar's Bar, un fil demande s'il y a une raison de rester une fois mort [D4].
- **Punir le départ est débattu** : dans le fil Buckshot, une partie des joueurs veut un délai de pénalité. D'autres répondent que les plantages et les coupures réseau seraient punis à tort [BD3]. Dans Party Animals, une attente de 2 minutes pour avoir *annulé une recherche* figure parmi les avis les plus votés [PA1]. Dans Among Us, un joueur a été bloqué une demi-heure après un plantage [AU8].
- **Joueur bloqué, table figée** : dans Buckshot Roulette, quand c'est le tour d'un joueur parti ou bloqué, tout le monde attend [B8, B9, BD1, BD5]. Dans Liar's Bar, un bug empêche un joueur de prendre ses cartes, et la table attend [D6].
- **Pas de reconnexion** : un joueur éjecté ne peut plus revenir dans Pummel Party, où un robot prend sa place. Dans Jackbox, il revient comme simple spectateur. Dans Golf With Your Friends, les joueurs demandent explicitement à pouvoir revenir *(ponctuel, 3 jeux)* [PP5, J2, G2].
- **Exclure un joueur** : la demande revient dans Liar's Bar (insultes en vocal) et Exploding Kittens 2 (joueurs qui ne lancent pas) [S9, E8, E14]. Le pouvoir d'exclure de l'hôte est aussi critiqué quand il en abuse [BD2, AU9].

### C. Lisibilité (51 avis, 13 jeux)

- **Style avant lisibilité** : dans le deuxième acte d'Inscryption, le pixel art et une police minuscule sont jugés illisibles [I1, I2, I3]. Un joueur conseille de couper les effets d'écran pour lire [I6].
- **Interface diégétique trop lourde** : dans Town of Salem 2, l'interface est « énorme » sans réglage d'échelle. Des informations clés sont devenues des **objets du décor** difficiles à trouver [TS2]. Dans Exploding Kittens 2, tout est trop gros et rien ne se règle [E7]. Dans Golf With Your Friends, une refonte d'interface est jugée moins lisible et moins utile en spectateur [G1].
- **Lire hors de son tour** : dans Exploding Kittens 2, le texte des cartes de sa main n'est lisible que pendant son tour (avis et fil de 2026) [E6, ED1]. Dans Golf With Your Friends, le spectateur ne voit ni les coups ni le temps restant [G1]. Dans Liar's Bar, la caméra de spectateur cache les cartes communes [D5].
- **Se retrouver soi-même** : avec 7 joueurs, on perd son personnage dans Pummel Party. Les joueurs demandent un halo ou un repère au-dessus de la tête [PP1, PP3].
- **À l'inverse**, l'interface de Balatro est louée **même dans des avis négatifs** pour sa clarté, sa sobriété et ses animations vives [BA1, BA2].

### D. Contrôles et mauvais clics (65 avis, 13 jeux)

- **Action irréversible après un mauvais clic** : dans Buckshot Roulette, impossible de reposer un objet ou de renoncer au fusil après un mauvais clic [B5, B6]. Dans Among Us, une date de naissance validée par erreur bloque le compte [AU5]. Le gag le plus voté de Balatro décrit un ami qui a cliqué Défausser au lieu de Jouer [BA3].
- **Commandes qui déconnectent** : dans UNO, un clic droit quitte la partie [U7]. Dans Liar's Bar, la touche Entrée dans le chat déconnectait, avant un correctif d'octobre 2024 [N2].
- **Clavier AZERTY ignoré** et touches non modifiables : c'est fréquent dans les avis en français de Liar's Bar, Among Us, Pummel Party et Inscryption [S10, AU6, PP6, I2]. Dans UNO, les touches affichées ne correspondent pas aux réglages [U9].
- **Manipuler des cartes à la souris** : le maniement est jugé pénible dans Tabletop Simulator [T1, T2] et imprécis dans Card Shark [C3]. Dans Cheater's Table, une **fenêtre surgissante** pour choisir une carte dans une grosse pile fait perdre du temps [CT1].

### E. Rythme, attentes, animations (fréquent : 89 avis, 14 jeux)

- **Animations trop longues et non sautables** : dans Liar's Bar, une mise à jour de 2026 ajoute plusieurs minutes par manche [S8]. Dans Exploding Kittens 2, piocher ou passer son tour est lent [E5]. Dans Buckshot Roulette, on ne peut ni sauter ni accélérer les animations [B3, B4]. Dans Bogos Binted, afficher le résultat prend du temps [BB2].
- **Répliques qui interrompent le jeu** : dans Poker Night 2, la partie se met en pause quand un personnage parle, même hors de la main, et les dialogues ne se sautent pas [P1, P2, P4].
- **Retour au salon entre deux manches** : dans Liar's Bar, il faut revenir au salon, se remettre « prêt » et recharger la carte après chaque main [S7]. Les joueurs demandent un vote pour rejouer tout de suite [S3].
- **Attente des éliminés** : dans Party Animals, les joueurs mis hors jeu tôt regardent les autres finir [PA3]. Le même ressenti alimente les départs (catégorie B).
- **Chrono** : il est jugé trop serré pour vérifier son geste dans Card Shark [C4]. Dans UNO, il ne se règle pas, et deux tours manqués à cause d'un bug de souris valent une exclusion [U4]. Dans Exploding Kittens 2, la fenêtre de réaction ne dure qu'environ une seconde quand on est ciblé [E11]. Le temps écoulé y déclenche aussi un coup automatique, que des joueurs exploitent [E9].

### F. Tutoriel et règles (53 avis, 12 jeux)

- **Impossible de revoir une règle** : dans Card Shark, une explication manquée l'est pour de bon [C1, C2, C5].
- **Jargon des habitués et absence d'aide** : dans Town of Salem 2, les débutants sont exclus ou signalés parce qu'ils ne connaissent pas les abréviations [TS3, TS4, TS6]. Dans Liar's Bar, les modes moins connus ne sont pas expliqués [S6], et un avis de décembre 2024 juge les infobulles absurdes [S19].
- **Nouvelles mécaniques sans progression** : c'est le deuxième acte d'Inscryption [I4]. Dans Balatro, la traduction française d'un effet de carte est jugée trompeuse *(anecdote)* [BA5].
- **À l'inverse**, un tutoriel qui guide dès la première partie est cité comme qualité d'Exploding Kittens 2 [E12].

### G. Menus et options (47 avis, 15 jeux)

Peu de plaintes isolées : l'option manquante revient plutôt dans les autres catégories (sauter, chrono, touches, échelle d'interface). On note deux autres cas : dans UNO, la langue bascule seule en polonais, sans moyen évident de revenir (fil de 10 réponses en 2026) [U8]. Dans Town of Salem 2, il faut décorer une « maison » obligatoire avant la première partie [TS5].

### H. Caméra et nausée (rare : 10 avis)

Les avis citent des bugs de caméra (Liar's Bar) [S18] et une caméra de golf qui ne recule pas, mais **aucune nausée** dans les jeux assis. Le seul point de conception est celui de Poker Night 2 : la caméra se braque sur le personnage qui parle et **empêche d'observer les autres joueurs** pour lire leur jeu [P3].

### I. Sons, voix et musique (101 avis, dont une majorité sur les voix IA de Liar's Bar)

- **Répliques répétées** : dans Poker Night 2, au bout de 20 minutes on a entendu chaque phrase des milliers de fois [P2, P5]. Dans Liar's Bar, une nouvelle voix est mal mixée et plus forte que les autres [S8, S13].
- **Musique en boucle courte** : Balatro, Golf With Your Friends, Exploding Kittens 2, et le lanceur de Party Animals [BA4, G3, E5, PA4].
- **Silence** : dans Pummel Party, l'absence de sons de retour rend le jeu « sans vie » [PP4].

### J. Répétition de la mise en scène (56 avis)

Le sujet principal est le contenu (Balatro, Buckshot Roulette), qui sort du cadre de cette étude. Côté mise en scène : dans Buckshot Roulette, les joueurs disent regarder « toujours les mêmes 5 animations » [B6]. Dans Poker Night 2, les dialogues tournent en boucle [P5].

### K. Accessibilité et langue (20 avis, plus des fils épinglés)

- **Daltonisme** : dans Among Us, l'avis négatif le plus voté de notre échantillon (6 163 votes) demande des motifs en plus des couleurs [AU3, AU4]. Pummel Party et Buckshot Roulette (fil épinglé de 53 réponses) reçoivent la même demande [PP2, B1, BD6].
- **Photosensibilité** : un joueur de Buckshot Roulette regrette l'absence d'avertissement *(anecdote)* [B2].
- **Chrono et handicap** : le joueur aidant d'UNO [U6] et la demande de désactiver les chronos dans Exploding Kittens 2 [E10] vont dans le même sens. Dans UNO, le développeur répond que le problème est « connu et en discussion ».
- **Langue** : on reproche l'absence de français (Liar's Bar, Jackbox 11) [S11, S12, J1] et de communauté francophone (Town of Salem 2) [TS6].

## 5. Ce que les joueurs aiment (à préserver)

Sources : environ 320 avis positifs (les 20 plus utiles par jeu) et les éloges présents dans les avis négatifs.

1. **Se disputer et s'accuser entre amis** : c'est le cœur des avis positifs d'Among Us, de Pummel Party et de Golf With Your Friends, souvent sur le ton « j'ai perdu des amis, 10/10 » [AU10]. Pour Cheater's Table, le jeu devient vraiment bon quand tout le monde ment [CT3]. Le revers revient souvent : « sans amis, pas de jeu » [T5].
2. **Des règles comprises en quelques secondes**, et un tutoriel qui guide la première partie (Exploding Kittens 2, Among Us) [E12].
3. **Des moments de tension qui fabriquent des histoires** : la moitié des positifs les plus votés de Buckshot Roulette racontent une séquence (menottes, bière, coup de feu). Un joueur aimerait ne pas oublier ce que la loupe lui a montré, ce qui plaide pour un aide-mémoire visuel [B13].
4. **Des personnages qui réagissent** : un cochon tourne la tête, paniqué, devant le barillet [S20]. Les joueurs demandent des émotes et des expressions faciales (l'un des avis positifs les plus votés de Liar's Bar) [S21]. Les narrateurs « ont du caractère » dans Jackbox [J3].
5. **Une interface vive et sobre** : Balatro est le modèle cité, même par ses détracteurs [BA1, BA2].
6. **Des parties courtes**, qui s'enchaînent (Golf With Your Friends) [G4].
7. **Une ambiance et un maître de jeu** (Inscryption, même dans les avis négatifs) [I5].

## 6. Conséquences pour Dubito

1. **Garder la revanche dans le même salon, en un clic**, et le vérifier en test à 2 et à 6 joueurs. L'invité voit qui est prêt, et personne ne se reconnecte. C'est déjà D-63 et UX §5 ; les plaintes montrent que c'est décisif pour l'enchaînement des parties. Sources : [E1, E2, E3, E13, CT2, S3, S7].
2. **Départ de l'hôte : le rendre rare, explicite et compris.** Le bouton Quitter de l'hôte doit dire que la partie s'arrête pour tous, avec une confirmation. Les invités reçoivent un message clair : « L'hôte a quitté. Partie terminée ». Il faut aussi suivre en playtest la fréquence de ces départs. Liar's Bar n'a tenu qu'en ajoutant la migration d'hôte. **À arbitrer : RULES §7 et VISION (migration d'hôte hors V1).** Sources : [S1, S2, S4, S22, N2, N3, D2].
3. **Préserver le « personne n'est éliminé »** : c'est la meilleure réponse aux départs de perdants. Le montrer dans la page magasin et dans l'écran de Règles. Sources : [AU1, AU2, BD3, BD4, D4, PA3].
4. **Garder le chrono et le tour sauté sans coup automatique**, ce qui confirme D-07 et D-08 face à des tables figées et des coups automatiques exploités. **Ajouter un réglage d'hôte « chrono long » (par exemple 180 s), ou « sans exclusion pour inactivité »**, pour les tables d'amis plus lentes. **À arbitrer : D-29 et RULES §5.** Sources : [B8, B9, BD1, D6, E9, U4, U6, E10].
5. **Aucune action définitive sur un seul geste.** Jouer et Défausser restent éloignés et de formes différentes. La Défausse garde sa confirmation (UX §4) et Douter son maintien. Quitter n'est jamais lié au clic droit (qui sert au regard), à Entrée ou à Suppr en build joueur. Sources : [BA3, B5, B6, U7, N2, AU5].
6. **Ce qui ne joue pas son tour doit pouvoir lire.** Hors de son tour, il faut voir le tas, l'annonce, le chrono de l'actif et le nombre de cartes de chacun (UX §1). Tab (récapitulatif) doit marcher à tout moment, y compris pendant la révélation. Sources : [E6, G1, D5].
7. **Règles consultables pendant la partie** (Échap → Règles, sans pause du chrono partagé), et pas seulement au menu et au salon. **À arbitrer : D-28 et UX §6.** Sources : [C1, C2, TS3, TS4, S6].
8. **Animations courtes et jamais bloquantes.** Hors révélation, chaque transition dure moins d'une seconde. La révélation (environ 3 s, UX §5) se raccourcit avec l'option « réduction des animations ». Aucune réplique ne met le jeu en pause. Sources : [S8, E5, B3, B4, P1, P2, BB2].
9. **Pendant la révélation, ne pas confisquer le regard.** Un léger zoom suffit, et chaque joueur doit garder la possibilité de regarder les visages, car le bluff se lit aussi là. **À arbitrer : UX §5 (« léger zoom caméra »).** Source : [P3].
10. **Sons sobres et variés, sans voix répétées** : 3 ou 4 variantes par son, mixage homogène, pas de musique en boucle courte. Un volume par catégorie (effets, interface) aide. Cela confirme D-13 et UX §7. Sources : [P2, P5, S13, BA4, G3, PA4, PP4].
11. **Ne jamais coder un joueur par la seule couleur.** Le nom Steam et un **symbole ou motif par siège** accompagnent la couleur, et sa propre place reste toujours reconnaissable. Cela précise UX §8 et D-99. Sources : [AU3, AU4, PP1, PP2, PP3, B1, BD6].
12. **Rejoindre en deux gestes** : Steam seul, sans compte tiers, avec invitation et code du salon (D-66). Un code invalide ou périmé reçoit un message précis. Le refus quand la partie a commencé est expliqué (`RULES §7`), et le nom de l'hôte s'affiche avant de rejoindre. Cela renforce [l'audit des menus](2026-12-03-DOUTE-ET-MENUS.md). Sources : [U1, U2, U3, E4, TS1, TS5, BD7, D1, AU7].
13. **AZERTY et français dès le premier lancement** : raccourcis par position physique (Input System), libellés de touches selon la disposition du clavier, et texte d'interface entièrement en français (VISION). Sources : [S10, AU6, PP6, I2, U9, S11, S12, J1].
14. **Lisibilité avant décor et échelle d'interface réglable** : les informations du jeu ne doivent pas devenir des objets du décor difficiles à trouver. Prévoir une option « taille de l'interface » et un test à 1280×720. **À arbitrer : UX §6 (Options) et D-133.** Sources : [TS2, E7, I1, I2, I3, I6, G1].
15. **Garder la main groupée sans fenêtre surgissante** : choisir une carte dans une grosse main se fait d'un clic, sur place. Cela confirme D-141 et D-150. Avant toute production, ajouter **« retirer un joueur du salon » (hôte, avant le lancement seulement)**. **À arbitrer : UX §6 (salon).** Sources : [CT1, T1, S9, E8, E14, BD2].

À préserver côté technique : la confidentialité des mains côté hôte (`RULES §9`, D-62). La triche qui laisse voir les cartes est le premier grief de Liar's Bar [S16, S17].

## 7. Limites

- Les avis « les plus utiles » sur-représentent les plaintes anciennes et virales. Les fils de discussion, plus récents (novembre et décembre 2026), corrigent en partie ce biais.
- Le comptage par mots-clés surestime certaines catégories et en sous-estime d'autres (paraphrases). Il faut le prendre comme un ordre de grandeur.
- La recherche interne des forums Steam a été limitée par Steam (HTTP 429) : nous n'avons lu que des sujets récents et quelques fils choisis.

## 8. Sources

Les avis sont désignés par leur lien Steam, l'identifiant de profil étant celui de l'URL publique (aucun pseudo n'est reproduit). Les dates sont celles affichées par Steam ; une date sans année est en 2026. Collecte du 3 au 4 décembre 2026.

**Liar's Bar (3097560)**
- [S1] 6 oct. 2024 : https://steamcommunity.com/profiles/76561198072278861/recommended/3097560/
- [S2] 12 oct. 2024 : https://steamcommunity.com/profiles/76561198007697652/recommended/3097560/
- [S3] 6 oct. 2024 : https://steamcommunity.com/profiles/76561198409946019/recommended/3097560/
- [S4] 22 oct. 2024 : https://steamcommunity.com/profiles/76561199748601640/recommended/3097560/
- [S5] 16 nov. 2024 : https://steamcommunity.com/profiles/76561198979363076/recommended/3097560/
- [S6] 31 mars 2026 : https://steamcommunity.com/profiles/76561198141711912/recommended/3097560/
- [S7] 10 sept. 2026 : https://steamcommunity.com/profiles/76561198156413111/recommended/3097560/
- [S8] 2 juil. 2026 : https://steamcommunity.com/profiles/76561198042784704/recommended/3097560/
- [S9] 10 juil. 2026 : https://steamcommunity.com/profiles/76561197963813187/recommended/3097560/
- [S10] 12 févr. 2025 : https://steamcommunity.com/profiles/76561198325500254/recommended/3097560/
- [S11] 24 oct. 2025 : https://steamcommunity.com/profiles/76561198198239726/recommended/3097560/
- [S12] 10 oct. 2025 : https://steamcommunity.com/profiles/76561199531449671/recommended/3097560/
- [S13] 27 nov. 2024 : https://steamcommunity.com/profiles/76561198004812637/recommended/3097560/
- [S14] 15 avr. 2026 : https://steamcommunity.com/profiles/76561198034037914/recommended/3097560/
- [S15] 6 nov. 2024 : https://steamcommunity.com/profiles/76561199136931219/recommended/3097560/
- [S16] 3 nov. 2024 : https://steamcommunity.com/profiles/76561198008089686/recommended/3097560/
- [S17] 29 nov. 2024 : https://steamcommunity.com/profiles/76561197999021875/recommended/3097560/
- [S18] 4 nov. 2026 : https://steamcommunity.com/profiles/76561198075043184/recommended/3097560/
- [S19] 3 déc. 2024 : https://steamcommunity.com/profiles/76561198190910899/recommended/3097560/
- [S20] positif, 2 oct. 2024 : https://steamcommunity.com/profiles/76561198332803784/recommended/3097560/
- [S21] positif, 13 oct. 2024 : https://steamcommunity.com/profiles/76561198242553656/recommended/3097560/
- [S22] positif, 6 oct. 2024 : https://steamcommunity.com/profiles/76561197963773630/recommended/3097560/
- [D1] 28 nov. 2026 : https://steamcommunity.com/app/3097560/discussions/0/565926583457627653/
- [D2] 22 nov. 2026 : https://steamcommunity.com/app/3097560/discussions/0/565925967576581688/
- [D3] 18 nov. 2026 : https://steamcommunity.com/app/3097560/discussions/0/565925680440779099/
- [D4] 2 déc. 2026 : https://steamcommunity.com/app/3097560/discussions/0/565926948898991911/
- [D5] 2 déc. 2026 : https://steamcommunity.com/app/3097560/discussions/0/565926948898979160/
- [D6] 10 oct. 2026 : https://steamcommunity.com/app/3097560/discussions/0/588440114694312318/
- [D8] 16 oct. 2024 : https://steamcommunity.com/app/3097560/discussions/0/4703538708010572105/
- [N1] annonce du 8 oct. 2024 (expulsion par l'hôte, ordre du tour après un départ) : https://store.steampowered.com/news/app/3097560/view/6350729003513608609
- [N2] correctif du 4 oct. 2024 (Entrée dans le chat qui déconnectait) : https://store.steampowered.com/news/app/3097560/view/6350729003498673733 ; annonce du 14 oct. 2024 (migration d'hôte en préparation) : https://store.steampowered.com/news/app/3097560/view/6211118320238601260
- [N3] annonce du 24 nov. 2024 : https://store.steampowered.com/news/app/3097560/view/1783872412081112
- [N4] mise à jour du 27 nov. 2024 (migration d'hôte) : https://store.steampowered.com/news/app/3097560/view/1784506358984405
- [N5] correctif 0.92 du 27 déc. 2024 : https://store.steampowered.com/news/app/3097560/view/1786573930874607

**Buckshot Roulette (2835570)**
- [B1] 22 avr. 2024 : https://steamcommunity.com/profiles/76561198107211315/recommended/2835570/
- [B2] 4 juil. 2026 : https://steamcommunity.com/profiles/76561199882569154/recommended/2835570/
- [B3] 29 mars 2026 : https://steamcommunity.com/profiles/76561198081001868/recommended/2835570/
- [B4] 1er déc. 2024 : https://steamcommunity.com/profiles/76561198047701434/recommended/2835570/
- [B5] 20 juin 2024 : https://steamcommunity.com/profiles/76561198818892117/recommended/2835570/
- [B6] 23 nov. 2025 : https://steamcommunity.com/profiles/76561198048889763/recommended/2835570/
- [B7] 21 janv. 2025 : https://steamcommunity.com/profiles/76561198170023074/recommended/2835570/
- [B8] 22 févr. 2025 : https://steamcommunity.com/profiles/76561198319058202/recommended/2835570/
- [B9] 24 janv. 2026 : https://steamcommunity.com/profiles/76561198003592752/recommended/2835570/
- [B13] positif, 24 sept. 2024 : https://steamcommunity.com/profiles/76561198421768021/recommended/2835570/
- [BD1] 31 oct. 2024 : https://steamcommunity.com/app/2835570/discussions/0/4631482382562728608/
- [BD2] 27 déc. 2024 : https://steamcommunity.com/app/2835570/discussions/0/604143740583424046/
- [BD3] 12 déc. 2024 : https://steamcommunity.com/app/2835570/discussions/0/575994826399440017/
- [BD4] 24 nov. 2026 : https://steamcommunity.com/app/2835570/discussions/0/572681634382368630/
- [BD5] 22 nov. 2026 : https://steamcommunity.com/app/2835570/discussions/0/572681364776825217/
- [BD6] 6 avr. 2024 : https://steamcommunity.com/app/2835570/discussions/0/4356744017099278611/
- [BD7] 28 oct. 2024 : https://steamcommunity.com/app/2835570/discussions/0/4693406471885590151/

**Inscryption (1092790)**
- [I1] 7 déc. 2022 : https://steamcommunity.com/profiles/76561197978092021/recommended/1092790/
- [I2] 27 déc. 2023 : https://steamcommunity.com/profiles/76561198022219963/recommended/1092790/
- [I3] 8 avr. 2024 : https://steamcommunity.com/profiles/76561197986981778/recommended/1092790/
- [I4] 31 déc. 2021 : https://steamcommunity.com/profiles/76561198124951750/recommended/1092790/
- [I5] 27 oct. 2021 : https://steamcommunity.com/profiles/76561198022412208/recommended/1092790/
- [I6] 21 oct. 2021 : https://steamcommunity.com/profiles/76561198023570401/recommended/1092790/

**Balatro (2379780)**
- [BA1] 1er nov. 2024 : https://steamcommunity.com/profiles/76561198090028521/recommended/2379780/
- [BA2] 22 mars 2024 : https://steamcommunity.com/profiles/76561198144084564/recommended/2379780/
- [BA3] positif, 25 févr. 2024 : https://steamcommunity.com/profiles/76561198312961375/recommended/2379780/
- [BA4] 3 janv. 2025 : https://steamcommunity.com/profiles/76561198131518758/recommended/2379780/
- [BA5] 4 avr. 2025 : https://steamcommunity.com/profiles/76561198190681029/recommended/2379780/

**Tabletop Simulator (286160)**
- [T1] 27 mars 2021 : https://steamcommunity.com/profiles/76561198329446215/recommended/286160/
- [T2] 19 janv. 2017 : https://steamcommunity.com/profiles/76561198052562356/recommended/286160/
- [T4] 30 déc. 2022 : https://steamcommunity.com/profiles/76561198034317978/recommended/286160/
- [T5] positif, 8 nov. 2024 : https://steamcommunity.com/profiles/76561198079789902/recommended/286160/

**Card Shark (1371720)**
- [C1] 8 juil. 2022 : https://steamcommunity.com/profiles/76561198330478114/recommended/1371720/
- [C2] 25 févr. 2025 : https://steamcommunity.com/profiles/76561197993789273/recommended/1371720/
- [C3] 17 nov. 2025 : https://steamcommunity.com/profiles/76561197997448739/recommended/1371720/
- [C4] 20 févr. 2024 : https://steamcommunity.com/profiles/76561198120511098/recommended/1371720/
- [C5] 14 janv. 2024 : https://steamcommunity.com/profiles/76561198043282300/recommended/1371720/

**Poker Night 2 (234710)**
- [P1] 12 sept. 2016 : https://steamcommunity.com/profiles/76561198010233134/recommended/234710/
- [P2] 4 févr. 2015 : https://steamcommunity.com/profiles/76561198120137445/recommended/234710/
- [P3] 2 août 2017 : https://steamcommunity.com/profiles/76561198027999486/recommended/234710/
- [P4] 12 avr. 2014 : https://steamcommunity.com/profiles/76561197967842825/recommended/234710/
- [P5] 2 avr. 2017 : https://steamcommunity.com/profiles/76561198121959730/recommended/234710/

**Pummel Party (880940)**
- [PP1] 27 déc. 2020 : https://steamcommunity.com/profiles/76561198027990771/recommended/880940/
- [PP2] 3 avr. 2022 : https://steamcommunity.com/profiles/76561198124103539/recommended/880940/
- [PP3] 1er janv. 2021 : https://steamcommunity.com/profiles/76561197977123514/recommended/880940/
- [PP4] 5 oct. 2018 : https://steamcommunity.com/profiles/76561198007010450/recommended/880940/
- [PP5] 24 déc. 2018 : https://steamcommunity.com/profiles/76561198024980315/recommended/880940/
- [PP6] 2 févr. 2023 : https://steamcommunity.com/profiles/76561198066471837/recommended/880940/

**Among Us (945360)**
- [AU1] 30 avr. 2020 : https://steamcommunity.com/profiles/76561198001610801/recommended/945360/
- [AU2] 8 oct. 2020 : https://steamcommunity.com/profiles/76561198098605542/recommended/945360/
- [AU3] 17 sept. 2020 : https://steamcommunity.com/profiles/76561198003848899/recommended/945360/
- [AU4] 13 oct. 2020 : https://steamcommunity.com/profiles/76561198198134313/recommended/945360/
- [AU5] 10 janv. 2022 : https://steamcommunity.com/profiles/76561198065318151/recommended/945360/
- [AU6] 21 nov. 2020 : https://steamcommunity.com/profiles/76561198066876717/recommended/945360/
- [AU7] 20 juil. 2026 : https://steamcommunity.com/profiles/76561198418556978/recommended/945360/
- [AU8] 24 nov. 2026 : https://steamcommunity.com/app/945360/discussions/0/568178038214272651/
- [AU9] 21 juin 2026 : https://steamcommunity.com/app/945360/discussions/0/564786150742510978/
- [AU10] positif, 31 janv. 2020 : https://steamcommunity.com/profiles/76561197999099895/recommended/945360/

**The Jackbox Party Pack 11 (3364070)**
- [J1] 23 mai 2026 : https://steamcommunity.com/profiles/76561199637265435/recommended/3364070/
- [J2] 28 déc. 2025 : https://steamcommunity.com/profiles/76561198045821491/recommended/3364070/
- [J3] positif, 19 nov. 2025 : https://steamcommunity.com/profiles/76561199096001059/recommended/3364070/

**Golf With Your Friends (431240)**
- [G1] 28 mars 2020 : https://steamcommunity.com/profiles/76561197970288182/recommended/431240/
- [G2] 15 août 2021 : https://steamcommunity.com/profiles/76561198441375397/recommended/431240/
- [G3] 15 nov. 2024 : https://steamcommunity.com/profiles/76561198042406453/recommended/431240/
- [G4] positif, 15 juin 2017 : https://steamcommunity.com/profiles/76561198089818695/recommended/431240/

**UNO (470220)**
- [U1] 2 févr. 2023 : https://steamcommunity.com/profiles/76561198023962306/recommended/470220/
- [U2] 12 juin 2018 : https://steamcommunity.com/profiles/76561198045660628/recommended/470220/
- [U3] 20 mai 2023 : https://steamcommunity.com/profiles/76561198133761129/recommended/470220/
- [U4] 3 avr. 2020 : https://steamcommunity.com/profiles/76561198080979300/recommended/470220/
- [U6] 2 oct. 2026 : https://steamcommunity.com/app/470220/discussions/0/581684105333184036/
- [U7] 4 sept. 2026 : https://steamcommunity.com/app/470220/discussions/0/581681298840734263/
- [U8] 2 avr. 2026 : https://steamcommunity.com/app/470220/discussions/0/802343728582909748/
- [U9] 13 nov. 2026 : https://steamcommunity.com/app/470220/discussions/0/738187822665761757/

**Exploding Kittens 2 (2999030)**
- [E1] 4 janv. 2026 : https://steamcommunity.com/profiles/76561198007605768/recommended/2999030/
- [E2] 21 févr. 2026 : https://steamcommunity.com/profiles/76561198135854399/recommended/2999030/
- [E3] 22 oct. 2026 : https://steamcommunity.com/profiles/76561198353284181/recommended/2999030/
- [E4] 8 mai 2025 : https://steamcommunity.com/profiles/76561198001136364/recommended/2999030/
- [E5] 12 août 2024 : https://steamcommunity.com/profiles/76561198139668599/recommended/2999030/
- [E6] 7 sept. 2025 : https://steamcommunity.com/profiles/76561198174960754/recommended/2999030/
- [ED1] 15 sept. 2026 : https://steamcommunity.com/app/2999030/discussions/0/563668168527054967/
- [E7] 28 janv. 2026 : https://steamcommunity.com/profiles/76561198144478064/recommended/2999030/
- [E8] 22 juin 2026 : https://steamcommunity.com/profiles/76561199049742609/recommended/2999030/
- [E9] 10 janv. 2025 : https://steamcommunity.com/app/2999030/discussions/0/597389486013332747/
- [E10] 5 janv. 2026 : https://steamcommunity.com/app/2999030/discussions/0/682990478470271536/
- [E11] 13 juin 2026 : https://steamcommunity.com/app/2999030/discussions/0/563659628006630392/
- [E12] positif, 29 sept. 2024 : https://steamcommunity.com/profiles/76561198109323439/recommended/2999030/
- [E13] 23 avr. 2026 : https://steamcommunity.com/app/2999030/discussions/0/798967931812807794/
- [E14] 7 août 2025 : https://steamcommunity.com/app/2999030/discussions/0/596282483724624048/

**Bogos Binted? (3588490)**
- [BB2] 10 mai 2026 : https://steamcommunity.com/profiles/76561198025863592/recommended/3588490/
- [BB3] 21 août 2026 : https://steamcommunity.com/profiles/76561198002600670/recommended/3588490/

**Cheater's Table (3951810)**
- [CT1] 15 nov. 2026 : https://steamcommunity.com/app/3951810/discussions/0/570428931264583928/
- [CT2] 2 juin 2026 : https://steamcommunity.com/app/3951810/discussions/0/569288155748896604/
- [CT3] positif, 17 sept. 2026 : https://steamcommunity.com/profiles/76561199081495861/recommended/3951810/

**Town of Salem 2 (2140510)**
- [TS1] 27 mai 2023 : https://steamcommunity.com/profiles/76561198048471814/recommended/2140510/
- [TS2] 26 mai 2023 : https://steamcommunity.com/profiles/76561198193593535/recommended/2140510/
- [TS3] 28 janv. 2025 : https://steamcommunity.com/profiles/76561198042789560/recommended/2140510/
- [TS4] 12 sept. 2024 : https://steamcommunity.com/profiles/76561199169711187/recommended/2140510/
- [TS5] 26 mars 2025 : https://steamcommunity.com/profiles/76561197962427796/recommended/2140510/
- [TS6] 25 sept. 2025 : https://steamcommunity.com/profiles/76561199228977810/recommended/2140510/

**Party Animals (1260320)**
- [PA1] 11 oct. 2023 : https://steamcommunity.com/profiles/76561198315001718/recommended/1260320/
- [PA3] 26 févr. 2026 : https://steamcommunity.com/profiles/76561198033218994/recommended/1260320/
- [PA4] 30 juil. 2024 : https://steamcommunity.com/profiles/76561198107752338/recommended/1260320/

**Pages d'avis et outils**
- Pages d'avis négatifs : `https://steamcommunity.com/app/<appid>/negativereviews/?browsefilter=toprated&filterLanguage=english` (et `french`), consultées le 3 et le 4 déc. 2026.
- API des actualités Steam (notes de version Liar's Bar) : `https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3097560`, consultée le 4 déc. 2026.
