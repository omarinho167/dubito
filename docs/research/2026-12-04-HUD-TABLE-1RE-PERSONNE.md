# HUD d'un jeu de table en 1re personne assise

Recherche du **4 décembre 2026** (étude D-152 à D-154). Question : pour un joueur assis à la table ronde de Dubito, quelle information doit vivre dans la scène, au-dessus des juges, dans le pupitre fixe ou nulle part ?
Et comment lire d'un coup d'œil qui joue, ce qui a été annoncé et par qui, le chrono et les comptes publics, même quand l'actif est hors champ, sans cacher les visages ?

Cette recherche complète, sans les refaire, [INTERFACE-PRINCIPES](2026-11-28-INTERFACE-PRINCIPES.md), [UX-ZONES-ECRAN](2026-12-01-UX-ZONES-ECRAN.md), [UX-ECRAN-PARTIE](2026-12-01-UX-ECRAN-PARTIE.md), [UX-REGLES-GENERALES](2026-12-01-UX-REGLES-GENERALES.md), [REFONTE-CONCEPTUELLE-UX](2026-12-03-REFONTE-CONCEPTUELLE-UX.md) et l'[étude Liar's Bar](2026-11-28-ETUDE-LIARS-BAR.md). Base de départ : D-140, D-147, D-149 à D-151 et les vues B ([dernier doute](../review/2026-12-03-dernier-doute/B.png), [tour normal](../review/2026-12-03-tour-normal-b/2-choisies.png), [maintien du doute](../../art/style/ui/da7/05-doute-maintien.png)). Les numéros [S1]… renvoient à la liste des sources en fin de fichier.

## Ce qu'on retient

1. **Aucune famille d'interface n'est la meilleure partout.** Les études mesurées concluent qu'il faut choisir la forme *information par information* ; la préférence des joueurs ne suit pas toujours leur performance [S2][S3][S4].
2. **Les débutants veulent l'information devant eux, les habitués acceptent mieux le diégétique** [S4][S8]. Dubito se joue entre amis, souvent nouveaux venus : le pupitre fixe (D-147/D-149) est le bon socle, la scène sert de redondance et d'ambiance.
3. **Le diégétique pur échoue quand l'objet devient trop petit ou trop loin** : une jauge dans le décor, une étiquette sur un objet lointain ou une police stylisée deviennent illisibles [S4][S5][S21][S26].
4. **La vision périphérique ne lit pas le texte.** Elle perçoit le mouvement et les variations de luminosité. Pour « c'est à qui », il faut un signal lumineux ou animé sur le siège, doublé d'un texte au pupitre [S9][S10].
5. **L'actif hors champ est la norme, pas une exception.** D'après le calcul du §3, à 5 et 6 joueurs, les deux voisins sont hors du champ au regard neutre avec la caméra actuelle. Or le voisin de gauche est celui dont on juge l'annonce. C'est le principal **point à arbitrer** de cette étude [S17].
6. **Ne jamais tourner la caméra à la place du joueur**, sauf pendant la révélation. Deux avis négatifs se plaignent d'une caméra imposée qui empêche de regarder les autres joueurs [S25][S27]. Les guides d'accessibilité demandent de pouvoir désactiver les mouvements automatiques [S12].
7. **Un indicateur de bord n'apparaît que si la cible est hors champ** et disparaît dès qu'elle revient [S11]. Une information temporaire essentielle doit aussi apparaître près du regard, donc au pupitre [S10].
8. **Lisibilité** : Valve exige au moins 9 px de hauteur de caractère à 1280×800 et recommande 12 px, avec une taille de texte réglable [S13]. Dubito vise déjà 24 px en 1080p ([INTERFACE-PRINCIPES §2](2026-11-28-INTERFACE-PRINCIPES.md)), soit 16 px en 720p : c'est au-dessus du seuil.
9. **Champ de vision** : prévoir un réglage du FOV [S12][S14]. Dans Unity, le FOV est **vertical** : un écran 16:10 voit moins large qu'un 16:9 [S17]. Le décalage d'objectif permet de recadrer la table au-dessus du pupitre sans incliner la caméra [S18].
10. **Les avis Steam sur les jeux de table en 1re personne parlent peu de HUD.** Ils citent surtout la caméra imposée, l'impossibilité de voir les cartes ou les mains des autres, le texte minuscule et les boutons qui changent sous le curseur [S25]–[S31]. Les 160 avis négatifs les plus utiles de Liar's Bar ne contiennent aucune plainte d'interface : ils parlent de tricheurs, de bugs et d'hôtes qui quittent la partie [S25]. C'est un indice faible, pas une preuve que l'interface suffit.

## Constats sourcés

### 1. Diégétique, spatial, méta, fixe : définitions et preuves

- **Définitions.** On distingue quatre familles d'interface [S1][S5] :
  - **diégétique** : dans le monde et connu du personnage, comme la montre de Metro 2033 ;
  - **spatial** : dans le monde 3D mais inconnu du personnage, comme une étiquette ou un tracé au sol ;
  - **méta** : sur l'écran mais dans la fiction, comme le sang sur l'écran ;
  - **non diégétique** : hors du monde, comme une barre de vie.

  Stonehouse réserve le non diégétique aux cas où les autres formes nuiraient à la cohérence ou à la lisibilité [S1]. Toptal signale qu'une jauge diégétique devient vite trop petite pour être lue et que les étiquettes spatiales aident à s'orienter sans casser l'immersion [S5].
- **Preuve mesurée (FPS, experts).** Peacocke et al. 2018 ont mené 4 expériences avec 20 à 24 participants [S2] :
  - l'affichage le plus efficace dépend de l'information : le nombre dans le monde l'emporte pour les munitions, le nombre fixe en haut de l'écran pour la santé ;
  - les nombres servent les seuils précis ;
  - le sang à l'écran gêne ;
  - les joueurs préfèrent parfois l'affichage le moins efficace : la barre de vie était préférée alors qu'elle donnait de moins bons résultats.

  Les auteurs refusent la règle « diégétique dès que possible ».
- **Préférences qualitatives.** Jørgensen a mené 22 études de joueurs sur 4 jeux PC [S3]. La plupart acceptent une surcouche si elle est claire et adaptée au genre : l'interface ne ruine pas l'immersion par sa seule présence.
- **Novices contre habitués.** Jiang, Rooney et Lee 2025 ont testé des prototypes VR avec 15 participants [S4] :
  - les 8 novices ont tous préféré l'affichage fixe ;
  - les habitués penchaient vers le diégétique ;
  - les étiquettes attachées à des objets lointains devenaient trop petites ;
  - un panneau fixe au centre gênait la vue ; les participants ont suggéré de le décaler légèrement du centre.

  Le petit effectif en fait un indice, pas une preuve.
- **Analyse de praticien.** Indieklem 2025 conseille de garder un affichage classique en secours de toute interface diégétique, de compléter les signaux dans le monde par une étiquette ou une icône et de tester avec des joueurs [S6]. C'est une opinion argumentée.
- **Dead Space**, la référence du diégétique, présenté par Ignacio à la GDC 2013 [S7][S8] :
  - santé dans le dos du personnage, munitions sur l'arme, inventaire en hologramme ;
  - but : supprimer la barrière entre le joueur et le jeu.

  Il n'affiche que 3 ou 4 informations à la fois ; Indieklem recommande de rester à ce niveau [S6]. C'est un jeu d'action à la 3e personne avec un seul personnage à suivre, pas une table de 6 joueurs.
- **Inscryption** remplace l'interface par la table elle-même : bougie, cartes et outils posés devant le joueur. Ces objets imitent des objets réels pour que le joueur s'appuie sur ce qu'il connaît déjà [S20]. Mullins dit pourtant avoir passé beaucoup de temps à s'inquiéter de la lisibilité des cartes et avoir réduit leur texte au nom [S21]. Les avis négatifs FR et EN reprochent aux actes suivants une lisibilité sacrifiée au style ; un avis parle d'une police de 3 pixels de haut [S26]. Un duel à un seul adversaire supporte un affichage tout objet ; une table de 6, avec des annonces à attribuer, beaucoup moins.

**Preuve ou opinion** : la règle « choisir par information » et la préférence des novices pour l'affichage fixe s'appuient sur plusieurs sources indépendantes [S2][S3][S4]. Le reste est de l'analyse ou un cas isolé.

### 2. Lire d'un coup d'œil qui joue, l'annonce et le chrono

- **Vision périphérique** (Tilford, Game Developer, 2016) [S9] :
  - elle ne lit pas une chaîne de caractères ;
  - elle détecte bien le mouvement, les clignements brefs et les écarts de luminosité ;
  - elle confond les éléments voisins qui se ressemblent ;
  - un signal périphérique doit être grand, contrasté, isolé et appris d'abord en le regardant directement.
- **Information temporaire essentielle** : la placer près du regard. Les bords conviennent aux éléments permanents, car le joueur apprend où regarder [S10].
- **Board Game Arena**, quand un joueur devient actif [S15] :
  - l'icône de son panneau devient un sablier ;
  - son temps de réflexion démarre ;
  - un son « c'est ton tour » joue seulement s'il n'était pas déjà actif ;
  - la barre d'état nomme l'actif, avec un texte dédié pour celui qui doit jouer.

  La même information passe donc par trois canaux : icône, son et texte.
- **Nombres pour les seuils** : la santé est mieux gérée avec un nombre qu'avec une barre [S2]. Le chrono de Dubito (`RULES §5`) est un seuil de ce type : afficher des secondes, pas seulement un anneau.
- **Liar's Bar.** L'étude précédente a relevé un indicateur du prochain tour manquant, signalé comme perfectible ([UX-ECRAN-PARTIE](2026-12-01-UX-ECRAN-PARTIE.md), source citée là-bas, non rouverte ici). Parmi ses 120 avis négatifs anglais et 40 français les plus utiles, aucun ne porte sur la lisibilité du tour [S25].

### 3. Champ de vision assis et actif hors champ

- **Calcul pour Dubito.** Dans Unity, `Camera.fieldOfView` est vertical et le champ horizontal dépend du format de l'écran [S17]. La scène actuelle utilise 68° verticaux (D-90, `DubitoTableSceneBuilder.cs`).

  | Format | Champ horizontal | Demi-champ |
  |---|---|---|
  | 16:9 | ≈ 100° | ± 50° |
  | 16:10 (Steam Deck) | ≈ 94° | ± 47° |
  | 21:9 | ≈ 116° | ± 58° |

  Sur une table ronde où chacun regarde le centre, un voisin direct se trouve à `(180° − 360°/N) / 2` de l'axe du regard :

  | Joueurs | Angle du voisin | Visible au regard neutre ? |
  |---|---|---|
  | 3 | 30° | Oui |
  | 4 | 45° | Juste, en 16:9 ; presque coupé en 16:10 |
  | 5 | 54° | Non |
  | 6 | 60° | Non |

  Le voisin de gauche est le joueur précédent, celui dont on juge l'annonce ; le voisin de droite est le suivant (D-55). C'est une approximation géométrique : tous les sièges sont supposés sur le même cercle, sans tenir compte de la largeur des corps. Elle reste à vérifier sur une capture Unity. Les vues B montrent 4 joueurs dessinés en 2D : elles ne prouvent pas ce cadrage.
- **Caméra imposée** :
  - Buckshot Roulette fixe la caméra sur l'adversaire pendant son coup. Un avis négatif lu par 64 personnes reconnaît l'intérêt pour suivre l'action, mais regrette de ne plus pouvoir regarder autour [S27] ;
  - dans Poker Night 2, la caméra suit le personnage qui parle, ce qui empêche de chercher les tics des autres adversaires [S28].

  Deux avis isolés, mais exactement sur le geste central d'un jeu de bluff : regarder qui on veut.
- **Indicateur de bord** [S11] :
  - tester d'abord si la cible est à l'écran ;
  - sinon, placer une flèche sur le bord, dans la direction de la cible ;
  - la retirer dès que la cible revient dans le champ.

  Ce tutoriel technique de 2013 ne fixe ni la taille ni la durée de l'indicateur.
- **Événement manqué hors du champ** : dans Cultist Simulator, des joueurs disent avoir manqué des événements clés parce qu'ils étaient zoomés ailleurs, et regrettent un texte trop petit sur ordinateur portable [S30].
- **Accessibilité caméra** [S12][S14] :
  - FOV réglable, car un seul réglage par défaut ne convient pas à toutes les tailles d'écran ni à toutes les distances ;
  - Halo Infinite explique l'effet « fishbowl » des grands angles ;
  - pas de balancement de caméra ;
  - possibilité de désactiver les mouvements de caméra automatiques.
- **Recadrer sans incliner** : le décalage d'objectif (*lens shift*) d'une caméra physique Unity déplace le sujet dans le cadre sans incliner la caméra, donc sans faire converger les verticales [S18]. On pourrait ainsi remonter la table au-dessus du pupitre B, qui occupe environ 31 % de la hauteur dans [B.png](../review/2026-12-03-dernier-doute/B.png) (mesure à la main).
- **Liar's Bar** : vue très large d'environ 90°, voisins coupés au bord et déformés ([étude du 28/11](2026-11-28-ETUDE-LIARS-BAR.md)).

### 4. Lisibilité en 1280×720 et 1920×1080

- **Steamworks, compatibilité Steam Deck** [S13] :
  - plus petit caractère d'au moins 9 px de haut à 1280×800, 12 px recommandés ;
  - texte lisible à 30 cm de l'écran ;
  - 1280×720 accepté ;
  - taille du texte réglable recommandée.

  Ramené à 1080p (×1,35 à 1,5) : 12 à 18 px au minimum. La cible Dubito de 24 px en 1080p, soit 16 px en 720p, respecte ce seuil ; les petites mentions comme « Maintenir » ou « Indisponible » des vues B doivent aussi le respecter.
- **Étiquettes attachées au monde** : elles rapetissent avec la distance. Il faut une stratégie pour qu'elles restent lisibles de partout, par exemple une taille d'écran minimale ou un panneau fixe temporaire. Un fond semi-transparent et une ombre portée améliorent la lecture sur une scène qui bouge [S4]. Pour Dubito, les plaques des juges éloignés à 6 joueurs sont dans ce cas.
- **Avis négatifs** :
  - texte trop fin ou stylisé : Inscryption, plusieurs avis FR et EN de 2022 et 2023 [S26] ; Cultist Simulator, 2018 et 2023 [S30] ;
  - impossible d'agrandir ses cartes : Poker Night at the Inventory, remaster de mars 2026 [S29] ;
  - mains des autres trop loin pour être vues : Vegas Infinite, 2023 [S31].

  Ces avis sont isolés jeu par jeu, mais ils se recoupent d'un jeu à l'autre.

### 5. Place des visages : on joue au bluff en regardant les autres

- **Regarder librement** : les avis de Poker Night 2 et de Buckshot Roulette montrent que pouvoir regarder un adversaire fait partie du plaisir [S27][S28].
- **Encombrement de la table** : dans Vegas Infinite, des joueurs se plaignent d'objets jetés sur la table qui cachent les cartes [S31]. Garder le centre de la table libre de tout élément d'interface ou décoratif sans fonction.
- **Panneau fixe** : ni au centre de la vue, ni trop loin sur les bords [S4]. Le pupitre B, en bas d'écran, respecte ce compromis. Les plaques nom et nombre de cartes doivent rester au-dessus des têtes, jamais sur le visage ([REFONTE-CONCEPTUELLE](2026-12-03-REFONTE-CONCEPTUELLE-UX.md)).
- **Nombre d'informations dans le monde** : Dead Space se limite à 3 ou 4 à la fois [S6]. À 6 joueurs, 5 plaques et le tas atteignent déjà ce plafond : les plaques doivent rester minimales.

### 6. Ce que la VR et le bureau nous apprennent

- **Vegas Infinite**, interface pensée pour la VR puis portée sur bureau :
  - un joueur explique que Se coucher est placé juste sous Suivre : quand son tour arrive pendant qu'il vise, il se couche par erreur [S16] ;
  - un avis de mars 2024 juge que l'interface VR passe mal sur bureau [S31].

  Le maintien de Douter (UX §4) protège déjà Dubito de ce piège. L'ordre et la place des boutons ne doivent pas changer à l'arrivée du tour ([REFONTE-CONCEPTUELLE, résultat 1](2026-12-03-REFONTE-CONCEPTUELLE-UX.md)).
- **Tabletop Simulator** : des avis négatifs jugent l'interface lourde et les menus VR pénibles [S29b]. Son modèle libre (tout manipuler, pas d'état du tour imposé) n'est pas transposable à Dubito, dont les règles sont strictes.

### Sources non accessibles ou sans apport

- **Inaccessibles** : Game UI Database (erreur 403) et l'article Iacovides et al. 2015, *Removing the HUD* (erreur 403). Ils ne sont pas cités comme lus.
- **Points d'accès refusés** : le point d'accès JSON des avis Steam redirige vers l'accueil ; les pages publiques d'avis négatifs de la communauté Steam ont servi à la place. L'article Duque et Sandel 2022 sur le poker en VR a renvoyé une erreur 429.
- **Sans apport** :
  - Clubhouse Games, Mahjong VR, Card Shark et Hand of Fate : rien d'utile sur le HUD de table. Les plaintes visent le combat pour Hand of Fate, la clarté du gameplay pour Card Shark ;
  - Reddit : aucun fil pertinent trouvé par recherche.

## Conséquences pour Dubito

1. **Ranger chaque information dans une famille, une seule place principale** [S1][S2][S4][S6] :

   | Famille | Contenu |
   |---|---|
   | Diégétique | Cartes, épaisseur du tas, paquets des adversaires, gestes, révélation, lumière du siège actif |
   | Spatial | Plaque « nom · N cartes » au-dessus de chaque juge (`RULES §9`, nombre visible en 3D), anneau de chrono de l'actif, étiquette du tas |
   | Fixe | Pupitre B : annonce publique, état du tour et chrono en secondes, main, préparation, boutons ; messages critiques ; indicateurs de bord |
   | Méta | Aucun en V1, sauf éventuellement un léger signal des 10 dernières secondes, désactivable |

2. **« C'est à qui » sur trois canaux complémentaires** [S9][S15] :
   - dans la scène : lumière ou anneau animé sur le siège, lu en vision périphérique ;
   - au pupitre : un texte qui nomme l'actif, par exemple « À toi de jouer · 32 s » ou « Léa joue · 18 s » ;
   - un son seulement quand on **devient** actif.

   Jamais par la couleur seule (`UX §8`).
3. **Garder la bande publique du pupitre visible hors de son tour.** Elle porte la dernière annonce, qui joue et le chrono, à la même place. Seuls les boutons et la préparation disparaissent ou se grisent. On retrouve ainsi l'annonce et l'actif au même endroit, même quand on regarde ailleurs [S10][S15]. *À arbitrer : UX §3 (« hors de son tour, le panneau d'action est masqué ») et extension de D-149, qui ne couvre que les vues du joueur qui agit.*
4. **Traiter l'actif hors champ comme le cas courant à 5 et 6 joueurs** [S11][S17] :
   - repère de bord à hauteur des yeux, du côté du siège : couleur, nom, petit chrono ;
   - il n'apparaît que si le siège est hors champ et disparaît quand il revient ;
   - l'annonce reste aussi lisible au pupitre [S10].

   *À arbitrer : UX §2 (scène).*
5. **Ne jamais tourner la caméra à la place du joueur**, sauf le léger zoom de la révélation, déjà supprimé par « Réduction des animations » [S12][S27][S28]. Pas de recentrage automatique sur l'actif. Conforme à UX §2 et §8.
6. **Revoir le cadrage pour que les voisins restent visibles**, à comparer en capture Unity à 4, 5 et 6 joueurs, en 16:9, 16:10 et 21:9 [S14][S17][S18] :
   - (a) fixer le champ **horizontal** plutôt que vertical ;
   - (b) décalage d'objectif vertical pour remonter la table au-dessus du pupitre ;
   - (c) caméra reculée, ou angle de regard libre élargi au-delà de ±60°.

   *À arbitrer : UX §2 (caméra) et D-90 (FOV 68°).*
7. **Ajouter un réglage du champ de vision** dans Options, avec une explication courte : plus large, on voit plus ; plus serré, l'image est moins déformée [S12][S14]. *À arbitrer : UX §6.4 (liste des options).*
8. **Tailles minimales mesurées dans l'image rendue** [S4][S13] :
   - aucun texte sous 12 px de hauteur de caractère en 720p, objectif 16 px ;
   - textes principaux à 24 px en 1080p ;
   - plaques des juges avec une taille **minimale à l'écran**, quel que soit l'éloignement du siège ;
   - fond semi-transparent ou ombre derrière tout texte posé sur la scène.

   Une option « taille du texte » est recommandée par Valve. *À arbitrer : UX §6.4.*
9. **Le chrono en nombre au pupitre**, plus l'anneau sur le siège pour la périphérie [S2][S9]. La pulsation des 10 dernières secondes reste douce et s'arrête avec « Réduction des animations » [S12].
10. **Comptes publics** [S2][S5] :
    - le nombre exact s'affiche sur la plaque ; l'épaisseur du paquet n'est qu'une redondance d'ambiance, elle ne doit jamais être la seule source ;
    - le tas garde son étiquette « Tas · N cartes » près de lui ;
    - le récapitulatif Tab (UX §4) reste le recours complet.
11. **Attribuer chaque annonce** : la phrase « Hugo annonce 2 × Q » au pupitre est la référence (D-149). Une bulle brève au-dessus de l'annonceur au moment de la pose peut servir de signal de mouvement, puis s'efface. Elle ne doit pas devenir une seconde place permanente ([UX-ECRAN-PARTIE](2026-12-01-UX-ECRAN-PARTIE.md), [S9]).
12. **Protéger visages et centre de table** [S4][S31] :
    - plaques au-dessus des têtes ;
    - pupitre limité à environ 30 % de la hauteur ;
    - aucun élément d'interface ni accessoire décoratif sur le tas ou la zone de révélation.
13. **Commandes immobiles à l'arrivée du tour** [S16] : le pupitre ne se réorganise pas quand le tour devient le sien. Jouer, Douter et Défausser le tas gardent leur place, grisés avant de devenir actifs (D-149, D-151).
14. **Le diégétique seulement là où il reste lisible** [S5][S21][S26]. Pas de chrono uniquement sous forme de sablier posé sur la table, pas de compte uniquement par l'épaisseur, pas de police décorative pour les chiffres. Les matières du tribunal habillent les éléments fixes (D-151) sans en réduire la lisibilité.

## Incertitudes à tester en playtest

- **Voisins hors champ** : à 5 et 6 joueurs, les voisins sont-ils réellement hors champ avec la caméra actuelle ? Vérifier par capture Unity en 16:9, 16:10 et 21:9, puis en partie : le joueur tourne-t-il la tête vers l'annonceur ou lit-il seulement le pupitre ?
- **Repère de bord** : est-il remarqué ? Gêne-t-il ? Doit-il porter le chrono ?
- **Bande publique hors de son tour** : attire-t-elle le regard au détriment des visages ? Les joueurs avec Discord regardent-ils vraiment les juges ? Observer et poser la question ; pas d'oculométrie prévue.
- **Lisibilité 720p** : lisibilité à 16 px en 1280×720 sur un portable de 14 pouces, et des plaques des juges éloignés à 6 joueurs.
- **Son « à toi »** : utile ou agaçant sur une longue partie ?
- **FOV** : plage et valeur par défaut, avec la déformation des voisins aux grands angles (effet « fishbowl »).
- **Novices et habitués** : préfèrent-ils le même niveau de texte au pupitre, notamment la phrase de conséquence du dernier doute ? Hypothèse tirée de [S4], à confirmer.
- **Bulle d'annonce** : aide-t-elle à attribuer l'annonce, ou crée-t-elle une deuxième lecture inutile ?

## Sources

Consultées les 3 et 4 décembre 2026. La date entre parenthèses est celle de la publication ou de la mise à jour, quand elle est connue.

- **[S1]** A. Stonehouse, [User interface design in video games](https://gamedeveloper.com/design/user-interface-design-in-video-games), Game Developer (27/02/2014). Les 4 familles d'interface ; quand le non diégétique s'impose ; cite la thèse Fagerholt et Lorentzon, *Beyond the HUD*, dont le PDF n'a pas été trouvé.
- **[S2]** Peacocke, Teather, Carette, MacKenzie, McArthur, [An empirical comparison of FPS information displays](https://www.yorku.ca/mack/ec2018.html), *Entertainment Computing* 26 (2018). Mesures : forme choisie par information, nombres pour les seuils, préférence différente de la performance.
- **[S3]** K. Jørgensen, [The user interface continuum: a study of player preference](https://www.gamedeveloper.com/design/the-user-interface-continuum-a-study-of-player-preference), Game Developer (12/04/2011). La majorité des joueurs accepte une surcouche claire.
- **[S4]** Jiang, Rooney, Lee, [Designing Usable Information Display in Immersive Virtual Environments](https://doras.dcu.ie/32086/1/VRCHI2025-CameraReady-v1.pdf), VRCHI (2025). 15 participants ; les novices préfèrent le fixe ; étiquettes lointaines illisibles ; panneau légèrement décentré.
- **[S5]** M. Bowers, [Game UI design](https://www.toptal.com/designers/ui/game-ui), Toptal (mise à jour 11/05/2026). Grille histoire/espace ; jauge diégétique trop petite ; étiquettes spatiales utiles.
- **[S6]** Indieklem, [The Diegetic Dilemma](https://indieklem.substack.com/p/19-the-diegetic-dilemma-benefits), Substack (10/03/2025). Affichage de secours, signaux complémentaires, 3 à 4 informations à la fois.
- **[S7]** D. Ignacio, [Crafting Destruction: The Evolution of the Dead Space User Interface](https://gdcvault.com/play/1018819/Crafting-Destruction-The-Evolution-of), GDC Vault (GDC 2013). Fiche de la conférence.
- **[S8]** Game Developer Staff, [Designing Dead Space's immersive user interface](https://gamedeveloper.com/design/video-designing-i-dead-space-i-s-immersive-user-interface) (12/06/2013). Résumé : santé, inventaire et repérage affichés dans le monde.
- **[S9]** R. Tilford, [Perceiving without looking: Designing HUDs for peripheral vision](https://gamedeveloper.com/design/perceiving-without-looking-designing-huds-for-peripheral-vision), Game Developer (29/03/2016). Ce que la périphérie voit ou non.
- **[S10]** Game Accessibility Guidelines, [Avoid placing essential temporary information outside the player's eye-line](https://gameaccessibilityguidelines.com/avoid-placing-essential-temporary-information-outside-the-players-eye-line/) (non daté). Information temporaire près du regard ; bords réservés aux éléments permanents.
- **[S11]** J. Smith, [Positioning on-screen indicators to point to off-screen targets](https://code.tutsplus.com/positioning-on-screen-indicators-to-point-to-off-screen-targets--gamedev-6644t), Envato Tuts+ (28/05/2013). Indicateur de bord affiché seulement hors champ.
- **[S12]** Microsoft, [Xbox Accessibility Guideline 117](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117) (page archivée, ms.date 13/11/2026 ; version vivante sur docs.xbox.com). FOV réglable, effet « fishbowl », mouvements automatiques désactivables.
- **[S13]** Valve, [Steam Deck compatibility review process](https://partner.steamgames.com/doc/steamdeck/compat), Steamworks (page vivante). 9 px minimum et 12 px recommandés à 1280×800 ; taille de texte réglable.
- **[S14]** Game Accessibility Guidelines, [If the game uses field of view, allow a means for it to be adjusted](https://gameaccessibilityguidelines.com/if-the-game-uses-field-of-view-3d-engine-only-allow-a-means-for-it-to-be-adjusted/) (non daté). Taille d'écran et distance de jeu.
- **[S15]** Board Game Arena, [Focus on BGA game state machine](https://www.slideshare.net/slideshow/bga-studio-focus-on-bga-game-state-machine/15295660), SlideShare (non daté). Sablier, son « à toi » et texte pour l'actif.
- **[S16]** Steam, [Vegas Infinite : discussion « Non-VR UI is garbage! »](https://steamcommunity.com/app/886250/discussions/0/6554498588625469841) (14/03/2024). Bouton mal placé et clic involontaire quand le tour arrive.
- **[S17]** Unity, [Camera.fieldOfView](https://docs.unity.com/en-us/engine/current/script-reference/unityengine/camera/fieldofview) (doc actuelle). FOV vertical, champ horizontal dépendant du format ; base des calculs du §3.
- **[S18]** Unity, [Lens Shift](https://docs.unity.com/en-us/engine/current/manual/cameras/physical/lens-shift) (doc actuelle). Recadrer sans incliner la caméra.
- **[S20]** A. Reid, M. Elliott, [From Paper to Pixels: Horrific Remediation in Inscryption](https://dl.digra.org/index.php/dl/article/download/2474/2467/2503), DiGRA (2025). Table et cartes imitant des objets réels pour s'appuyer sur ce que le joueur connaît déjà.
- **[S21]** J. Couture, [Inscryption – Daniel Mullins Games](https://gamedeveloper.com/design/inscryption---daniel-mullins-games), Game Developer (14/03/2022). Lisibilité des cartes, texte limité au nom.
- **[S25]** Steam, [Liar's Bar, avis négatifs les plus utiles (EN)](https://steamcommunity.com/app/3097560/negativereviews/?browsefilter=toprated&filterLanguage=english) et [(FR)](https://steamcommunity.com/app/3097560/negativereviews/?browsefilter=toprated&filterLanguage=french) (relevé du 03/12/2026, 120 + 40 avis). Aucune plainte de lisibilité du tour ; tricheurs, bugs, départ de l'hôte.
- **[S26]** Steam, [Inscryption, avis négatifs (EN)](https://steamcommunity.com/app/1092790/negativereviews/?browsefilter=toprated&filterLanguage=english) et [(FR)](https://steamcommunity.com/app/1092790/negativereviews/?browsefilter=toprated&filterLanguage=french). Avis du 07/12/2022 (2D difficile à lire) et du 27/12/2023 (police de 3 pixels, lisibilité sacrifiée au style).
- **[S27]** Steam, [Buckshot Roulette, avis négatifs (EN)](https://steamcommunity.com/app/2835570/negativereviews/?browsefilter=toprated&filterLanguage=english). Avis du 03/11/2024, 64 votes utiles : caméra fixée sur l'adversaire pendant son coup.
- **[S28]** Steam, [Poker Night 2, avis négatifs (EN)](https://steamcommunity.com/app/234710/negativereviews/?browsefilter=toprated&filterLanguage=english). Avis du 02/08/2017 : la caméra suit le personnage qui parle et empêche de chercher les tics des autres.
- **[S29]** Steam, [Poker Night at the Inventory (remaster 2026), avis négatifs (EN)](https://steamcommunity.com/app/3897800/negativereviews/?browsefilter=toprated&filterLanguage=english). Avis du 07/03/2026 : pas de zoom pour mieux voir ses cartes.
- **[S29b]** Steam, [Tabletop Simulator, avis négatifs (EN)](https://steamcommunity.com/app/286160/negativereviews/?browsefilter=toprated&filterLanguage=english). Avis du 14/04/2023 (interface lourde) et du 13/12/2025 (menus VR).
- **[S30]** Steam, [Cultist Simulator, avis négatifs (EN)](https://steamcommunity.com/app/718670/negativereviews/?browsefilter=toprated&filterLanguage=english). Avis du 03/06/2018 (texte minuscule, événements manqués hors du champ) et du 19/01/2023 (zoom pour lire).
- **[S31]** Steam, [Vegas Infinite, avis négatifs (EN)](https://steamcommunity.com/app/886250/negativereviews/?browsefilter=toprated&filterLanguage=english). Avis du 10/11/2023 (mains des autres trop loin), du 26/12/2023 (objets qui cachent les cartes) et du 20/03/2024 (interface VR mal adaptée au bureau).

Les pages d'avis Steam sont triées par utilité : leur ordre change avec le temps. Les avis cités ont été identifiés par leur date de publication.
