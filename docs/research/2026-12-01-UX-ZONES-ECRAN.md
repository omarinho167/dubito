# Où mettre l’interface sans cacher la partie ?

Étude du **1er décembre 2026**. Proposition de répartition de l’écran, à comparer avec le propriétaire. Aucun changement de règle, de décision, de code ou d’asset Unity. Les planches sont des annotations Python/Pillow sur les captures fournies, sans génération d’image.

## Réponse à la préoccupation du propriétaire

> « comme ça mis au milieu ça masque pas les cartes sur la table etc..? en bas à gauche aussi on a rien.. faut voir la logique des choses enft. »

**Oui, le centre actuel est trop partagé.** Le rouleau croise le sceau dans `ton-tour-hotseat.png` ; dans `ouverture.png`, il passe sur les indices des cartes de sa main. Le petit tas se distingue mal à côté de l’étiquette. Il faut réserver la place des cartes avant de placer les textes.

1. **Recommandation A : garder le message au-dessus de sa main, mais lui réserver une bande réelle.** Le tas reste au centre ; son sceau à gauche ; l’annonce juste sous le tas ; le message plus bas ; l’éventail encore en dessous. Abaisser la main d’environ 64 pixels est une piste à essayer, sans diminuer les lettres des cartes.
2. **Alternative B : utiliser le bas gauche pour le seul message.** Le centre respire davantage et la main garde sa place, mais une alerte est éloignée des actions. Cela change l’emplacement validé par D-134.
3. **Alternative C : placer le message au-dessus des boutons, à droite.** L’alerte est proche de la décision, mais le panneau devient plus serré et le message s’éloigne de la main. D-134 serait également à revoir.
4. **Un coin vide peut être utile.** En A et C, ne rien ajouter en permanence en bas à gauche. Le récapitulatif prévu par UX reste à la demande ; un compteur ou un historique ne résout pas la collision centrale.
5. **Les coins ne sont sûrs que pour une vue donnée.** À six joueurs, les mains proches descendent beaucoup plus bas. Le panneau brut de la capture à six recouvre déjà la main droite. Tourner la tête déplace aussi les objets derrière l’interface.
6. Les parcours en F et en Z décrivent surtout la lecture de pages. Pour Dubito, le trajet à favoriser est **adversaire qui pose → tas et annonce → sa main → action**. Ce trajet est une hypothèse de conception, pas une mesure du regard.
7. Les trois options ont des emplacements chiffrés ci-dessous. Elles restent à éprouver avec la loupe, les révélations et les mouvements de tête ; **aucune n’est déclarée validée en Play**.

## Ce qui fait autorité et ce que cette étude ajoute

Lire les choix d’interface dans [DECISIONS, D-99/D-100 et D-130 à D-135](../DECISIONS.md), le comportement dans [UX §1–§5](../UX.md) et les règles dans [RULES](../RULES.md). La priorité actuelle de l’interface est indiquée par D-127/D-128 ; cette étude ne coche aucune étape de [ROADMAP](../ROADMAP.md).

Les principes de contenu, de priorité et de durée des messages restent dans la [recherche générale du même jour](2026-12-01-UX-REGLES-GENERALES.md). La [première passe sur l’écran de partie](2026-12-01-UX-ECRAN-PARTIE.md) explique la suppression des répétitions. Ici, on étudie **la place disponible et les risques de recouvrement**, sans recréer ces prescriptions.

Les maquettes [ton tour](../../art/style/ui/U-ton-tour.png), [tour adverse](../../art/style/ui/_archive/U-tour-autre.png) et [planche des écrans](../../art/style/ui/U-planche-ecrans.png) donnent une intention artistique. Leurs tailles de table, de main et de tas diffèrent du jeu. Elles ne prouvent pas qu’un rouleau de mêmes proportions tiendra dans Unity. Leurs anciens textes ou bulles ne remplacent pas les décisions plus récentes.

## Les preuves visuelles

| Planche | Contenu |
|---|---|
| [01 — Diagnostic du centre](../../art/style/_planches/_archive/2026-12-01-zones-01-diagnostic.png) | Visages, mains, tas, éventail ; conflits actuels et parcours de lecture. |
| [02 — Ouverture et tour adverse](../../art/style/_planches/_archive/2026-12-01-zones-02-ouverture-attente.png) | Le message sur les cartes à l’ouverture ; les réserves à conserver hors de son tour. |
| [03 — Deux, quatre, six joueurs](../../art/style/_planches/2026-12-01-zones-03-2-4-6-joueurs.png) | Comparaison des occupations réelles, notamment les mains proches à six. |
| [04 — A, recommandation](../../art/style/_planches/_archive/2026-12-01-zones-04-a-recommande.png) | Tous les éléments sur `ton-tour-hotseat.png`, avec la destination de la main. |
| [05 — B, message à gauche](../../art/style/_planches/_archive/2026-12-01-zones-05-b-message-gauche.png) | Même capture, message dans le coin bas gauche. |
| [06 — C, message près des actions](../../art/style/_planches/_archive/2026-12-01-zones-06-c-message-actions.png) | Même capture, bloc personnel à droite. |
| [07 — A à six joueurs](../../art/style/_planches/2026-12-01-zones-07-a-six-joueurs.png) | Vérification de composition sur la vue la plus chargée. |

**Comment les lire :** rouge = scène à préserver ; cyan = réserve du tas et des cartes révélées ; vert = emplacement proposé ; orange = conflit ou élément de l’ancien affichage ; jaune pointillé = trajet supposé du regard. Ces couleurs et lettres servent à l’étude, pas à l’habillage final.

Les images sources restent présentes sous les cadres : **les anciennes interfaces n’ont pas été effacées et les cartes n’ont pas été déplacées dans les PNG**. Un cadre « main cible » indique où essayer de les placer dans une future maquette jouable ; il ne prétend pas montrer le résultat produit. Les textes verts sont des exemples de contenu, notamment « Hugo : 3 × Q », et ne décrivent pas nécessairement l’état réel de la capture.

### Échelle et méthode de relevé

Les trois captures habillées (`ouverture`, `ton-tour-hotseat`, `tour-autre`) font **1920 × 1080**. Les trois `vue-2/4/6-joueurs` font en réalité **1280 × 720**. Toutes sont au format 16:9. Pour comparer, les coordonnées du document sont données sur **1920 × 1080**, origine au coin haut gauche ; multiplier les coordonnées natives des vues à 720p par 1,5. Une coordonnée `(x1,y1)–(x2,y2)` désigne les deux coins d’un rectangle.

Les contours sont relevés à la main sur les images, avec des rectangles prudents autour des parties utiles. Leur précision est de l’ordre de 10 à 20 pixels à l’échelle 1080p. Ils ne constituent ni une segmentation automatique, ni une mesure des animations. La planche 03 garde les vues à leur taille native ; les planches de proposition ont une scène de 1920 × 1080, un en-tête et une colonne d’explication. Les coordonnées excluent ces ajouts.

## Ce qu’on doit voir dans la scène

| Zone | Pourquoi la protéger | Occupation observée ou réserve proposée à 1080p |
|---|---|---|
| **Visages des adversaires** | Regarder qui joue et lire les réactions fait partie du bluff. Protéger les yeux, le nez et la bouche, même sur les visages coupés au bord. | À quatre : visage gauche environ x=160–440, y=190–510 ; centre x=887–1040, y=247–435 ; droite x=1490–1760, y=185–510. Les perruques dépassent ces zones. |
| **Mains et paquets adverses** | Voir les cartes tenues, le nombre de cartes posées et les gestes. | À quatre, les mains proches atteignent environ y=700. À six, certaines atteignent y=840 ; les autres sont réparties au bord lointain de la table. Voir les rectangles séparés de la planche 03. |
| **Tas réel** | Comprendre où les cartes viennent d’arriver ; distinguer un tas vide d’un tas peu épais. | Dans le tour habillé, un petit coin de carte apparaît vers (960,610), environ x=934–987, y=595–626. L’étiquette actuelle atteint cette zone. On ne peut pas mesurer le tas entier caché derrière l’habillage. |
| **Cartes révélées et cartes en mouvement** | Voir toutes les cartes du dernier coup et leurs valeurs pendant le doute ; suivre une pose ou un ramassage. | Réserve d’essai au regard neutre : **(810,550)–(1210,650)**. C’est une place de départ pour le cadrage, pas une taille mesurée de révélation. Son enveloppe réelle doit inclure le zoom et toute l’animation. |
| **Sa propre main** | Lire les valeurs et distinguer survol et sélection. | Réserve prudente actuelle : **(660,724)–(1260,990)**. Les captures n’incluent pas son extension maximale avec la loupe, une sélection ou un ramassage. |

La réserve centrale de 400 × 100 pixels ne signifie pas qu’il faut réduire quatre cartes et leurs lettres pour les y faire entrer. **Si la révélation réelle est plus grande, sa réserve doit grandir et la composition être reprise.** Le verdict et le message restent hors de l’enveloppe des cartes ; leur décor compte aussi dans le recouvrement.

Le bois visible de la table, le marteau et le fond de salle peuvent recevoir un cadre si cela préserve ces zones utiles. Une surface de table sans carte à cet instant n’est toutefois pas automatiquement disponible : un geste ou une carte peut y passer l’instant suivant.

### Ce qui change selon le nombre de joueurs

| Partie | Ce qui change | Conséquence pour l’interface |
|---|---|---|
| **2 joueurs** | Un adversaire au fond ; côtés dégagés ; main personnelle initiale très fournie, conformément à RULES §3. | Garder les mêmes repères. Tester les indices de toutes les cartes avec la loupe. Les grands espaces latéraux ne justifient pas de déplacer les boutons entre les formats. |
| **4 joueurs** | Trois adversaires visibles, voisins très grands aux bords ; mains autour du centre. | Préserver le haut pour les personnes, le centre pour le tas, le bas pour sa main et ses actions. La capture habillée démontre la collision rouleau/sceau ; l’ouverture démontre celle du rouleau et de la main. |
| **6 joueurs** | Cinq adversaires, les deux voisins partiellement hors cadre, situation conservée par D-127. Les mains proches occupent les côtés jusque très bas. | Descendre le panneau sous les mains. Les plaques des voisins ne doivent pas être rabattues sur leur visage pour les faire tenir. Les trois plaques du fond peuvent rester au-dessus des têtes. |

Le tour adverse habillé montre des personnages debout, vus en partie de dos. On peut y vérifier l’absence de panneau et la proximité annonce/tas ; on ne peut pas le prendre pour une preuve du cadrage assis normal ni pour une rotation de tête contrôlée.

### Tourner la tête : deux repères différents

Les adversaires, leurs mains et le tas appartiennent à la salle : **leur position dans l’image change quand on regarde ailleurs**. Les plaques suivent la projection de leur joueur. La main personnelle, le message et les boutons devraient garder une place stable par rapport au joueur pour qu’il puisse les retrouver ; cette proposition doit être confrontée au comportement réel de la main, non démontré par les captures.

Pour les trois options, le sceau et l’annonce restent un groupe lié au tas : les coordonnées proposées décrivent le regard neutre. Quand le tas se déplace dans l’image, essayer le groupe à sa gauche, puis sous lui, en gardant la marge de 16 pixels et sans passer sur une main. Changer de côté seulement si nécessaire ; éviter un texte qui saute en permanence. Ne pas ajouter une deuxième annonce dans un coin.

Une plaque reste au-dessus de la tête tant que sa place existe. Si la tête et sa plaque sont hors champ, ne pas forcer la plaque sur le visage visible au bord. Les noms et les comptes restent consultables par le récapitulatif existant ; l’essai doit vérifier que tourner la tête permet de retrouver le lien nom/personnage. Pour les deux grosses perruques des vues à quatre, les cadres hauts des planches sont des repères de zone : leur ancrage exact au-dessus de la tête, parfois hors image, reste à régler. Ils ne garantissent pas D-99 à tous les angles.

**Cas important à tester : l’actif hors champ.** Si sa plaque ne peut être montrée, une piste est de transférer temporairement son identité, la direction et son unique chrono dans le message, puis de les rendre à sa plaque lorsqu’elle redevient visible. Ce transfert est une proposition supplémentaire, à arbitrer avec la priorité des messages de la recherche générale ; il n’est pas une décision acquise. Aucune copie permanente dans les deux coins.

À ±60°, le centre peut sortir de l’image, et une légère inclinaison verticale peut faire descendre le tas vers la bande du message. **Aucune capture fournie ne montre ces rotations : aucun coin ne peut être certifié libre pour toute la plage du regard.** Si le tas ou un visage rencontre le message ou les boutons pendant l’essai, l’option échoue au critère de non-recouvrement ; il faut revoir le cadrage ou une adaptation de placement, puis la faire choisir. Masquer un avertissement critique ou réduire les cartes pour faire passer la planche ne serait pas une validation.

## Ce que la recherche apporte au choix des zones

### Rapprocher sans recouvrir

Caroux, Le Bigot et Vibert ont comparé plusieurs positions d’un score dans deux expériences de jeu avec suivi du regard. Leur résumé rapporte un meilleur résultat quand le score est près de la zone à anticiper, mais en dehors de celle-ci, plutôt que posé dedans. **Application proposée à Dubito : placer l’annonce à côté du tas, et le message près de la main, sans écrire sur les cartes.** L’expérience portait sur l’anticipation d’obstacles, pas sur une table de bluff ; elle ne fournit aucun nombre de pixels universel. [Article scientifique, 2011 — résumé ouvert](https://journals.sagepub.com/doi/10.1177/0018720811400600).

Une autre étude de HUD utilisant le suivi du regard relève des différences entre joueurs expérimentés et débutants dans la durée, la fréquence et la répartition des regards pendant le combat. Cela motive un essai avec les deux profils plutôt que de valider la composition avec un seul habitué. Son résumé ne désigne aucun coin gagnant pour Dubito. [Lee et Kang, 30 juin 2013 — résumé ouvert](https://journal.kci.go.kr/kkits/archive/articleView?artiId=ART001782257).

### Les parcours en F et en Z ne sont pas un plan de table

Le F vient d’observations de lecture de pages web : les premières lignes puis les débuts de lignes reçoivent davantage de regards. NN/g précise que ce n’est ni le seul parcours, ni une forme parfaite, et qu’il dépend de la tâche et du contenu. Cela n’ordonne pas de mettre l’information importante en haut à gauche d’un jeu. [NN/g, étude originale du 16 avril 2006](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content-discovered/), [précisions du 12 novembre 2017](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/).

IxDF présente le Z pour des pages peu chargées en texte : haut gauche, haut droite, diagonale, puis bas droite. C’est un modèle pédagogique de composition web, pas une preuve expérimentale que les joueurs de Dubito regarderont d’abord les coins. Ici, le mouvement d’une carte et le visage du poseur sont des points d’attention plus pertinents à tester. [IxDF, guide vivant de hiérarchie visuelle, rubrique « Hierarchy Patterns »](https://ixdf.org/literature/topics/visual-hierarchy?ep=usabilitygeek&page=2).

### Notification près de l’attention ou dans un coin ?

Fluent 2 demande une place prévisible qui bloque le moins possible le contenu principal ; ses coins droits habituels sont des exemples adaptés aux applications. Android décrit, pour les messages brefs de type snackbar, un placement en bas sur mobile et en bas à gauche sur les grands écrans. **Deux guides sérieux peuvent donc choisir des coins différents.** Le point commun utile est la place prévisible et l’absence d’obstacle sur le contenu ou la commande. Les messages critiques de Dubito ne deviennent pas des notifications éphémères ordinaires. [Microsoft Fluent 2 — Toast](https://fluent2.microsoft.design/components/web/react/core/toast/usage), [Android — Snackbar](https://developer.android.com/reference/com/google/android/material/snackbar/Snackbar), guides vivants, sans date de publication retenue.

Le choix A rapproche le message du regard déjà porté sur sa main ; B dégage le centre mais sollicite un coin opposé aux boutons ; C rapproche message et commande mais comprime leur présentation. C’est cette relation à la tâche qui les classe, pas une obligation de remplir tous les angles.

### « Zone sûre » a deux sens

Une **marge d’écran** protège contre les bords coupés ou masqués par le matériel. Microsoft décrit par exemple une zone centrale utilisable pour les appareils de streaming à encoche ou coins arrondis. Ce n’est pas une preuve que le contenu du jeu sera libre à cet endroit. [Microsoft GDK, mise à jour du 28 avril 2025](https://learn.microsoft.com/en-us/gaming/gdk/docs/features/common/game-streaming/game-streaming-custom-resolution-best-practices).

Une **zone libre dans la scène** est une surface où aucun visage, main ou carte utile ne passe. Elle dépend du cadrage et du mouvement. Pour cette étude PC 16:9, essayer au minimum 48 pixels de marge horizontale et 24 pixels verticale pour le contenu utile des blocs fixes ; ce sont des cibles locales à 1080p, pas une norme ni une garantie TV. Les plaques près du bord demandent un traitement distinct lié à leur personnage.

Pour la taille et le contraste, conserver D-135 et la recherche générale ; les guides de référence sont [XAG 101](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101) et [XAG 102](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102). Changer la place ne permet pas de rendre le texte plus petit pour qu’il tienne.

### Ce que montrent les jeux de table comparables

Les pages suivantes ont été ouvertes. On distingue ce qu’elles documentent et ce qu’on propose d’en retenir ; aucune mesure de leur efficacité ni vidéo complète visionnée n’est revendiquée.

| Référence et source ouverte | Ce qu’on peut en retenir pour le zonage | Limite de comparaison |
|---|---|---|
| **Liar’s Bar**, [page officielle de Curve Animation](https://store.steampowered.com/app/3097560/Liars_Bar/) ; voir aussi notre [étude dédiée](2026-11-28-ETUDE-LIARS-BAR.md). | La description repose sur les poses face cachée et le bluff en première personne autour d’une table : conserver la présence du poseur et la destination des cartes. | La page présente notamment une table de quatre. Elle ne démontre ni les marges d’un HUD à six, ni une meilleure position du message. Une image animée de la page n’a pas pu être décodée ici : aucun relevé précis de son HUD n’en est déduit. |
| **Clients de poker, exemple PokerStars**, [siège préféré](https://www.pokerstars.com/help/articles/preferred-seat-enhancements/56751/), [réglages de table](https://www.pokerstars.com/help/articles/table-appearance-feature/232136/), [temps de décision](https://www.pokerstars.com/help/articles/trn-time-bank/220398/). | Les réglages distinguent les tailles de table et la présentation des joueurs/cartes. Retenir la stabilité des repères et l’essai pour chaque nombre de places. | Les pages documentent les réglages, pas un plan mesuré de boutons. Une vue de poker principalement plane ne représente pas les visages et les mains proches de Dubito. Aucune réserve de temps supplémentaire n’est proposée ici. |
| **Inscryption**, [présentation du créateur Daniel Mullins, 7 juillet 2022](https://blog.playstation.com/2022/07/07/psychological-horrors-stack-in-devilish-deck-builder-inscryption/). | Le face-à-face avec Leshy et les cartes présentées comme tenues en main encouragent à préserver le lien entre regard, table et cartes personnelles. | Expérience solo : elle ne résout pas les plaques de cinq adversaires ni le tour multijoueur. La page n’est pas une étude de zonage mesurée. |
| **Buckshot Roulette**, [page officielle Mike Klubnika / Critical Reflex](https://store.steampowered.com/app/2835570/Buckshot_Roulette/). | La page décrit un face-à-face avec le Dealer et une table multijoueur à quatre : l’objet central et l’adversaire portent la tension. Cela motive de conserver le centre comme lieu de l’événement. | Ce n’est pas un jeu à éventail de cartes. La page ouverte ne permet pas d’affirmer la place précise de tous ses messages ni de transposer une interface à six joueurs. |
| **Tabletop Simulator**, [mains des joueurs](https://kb.tabletopsimulator.com/host-guides/player-hands/), [configuration de l’interface](https://kb.tabletopsimulator.com/getting-started/configuration-menu/), [correctif v14.0 du 8 janvier 2026](https://www.tabletopsimulator.com/news/patch-notes/v14-0-public-beta-engine-upgrade-unity-6-lts-copy). | Distinguer une zone personnelle de cartes et la surface partagée. Les notes corrigent explicitement un problème de main à l’écran qui bloquait l’interface : tester la loupe et les commandes ensemble. | Caméra et jeux très variables. La possibilité de masquer le HUD ne justifie pas de cacher les informations nécessaires dans Dubito. |
| **Board Game Arena**, [tutoriel officiel de la Dame de pique](https://doc.studio.boardgamearena.com/get-started/tutorials/tutorial-hearts/), rubriques des zones joueurs et des cartes jouées. | Le tutoriel réserve la taille de l’emplacement des cartes pour éviter que la disposition saute à leur arrivée. Retenir : réserver le volume maximal attendu, même quand le tas est vide. | Interface web et cartes planes. Sa barre d’action ou son journal ne deviennent pas de nouveaux blocs de Dubito. |

Ces références étayent des principes et des comparaisons. Elles ne donnent pas une disposition prête à copier. Les guides vivants ont été consultés le 1er décembre 2026 ; les études anciennes sont datées car elles concernent des effets de perception, et ne sont pas présentées comme des tests récents du jeu. Les résumés scientifiques ont suffi aux conclusions limitées ci-dessus ; aucun accès payant au texte intégral n’a été utilisé.

## Trois compositions complètes, classées

### Éléments communs aux trois options

Les plaques restent associées aux personnages en haut, les actions en bas à droite, et le groupe de l’annonce reste près du tas : voir D-99/D-133. Le tableau fixe le partage spatial proposé ; le contenu et les états des commandes restent ceux de D-135, UX et RULES.

| Élément | Proposition au regard neutre, coordonnées 1080p | Comportement |
|---|---|---|
| **Plaques adverses** | À quatre, repères hauts gauche/droite autour de x=40–280 et x=1640–1880 ; plaque centrale x=855–1065, y=72–152. À six, plaques du fond autour de x=380–625, x=855–1065 et x=1280–1525. | Ces rectangles ne remplacent pas l’ancrage au-dessus de la tête. Respecter les cas de bord et de regard décrits plus haut ; aucun nom sur un visage. Prévoir noms longs et nombre exact. |
| **Sceau de manche et nombre du tas** | **(680,600)–(790,706)**. | Plus compact que le sceau actuel ; conserver assez de place pour ses textes, à vérifier avec la police réelle. À l’ouverture, même groupe, contenu d’ouverture ; aucune fausse dernière annonce. |
| **Dernière annonce à juger** | **(810,666)–(1125,706)**. | Une seule étiquette attribuée, du type « Hugo : 3 × Q », sous la réserve du tas, pas sur ses cartes. Pour les noms longs, agrandir après contrôle des collisions ou les abréger de façon reconnaissable ; ne pas réduire les caractères. |
| **Chrono** | Dans le panneau pendant son tour ; sur la plaque de l’adversaire actif pendant le sien. | Même emplacement dans chacun des deux contextes. Le transfert proposé quand la plaque active sort du champ reste à choisir ; pas de compteur supplémentaire à gauche. |
| **Révélation** | L’enveloppe des cartes passe avant les textes. Le verdict utilise le même emplacement de message, dans chaque option. | Les actions de jeu ne servent pas pendant la révélation, selon RULES §4.2. Vérifier la lisibilité des cartes sans ajouter un second bandeau central. |
| **Récapitulatif** | À la demande par la commande existante d’UX §4 ; pas de panneau permanent en bas à gauche. | S’il reprend les comptes ou les noms, essayer de remplacer temporairement leur affichage ordinaire pour éviter les copies simultanées ; aucun historique nouveau. |

Le sceau et l’étiquette forment un groupe proche, avec deux rôles distincts ; leur séparation du tas permet de voir aussi une seule carte. La proposition réduit le décor disponible pour le sceau : si ses textes ne restent pas lisibles, cette taille doit être reprise. Les cadres n’autorisent pas une réduction sous les cibles de D-135.

### 1 — A : créer une bande au-dessus de la main, recommandation

Planches [04](../../art/style/_planches/_archive/2026-12-01-zones-04-a-recommande.png) et [07 à six joueurs](../../art/style/_planches/2026-12-01-zones-07-a-six-joueurs.png).

| Élément propre à A | Place proposée |
|---|---|
| Message unique | **(670,722)–(1250,788)**, 580 × 66 pixels, jusqu’à deux lignes courtes. Le rouleau et ses extrémités doivent tenir entièrement dans ce cadre. |
| Main personnelle | **(660,804)–(1260,1044)** comme enveloppe d’essai. Abaisser l’éventail d’environ 64 pixels depuis la capture, sans réduire la taille des valeurs. Le cadre donne une destination prudente, pas une déformation des cartes. |
| Actions et chrono personnel | **(1380,864)–(1872,1032)**. Boutons à positions stables ; chrono au début de la ligne de préparation. |
| Bas gauche | **Vide volontairement**, notamment (96,864)–(620,1032). |

**Logique :** le regard descend du tas vers l’annonce, puis le message et sa main. Le message reste dans la place de D-134 mais cesse de partager son rectangle avec le sceau. L’espace vide à gauche garde la table visible et évite un quatrième point de lecture permanent.

**Avantages :** cohérence avec les choix validés ; message retrouvé près des cartes ; commandes conservées à droite ; même principe à 2/4/6. **Inconvénients :** il faut réellement créer cette bande. La loupe ou une carte sélectionnée peut remonter dedans ; abaisser la main pourrait aussi rapprocher ses parties basses du bord. Si cela arrive, la composition n’est pas acceptée.

**Coût de changement, ordre de grandeur :** moyen, environ une demi-journée à une journée de travail et d’essais après choix. Recaler le rouleau, compacter le sceau et descendre l’étiquette ; régler la position de la main et vérifier la loupe, la sélection, la confirmation et les erreurs. Aucun nouvel asset externe ni crédit d’image prévu. Estimation de portée, pas devis ni travail autorisé par cette étude.

### 2 — B : un coin bas gauche réservé au message

Planche [05](../../art/style/_planches/_archive/2026-12-01-zones-05-b-message-gauche.png).

| Élément propre à B | Place proposée |
|---|---|
| Message unique | **(96,880)–(620,1000)**, 524 × 120 pixels. Aucun autre compteur ou bulletin dans ce coin. |
| Main personnelle | Garde sa réserve actuelle **(660,724)–(1260,990)** ; la loupe reste à vérifier. |
| Actions et chrono personnel | Même rectangle que A. |
| Sceau, annonce, plaques, chrono adverse | Positions et comportement communs ci-dessus. |

**Logique :** faire du coin gauche le lieu des événements, de la droite le lieu des actions et du centre le lieu des cartes. **Avantages :** centre nettement dégagé ; main conservée ; moins de réglage 3D. **Inconvénients :** l’événement « victoire en attente » peut demander de regarder très loin du bouton Douter ; le coin peut être ignoré pendant l’observation des adversaires. La main gauche proche peut y passer pendant une animation ou un regard tourné.

**Coût :** faible à moyen, quelques heures à une demi-journée pour déplacer et adapter le rouleau, puis les mêmes essais de non-recouvrement. Le groupe du tas reste à recaler comme en A. **Changer D-134 est indispensable avant production** : « au-dessus de la main » ne veut pas dire « dans le coin opposé ». Pas de validation implicite par la présente comparaison.

### 3 — C : message et actions dans un bloc personnel à droite

Planche [06](../../art/style/_planches/_archive/2026-12-01-zones-06-c-message-actions.png).

| Élément propre à C | Place proposée |
|---|---|
| Message unique | **(1290,860)–(1872,914)**, 582 × 54 pixels ; texte court, deux lignes au maximum si elles restent lisibles. |
| Actions et chrono personnel | **(1290,930)–(1872,1032)**, 582 × 102 pixels : ligne de préparation avec chrono, puis trois boutons. Douter et son maintien demandent deux lignes. |
| Main personnelle | Garde la réserve actuelle de B. |
| Bas gauche | Vide volontairement. |
| Sceau, annonce, plaques, chrono adverse | Positions et comportement communs ci-dessus. |

**Logique :** regrouper les conséquences personnelles et le lieu de réponse. Le message reste visible hors tour même quand le panneau disparaît ; il ne change pas de place et n’est pas un enfant visuel qui disparaîtrait avec les boutons.

**Avantages :** trajet message → Douter très court ; centre dégagé ; main conservée. **Inconvénients :** moins de hauteur pour préparer une annonce, afficher une raison d’indisponibilité ou confirmer une défausse ; le nom long, le maintien et les textes agrandis peuvent déborder. La bande du message est juste sous les mains proches à six : les animations peuvent la rendre inutilisable.

**Coût :** moyen à plus élevé, environ une journée à deux journées pour recomposer le panneau et vérifier tous ses états, sans nouveau dessin généré. Conserver des textes lisibles peut obliger à agrandir le bloc, donc à reprendre sa place. **D-134 est à revalider.** Cette compression explique le classement derrière B malgré la bonne proximité des actions.

### Faut-il utiliser le vide pour autre chose ?

| Idée en bas à gauche | Avis pour cette passe |
|---|---|
| Rien en permanence | **Préféré en A et C.** Préserve la scène et ne crée pas une information à lire de plus. |
| Message unique | Alternative B complète, avec son compromis et le changement de décision explicites. |
| Nombre de ses cartes | À tester seulement si le joueur ne retrouve pas cette information par les moyens prévus ; ne pas ajouter un cadre entier pour justifier un coin vide. Aucun compteur permanent proposé dans les trois compositions. |
| Récapitulatif de toute la table | Garder l’accès à la demande d’UX. Un panneau toujours ouvert doublerait les plaques et prendrait de la place aux mains proches. |
| Déplacer le sceau et la dernière annonce dans ce coin | **Écarté pour cette étude** : rompt la proximité entre le coup visible et son annonce, et contredit D-133. Pas de quatrième option construite sur cette contradiction. |

## Critères mesurables avant de choisir définitivement

Les nombres ci-dessous sont **des cibles proposées pour Dubito**, pas des seuils validés par les études citées. Un « rectangle d’interface » inclut fond, bordure, cire et rouleaux, pas uniquement ses lettres.

| Vérification | Critère d’acceptation | Ce que les captures permettent de conclure |
|---|---|---|
| **Visages, mains, paquets et tas** | **0 pixel de recouvrement** par un bloc d’interface sur les zones utiles visibles, à 2/4/6 joueurs ; viser au moins **16 pixels de séparation à 1080p** au repos. | Les quatre rectangles communs/proposés, hors plaques, sont séparés des contours manuels et de la réserve centrale pour les neuf couples 2/4/6 × A/B/C. Ce calcul compare des rectangles hypothétiques ; il ne prouve pas le déplacement réel de la main de A. |
| **Plaques** | Aucune plaque sur un visage ; nom lié sans ambiguïté au bon joueur ; ancrage au-dessus de la tête selon D-99. | Cadres hauts compatibles avec les zones de visage relevées. Haut des perruques et voisins hors champ : contrôle distinct encore nécessaire ; pas de garantie au bord. |
| **Révélation** | Toutes les cartes du dernier coup et leurs valeurs restent visibles sur **chaque image** de la révélation, y compris zoom et réduction des animations. Aucun verdict ou rouleau par-dessus. | **Non vérifié** : aucune capture de révélation fournie. La réserve cyan doit être remplacée par l’enveloppe mesurée en mouvement. |
| **Message** | Entier, lisible, une seule place, sans toucher ni le tas ni la main, y compris cartes survolées et sélectionnées. Au moins **16 pixels** entre l’enveloppe de la main et le décor du message à 1080p. | A réserve exactement 16 pixels entre message et main cible ; B et C ont davantage de séparation latérale. **Loupe non vérifiée.** |
| **Lisibilité** | Appliquer D-135 ; tester à 1080p **et** 720p les vrais caractères rendus, les accents et les états indisponibles. Lire l’annonce et le message sans zoom de capture ; contraste cible 4,5:1 pour les textes utiles. | Les textes des annotations ne mesurent pas ceux du jeu. Une simple réduction de 24 px en 1080p à 16 px en 720p échouerait au plancher de D-135 ; prévoir un dimensionnement adapté au petit écran. |
| **Déplacement entre annonce et actions** | Depuis le centre de l’étiquette au centre du panneau : **≤740 px à 1080p** ; du centre de l’étiquette au centre du bouton le plus éloigné : **≤900 px**. À 720p : respectivement ≤493 et ≤600 px. | Valeurs géométriques calculées ci-dessous pour les trois propositions au regard neutre. Ne mesure ni le temps ni la fatigue oculaire. |
| **Compréhension** | Essai exploratoire avec au moins 5 personnes, dont des débutants : au moins 4/5 identifient le poseur, l’annonce à juger et les actions en moins de 3 s sur chaque état stable ; personne ne confond sa préparation avec la dernière annonce. | **Non testé.** Petit essai de diagnostic, pas preuve statistique. |

### Mesure du trajet entre annonce et décision

Distance droite entre centres, par la formule habituelle `√(écart horizontal² + écart vertical²)`. Centre de l’étiquette proposée : **(967,5 ; 686)**. Les centres des boutons suivent les rectangles dessinés, et non les boutons actuels qui restent visibles dessous. La diagonale de l’image est d’environ 2203 pixels ; 740 et 900 représentent environ 34 % et 41 % de cette diagonale. Ce sont des distances sur l’image, **pas des degrés de vision** : la taille physique de l’écran et la distance du joueur ne sont pas connues.

| Composition | Annonce → centre du panneau | Annonce → Douter | Annonce → bouton le plus éloigné | Message → Douter |
|---|---:|---:|---:|---:|
| **A** | 709 px | 720 px | 870 px | 702 px |
| **B** | 709 px | 720 px | 870 px | **1269 px** |
| **C** | 681 px | 688 px | 863 px | **111 px** |

Les trois passent les limites géométriques annonce → actions au regard neutre. B rend surtout plus long le trajet **message → action**, pertinent pour un avertissement qui appelle Douter. C l’améliore beaucoup, au prix d’un panneau plus compact. Le nombre de pixels ne suffit donc pas à désigner le meilleur écran. Si le groupe du tas change de côté pendant un regard tourné, refaire cette mesure au pire emplacement ; ne pas extrapoler les chiffres de la vue neutre.

### Essai en mouvement à prévoir

1. Pour **2, 4 et 6 joueurs**, montrer l’ouverture, son tour sans sélection, le survol de chaque bord de la main, une sélection de 1 puis 4 cartes, le tour adverse, le message long, le refus d’action et la victoire en attente. Tester une main très remplie après ramassage, pas seulement la distribution initiale ; voir RULES §4.2.
2. Pour chaque configuration, vérifier le regard neutre puis **−60°, −30°, +30°, +60°**, et les limites verticales réellement autorisées. Faire aussi un balayage lent continu : deux positions sans collision ne prouvent pas que le passage entre les deux est libre.
3. Révéler **quatre cartes**, suivre leur trajet, le zoom et le ramassage ; refaire avec réduction des animations. Mesurer l’union des surfaces occupées : autrement dit toute la place prise entre le début et la fin. Les mains animées doivent être incluses.
4. À 1080p et 720p, essayer un nom long, le sceau d’ouverture, le plus grand nombre de tas affichable selon RULES, le maintien et la confirmation de défausse. Un décor de rouleau plus large que son texte reste un obstacle.
5. Montrer les planches puis le résultat jouable au propriétaire. **Choix à lui proposer après comparaison : A, bande au-dessus de la main (recommandé) / B, message en bas à gauche / C, message au-dessus des actions.** Cette étude n’enregistre aucune réponse et ne modifie pas DECISIONS.

**Condition de passage :** une composition mérite d’être retenue lorsque ses zones sont lisibles et sans collision pendant ces situations, et que le propriétaire valide son usage en Play. Pour le moment, A est une recommandation de conception étayée par les captures et la recherche ; son comportement en mouvement reste à démontrer.
