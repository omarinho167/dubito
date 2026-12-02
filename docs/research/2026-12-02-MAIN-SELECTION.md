# Main et sélection : lire, choisir et changer ses cartes

## Question

Comment repérer ses cartes, en choisir jusqu'à quatre, puis changer d'avis sans perdre son tour, lorsque la main contient 26 cartes ?

**Recommandation à comparer en prototype : un éventail 3D regroupé par valeur, avec un petit nombre par groupe, la loupe pour ouvrir le groupe et les cartes choisies toujours levées comme en D-140.** L'autre concept proposé utilise deux rangées de cartes et une petite zone de préparation privée. Augmenter seulement le grossissement de la loupe ne règle ni la recherche dans toute la main, ni le remplacement d'une carte.

Recherche du **2 décembre 2026**, limitée à la conception. Les concepts, dimensions, coûts et seuils ci-dessous sont des **propositions à valider**, pas des décisions acquises ni des résultats de tests. Aucun code, asset, image Nano Banana Pro ou autre document n'est produit par cette étude.

Références locales : [RULES §3–§5, §8–§9](../RULES.md), [UX §2–§4 et §8](../UX.md), [DECISIONS D-57, D-88, D-91, D-133 à D-140](../DECISIONS.md), [retours d'interaction](2026-12-02-RETOURS-INTERACTION.md), [zones de l'écran](2026-12-01-UX-ZONES-ECRAN.md). L'étape concernée est la préparation de l'interface en partie, encore à valider en Play dans [ROADMAP, 5.1](../ROADMAP.md).

## Ce que montre le test à 2 joueurs

La [planche de captures Unity](../../art/style/_planches/2026-12-02-main-2-joueurs.png) montre six états de la même situation de départ, avec 26 cartes :

- **Au repos**, les coins sont tellement serrés que la plupart des valeurs sont difficiles à distinguer. On voit une main pleine, mais on ne retrouve pas rapidement ses exemplaires d'une valeur.
- **Sous la loupe**, une carte devient la cible principale et ses voisines s'écartent. La lecture locale progresse ; connaître toute la main exige encore de la parcourir.
- **Quatre cartes choisies** forment un étage haut nettement plus lisible : c'est un acquis à conserver. Cette capture ne démontre pas que toutes les combinaisons de quatre cartes, notamment voisines, restent aussi lisibles.
- **Au refus de la cinquième carte**, le rouleau « 4 cartes maximum » passe devant les cartes déjà choisies. L'explication cache précisément les choix à corriger.
- **Le retrait puis l'ajout** est possible. Le retour d'essai fourni indique toutefois que les 45 secondes se sont écoulées pendant la recherche et que la sélection a été effacée. Les chronos visibles sur des images fixes ne suffisent pas à mesurer le temps du geste ; ce constat vient du déroulement rapporté.

L'objectif est donc double : **voir où sont les valeurs avant de survoler**, puis **atteindre directement une carte choisie pour la retirer**. Le chrono n'est pas à modifier pour compenser une main difficile à utiliser : son fonctionnement reste celui de RULES §5.

### Ce que le code explique déjà

Lecture des six fichiers demandés :

| Fichier | Comportement actuel et conséquence pour la conception |
|---|---|
| [HandFanLayout.cs](../../unity/Assets/Dubito/Presentation/HandFanLayout.cs) | L'arc est plafonné à 42° avec les réglages par défaut ; au-delà d'environ 14 cartes, ajouter des cartes réduit leur espacement. À 26, le pas angulaire est presque deux fois plus petit qu'à 14. C'est une cause géométrique de la compression, pas un manque d'illustrations. |
| [HandOrder.cs](../../unity/Assets/Dubito/Presentation/HandOrder.cs) | La main est déjà triée par valeur, puis par enseigne. Ajouter un bouton « Trier » seul ne résoudrait pas le problème observé. |
| [CardSelection.cs](../../unity/Assets/Dubito/Presentation/CardSelection.cs) | Un clic ajoute ou retire une carte ; une cinquième est refusée sans remplacer les autres. Aucun geste de groupe, remplacement automatique ou historique d'annulation. |
| [InteractionFeedbackLogic.cs](../../unity/Assets/Dubito/Presentation/InteractionFeedbackLogic.cs) | Loupe 122 % sur la cible, 110/104 % sur les voisines ; sélection à +5,5 cm, maximum +6,7 cm avec la loupe. La cible utilise des surfaces stables, une marge de 6 pixels et une stabilisation de 30 ms. |
| [TableCardsView.cs](../../unity/Assets/Dubito/Presentation/TableCardsView.cs) | Cartes réelles de 6,3 × 8,8 cm, sélection inclinée de 9° et éclaircie chaudement, sans contour ni coche persistants. Elles restent dans l'éventail : l'étage haut observé n'est pas une zone de préparation séparée. Les zones de clic tiennent compte de la levée de sélection, mais pas de toute l'animation de loupe. |
| [TableActionPanel.cs](../../unity/Assets/Dubito/Presentation/TableActionPanel.cs) | Échap vide les choix ou ferme la confirmation ; la cinquième passe par le rouleau unique. Inspection possible hors tour, sélection pendant son tour seulement ; attente hôte et confirmation bloquent les modifications. La sélection est remise à zéro notamment quand le joueur n'est plus actif. |

**Attention à l'ancien document de recherche :** D-140 remplace les contours et coches proposés dans « Retours d'interaction ». La loupe est maintenant implémentée ; cette ancienne note décrivait encore son absence. Le présent travail part du code actuel et de D-140.

La capacité à prévoir dépend du **nombre de cartes réellement en main**, pas seulement du nombre de joueurs. À la distribution : 2 joueurs = 26 ; 4 = 13 ; 6 = 8 ou 9, selon RULES §3. Après un ramassage, ces nombres augmentent : tester aussi 40 et 51 cartes. Un essai technique à 52 ne crée aucune nouvelle règle de partie.

## Règles retenues

Principes de présentation proposés ; les règles de jeu restent dans RULES. Les sources S01 à S24 sont détaillées à la fin.

1. **Montrer les valeurs présentes avant le survol**, pour chercher par reconnaissance plutôt que mémoriser un parcours de loupe. [S01]
2. **Trier selon ce qui compte dans le jeu** : valeur dans Dubito ; garder les enseignes comme ordre secondaire stable. [S03, S04 ; RULES §1]
3. **Regrouper les exemplaires sans cacher leur nombre** : c'est la piste Dubito tirée du tri et des regroupements, à tester, pas une recette universelle prouvée. [S03, S08, S09]
4. **Préparer puis confirmer** : sélectionner plusieurs cartes ne doit jamais les jouer immédiatement. [S06, S10, S12 ; UX §4]
5. **Séparer inspection, sélection et engagement**, chacun avec un état reconnaissable. [S14 ; D-140]
6. **Permettre de retirer directement une carte choisie**, sans devoir la retrouver dans la main serrée. [S02, S09 ; UX §4]
7. **À quatre cartes, garder les choix tant que le joueur n'a pas désigné le retrait** ; remplacer la plus ancienne serait une autre convention à faire choisir. [S02 ; UX §4]
8. **Proposer le groupe entier par une commande explicite**, avec refus intégral si l'ajout dépasse quatre ; aucun sous-ensemble choisi en silence. [S09 ; adaptation Dubito]
9. **Offrir les gestes simples avant les gestes rapides** : clic et Échap suffisent ; glisser et double-cliquer ne sont jamais obligatoires. [S02, S15]
10. **Garder les emplacements stables pendant la préparation** ; une carte levée ou retirée ne doit pas faire glisser la prochaine sous le curseur. [S04, S08, S15]
11. **Ne pas confondre une erreur avec un obstacle visuel** : le message et son décor restent hors des cartes, loupe comprise. [S16 ; D-134/D-136]
12. **Réserver du temps à la décision**, en réduisant les gestes de recherche et les animations bloquantes, sans changer le chrono partagé. [S17, S18 ; RULES §5]
13. **Lire la sélection sans dépendre de la couleur** : hauteur et inclinaison D-140 restent visibles sans la lumière chaude. [S19]
14. **Tester les vraies petites résolutions et les mains après ramassage**, puis faire valider l'usage en Play ; les petites mains des autres jeux ne prouvent rien à 26 cartes. [S17, S20, S21 ; D-137]

## Ce que font les jeux de référence

Les pages consultées vont des documentations d'éditeurs aux témoignages. Une notice de conférence n'est pas un visionnage complet ; une critique de joueur n'établit ni la fréquence d'un défaut ni son origine technique. Les interfaces accessibles seulement après lancement n'ont pas été jouées ici.

- **Big Two / President — CardzMania** : les descriptions officielles confirment l'importance des groupes de même valeur et des mains distribuées. Elles ne documentent pas assez le geste de sélection du client pour lui attribuer un double clic ou un remplacement automatique. **À reprendre :** rapprocher visuellement les valeurs identiques ; aucune obligation de jouer honnêtement ou par groupes homogènes dans Dubito. [S05]
- **Tichu — prototype ETH Zürich, 2021** : le créateur décrit un clic sur chaque carte, puis un bouton pour jouer ; son écran distingue main, combinaison sur table et commandes. **À reprendre :** une préparation séparée de la pose. Sa maquette n'est pas une validation à 26 cartes. [S06]
- **Hearts / Spades — CardGames.io** : les pages des jeux proposent « Spread cards », donc un réglage d'étalement. **À reprendre :** traiter l'espacement comme un problème d'usage, pas seulement de décoration. Ces pages ne prouvent pas qu'une même largeur reste lisible à 26 cartes. [S07]
- **Gin Rummy — MobilityWare / Grand Gin Rummy 2** : tri automatique, parfois réglable entre tout trier, trier les combinaisons ou organiser soi-même. GameDuell explique notamment son choix par la rapidité et la prévention des défausses accidentelles. **À reprendre :** rangement automatique utile et prévisible ; éviter un geste de rangement qui pourrait jouer une carte. [S03]
- **Gin Rummy — World of Card Games, 2017** : ajout d'un tri par valeur et placement d'une carte piochée à droite pour la saisir entière ; l'auteur constate aussi des retours négatifs au changement. **À reprendre :** des cibles assez larges, et vérifier les habitudes avant de déplacer automatiquement les cartes. [S04]
- **Rummikub — Accessible Rummikub, projet indépendant de 2026** : organisation par couleur ou nombre, clic de sélection, sélection de groupe, clavier, retour de pièces et annulation avant la fin du tour. **À reprendre :** valeur → groupe → préparation réversible. Ce n'est pas l'application officielle Rummikub ; ne pas copier ses aides de meilleur coup ou ses règles à l'expiration. [S09]
- **Cheat / Bullshit / I Doubt It en ligne** : Wobblox décrit sélection puis confirmation ; OnlineCardGames affiche « Play Selected » et « Sort » pour une sélection de 1 à 4. **À reprendre :** choix privés avant engagement. Les pages ne démontrent ni la qualité d'une grosse main ni une politique de remplacement à quatre ; leurs règles de doute diffèrent de Dubito. [S10]
- **Balatro** : l'analyse de son interface décrit huit cartes par défaut, sélection au clic, tri valeur/enseigne et confirmation séparée ; le forum de 2024 mentionne le clic droit pour tout désélectionner et demande plus de raccourcis. **À reprendre :** choix levés, tri et correction faciles. **À adapter :** le clic droit sert déjà à regarder dans Dubito ; sa petite main et l'absence de chrono ne valident pas notre cas. [S11]
- **Hearthstone** : main limitée à dix cartes dans l'exemple Battlegrounds de son forum, lecture au survol et corrections de texte de survol documentées par Blizzard. Des joueurs signalent encore en 2025–2026 que l'agrandissement mobile ne suffit pas et leur coûte du temps. **À reprendre :** inspection lisible ; vérifier les caractères réellement affichés. Ni les halos « jouables » ni cette capacité de main ne conviennent directement au bluff de Dubito. [S17, S20]
- **Marvel Snap** : le correctif officiel du 12 mars 2024 autorise le retour à la préparation tant que l'adversaire n'a pas terminé son tour. Une ancienne FAQ accessible affirme encore l'inverse. **À reprendre :** une frontière claire entre préparation et engagement ; privilégier le correctif daté pour ce changement. Dubito ne reçoit aucune annulation après envoi par cette comparaison. [S12]
- **Bridge Base Online / PokerStars** : BBO propose confirmation de carte et affichage en images ; PokerStars permet de choisir le dessin des cartes et de couper les animations. **À reprendre :** confort de lecture et prévention des clics involontaires. Le bridge donne une référence de main à treize cartes ; le poker n'est pas une preuve de gestion de 26 cartes personnelles. [S13]
- **Tabletop Simulator / jeux à la première personne** : TTS sépare les zones privées et permet des dispositions en groupes, rangées et espaces laissés après retrait. Liar's Bar fournit une référence de face-à-face 3D, mais sa page officielle ne décrit pas une solution pour 26 cartes. **À reprendre :** cartes physiques, préparation privée et emplacements stables ; ne pas importer le maniement libre de toute une table virtuelle. [S08, S22]
- **UNO PC et UNO! mobile** : les annonces officielles de 2026 présentent une variante à douze cartes de départ et corrigent notamment des commandes affichées au-dessus d'une main. Les avis d'application ouverts parlent surtout de publicités et d'équité ; ils ne permettent pas de conclure sur l'efficacité de la sélection. **À reprendre :** tester les grandes mains et les collisions de commandes. Aucun comportement précis de défilement d'une application actuelle n'est affirmé ici. [S16, S23]

Les notices GDC **Halo Wars 2: A UX Postmortem** et **Immersing a Creative World into a Usable UI** motivent une comparaison de prototypes fondée sur l'usage et les compromis d'immersion. Elles ne fournissent ni espacement de cartes ni durée de sélection à recopier. [S24]

## Propositions pour Dubito

### Cadre commun aux deux concepts

**Les choix existants sont conservés comme référence :** mains visibles D-88 ; loupe D-91 ; aspect D-140 ; sélection souris D-57 ; message unique et disposition D-133 à D-136. Toute évolution décrite ci-dessous reste à faire choisir avant production.

| Besoin | Geste commun proposé |
|---|---|
| Choisir / retirer une carte | Clic gauche sur la carte : elle monte / redescend. Le clic sur sa partie levée fonctionne directement. |
| Changer une carte à la limite de quatre | Cliquer celle qui doit sortir, puis celle qui doit entrer : **deux clics**, sans passage par Jouer. Aucun remplacement automatique de la plus ancienne. |
| Cinquième carte | Les quatre restent ; refus dans le rouleau unique, dont le rectangle ne touche aucune carte. Une formulation telle que « 4 maximum : retire une carte » explique la correction. |
| Vider les choix | Échap ; si une confirmation de Défausser est ouverte, Échap ferme d'abord ce panneau, conformément à UX. |
| Jouer / douter / récapitulatif | **Entrée jouer ; D maintenu douter ; Tab maintenu récapitulatif.** La préparation ne ferme pas la possibilité de douter ; voir RULES §4.2. |
| Clic droit | Toujours maintenir pour regarder ; aucune annulation cachée sur ce bouton. |
| Glisser / double-cliquer | Aucun glissement vers le tas et aucun double clic obligatoire. Cela évite de confondre sélection, rangement et pose. |
| Hors tour / expiration / envoi | Inspection hors tour, sans présélection nouvelle. Expiration : fin de préparation selon le changement de tour ; aucun auto-jeu. Après envoi : choix figés jusqu'à résolution, selon UX et RULES §8. |

**Clavier et annulation détaillée.** Les quatre raccourcis existants restent identiques dans les deux concepts. D-57 interdit actuellement la sélection de cartes au clavier : ne pas ajouter en silence 1–9, flèches ou Espace. Une extension d'accessibilité, à faire approuver séparément, pourrait utiliser flèches pour viser, Espace pour ajouter/retirer, Maj+Espace pour le groupe, et Ctrl+Z pour annuler le dernier changement local. Entrée continuerait à jouer, Tab au récapitulatif ; aucun champ de texte ne laisserait passer ces commandes. Le repère clavier serait un repère de visée distinct de la levée D-140, jamais une coche de sélection. [S09, S15]

Pour les concepts de base, **annuler un choix** signifie le recliquer ; **tout annuler** signifie Échap. Un historique Ctrl+Z ou un bouton « Rétablir » serait une fonction supplémentaire : après expiration, changement de main/siège ou envoi, aucun retour à une ancienne sélection. Même en cas de refus hôte, ne garder que les cartes encore présentes ; aucune commande rejouée automatiquement. [S02, RULES §8]

**La bande de message est une réserve physique d'écran.** À 1080p, reprendre le repère D-136 : rouleau entier dans (670,722)–(1250,788), main complète dans (660,804)–(1260,1044), au moins 16 pixels entre les deux. « Main complète » inclut la loupe au bord, quatre cartes levées, leur inclinaison, badges éventuels et ombres utiles. Le panneau reste en bas à droite et le bas gauche vide. Ces coordonnées viennent de la recherche des zones : **elles sont un point de départ, pas une preuve que les nouvelles dispositions y tiennent**.

La hauteur au repos doit être choisie à partir de la **pose la plus haute**, avec sélection à 5,5 cm et loupe plafonnée à 6,7 cm, puis vérifiée en projection. Ne pas simplement décaler encore de 64 pixels à l'aveugle. Si une carte est coupée en bas, si les valeurs deviennent trop petites ou si le rectangle ne suffit pas, le prototype échoue : revoir le cadrage avec le propriétaire, éventuellement préciser D-136, avant de produire. Faire passer les cartes devant le rouleau cacherait le message et déplacerait le problème.

### 1 — Éventail regroupé par valeur, recommandé

**Image mentale :** on tient toujours ses vraies cartes. Les exemplaires d'une même valeur forment de petits paquets voisins ; on repère immédiatement « les 7, les 8, les Q », au lieu de compter 26 petites tranches.

**Disposition et lecture.** Réserver treize positions dans l'ordre A, 2…10, J, Q, K. Seules les valeurs présentes montrent un groupe ; un emplacement vide laisse un petit espace, sans fausse carte. Dans chaque groupe, les vraies cartes se recouvrent légèrement ; le coin de la carte représentative reste lisible et un petit « ×3 », par exemple, indique le **total possédé dans ce groupe, cartes choisies comprises**. Il n'indique ni un coup déjà joué ni un total de main supplémentaire.

À 1080p, commencer avec une largeur de 600 pixels, soit un budget moyen d'environ 46 pixels par position, bords des cartes compris. C'est une hypothèse de place : la perspective et le « 10 » doivent être testés. À 720p, recomposer la main pour préserver les caractères et les cibles, plutôt que réduire mécaniquement tout à deux tiers. Ne pas ajouter un second ruban A–K qui répéterait les valeurs déjà lisibles.

| Partie | Main proposée au départ |
|---|---|
| **2 joueurs, 26 cartes** | Jusqu'à treize groupes, chacun contenant de une à quatre vraies cartes ; aucun balayage obligatoire de 26 valeurs individuelles. |
| **4 joueurs, 13 cartes** | Même ordre et mêmes positions ; davantage d'espaces vides. Les paires et brelans sont immédiatement repérables. |
| **6 joueurs, 8/9 cartes** | Même présentation, sans agrandir ou recentrer à chaque clic ; les positions apprises restent utiles. |
| **Après ramassage, 40/51 cartes** | Toujours au plus treize groupes de quatre : la largeur ne dépend plus directement du total. Toutes les cartes individuelles restent inspectables. |

**Loupe D-91.** Survoler ouvre le groupe visé et fait apparaître jusqu'à ses quatre coins, avec la cible agrandie et ses voisines légèrement écartées. Aucun clic n'est requis pour lire. Une zone stable propre au groupe permet d'entrer dans cette ouverture ; les quatre cartes deviennent ensuite des cibles stables distinctes. Le code actuel de cible devra être adapté : on ne peut pas seulement laisser les cartes animées se chasser mutuellement sous la souris. Refermer le groupe ne perd aucun choix.

**Choisir, retirer, changer.** Clic sur une carte ouverte pour la lever ; nouveau clic sur cette carte, y compris au-dessus du groupe, pour la retirer. À quatre choix, retirer d'abord la carte voulue, puis cliquer la remplaçante dans le même groupe ou un autre. Les trois autres ne bougent pas. On peut ainsi garder trois cartes honnêtes et changer seulement le bluff, sans recommencer toute la sélection.

**Prendre toute une valeur.** Le petit compte « ×3 » devient une commande souris de groupe avec une zone de clic distincte des cartes. Au survol, son aide dit « Choisir les 3 cartes » ; si tout ce groupe est déjà choisi, elle dit « Retirer ces 3 cartes ». Si seulement une partie est choisie, le clic ajoute les exemplaires manquants **uniquement si l'ensemble tient dans quatre**. Sinon aucun changement, et explication dans le rouleau. Cette commande explicite évite qu'un simple clic sur une carte signifie parfois une carte, parfois tout le groupe. C'est un ajout à UX à approuver ; le clic individuel reste toujours disponible.

**Où vont les choix ?** Ils restent dans leur groupe, **levés de 5,5 cm**, légèrement inclinés et éclairés chaudement, sans contour ni coche. Leurs places de base restent réservées, sans copie fantôme de la face et sans refermer les trous pendant la préparation. Les quatre valeurs choisies doivent rester lisibles même pour quatre exemplaires voisins : la partie haute des cartes sélectionnées reçoit un espacement suffisant, à l'intérieur de l'enveloppe réservée. Si cela exige d'en faire une rangée indépendante, c'est une évolution vers le concept 2, pas un détail gratuit.

**Messages et clavier.** La pose maximale de chaque groupe et des quatre choix reste sous la limite du cadre commun ; le rouleau n'est déplacé ni sur le tas ni à gauche. Entrée, D, Échap et Tab gardent exactement leur rôle. La commande « toute la valeur » est à la souris ; la variante clavier reste séparée et conditionnée à D-57.

**Coût et risques.** Estimation après validation : **14 à 24 heures** de code et intégration, **6 à 10 heures** d'essais et revue. Il faut remplacer la disposition, les cibles de loupe et ajouter la commande de groupe ; réutiliser faces, dos, matériaux et lumière D-140. **0 image Nano Banana Pro nécessaire, 0 nouvel asset externe.** Risques principaux : impression de « paquets » moins naturelle, lecture ambiguë du compte, coins de quatre cartes choisies encore superposés, badges trop petits à 720p. Le compte et sa commande doivent être compréhensibles sans tutoriel supplémentaire permanent.

### 2 — Deux rangées lisibles et quatre places de préparation privées

**Image mentale :** on ouvre davantage sa main pour lire chaque coin, puis les cartes choisies viennent se ranger près d'elle, face à soi, avant de jouer. Cette zone ne correspond pas au tas public.

**Disposition et lecture.** Jusqu'à treize cartes : un éventail plus plat ; au-delà : deux rangées, séparées assez pour lire les coins des deux. Répartir les valeurs dans l'ordre sans couper un groupe entre rangées si possible. À 26, viser environ treize cartes par rangée, avec **seize au maximum** pour éviter qu'un ajustement de groupes déborde. Les positions sont calculées quand la composition de la main change, puis restent fixes pendant les choix.

| Partie | Main proposée au départ |
|---|---|
| **2 joueurs, 26 cartes** | Deux rangées d'environ treize, avec coupure entre deux valeurs ; tous les coins lisibles sans défilement. |
| **4 joueurs, 13 cartes** | Une rangée ; la place de préparation au-dessus reste identique. |
| **6 joueurs, 8/9 cartes** | Une rangée plus courte, avec les mêmes commandes et la même zone de préparation. |
| **Après ramassage, plus de 32 cartes** | Rangées supplémentaires consultables par pages de deux ; commandes de page visibles près de la main, zone de préparation toujours présente. Aucune carte inaccessible, mais toutes les valeurs ne sont plus visibles simultanément : désavantage important à mesurer. |

**Loupe D-91.** Elle garde son rôle d'inspection locale sur une rangée, sans faire monter la rangée basse devant les valeurs de celle du haut. Les zones de clic sont définies avant animation. Sur la préparation, la loupe peut agrandir une carte dans son emplacement ; elle ne la traite pas comme encore présente dans la rangée d'origine.

**Choisir et montrer les choix.** Clic sur une carte : elle rejoint une des quatre places privées au-dessus de la main et sous le rouleau. Son emplacement d'origine reste vide et réservé jusqu'à validation ou annulation. Aucun double exemplaire face visible, aucun total de main décrémenté : elle est toujours en possession du joueur. Les quatre places restent stables ; retirer la deuxième ne fait pas sauter les troisième et quatrième.

Les cartes préparées gardent la lumière chaude et une légère inclinaison de D-140, **sans contour ni coche**. En revanche, la translation vers une rangée autonome modifie le placement actuel D-140 ; son rapport exact à la levée de 5,5 cm doit être choisi. Les mains visibles D-88 doivent encore tenir les cartes restantes, avec une pose plausible. Ce concept exige donc une validation artistique et d'usage plus large que le premier.

**Retirer et remplacer à quatre.** Un clic sur n'importe quelle carte préparée la remet dans sa place réservée. Le clic suivant sur une nouvelle carte remplit la place libre ; aucun besoin de retrouver l'ancienne dans la rangée serrée. Un clic sur une cinquième sans retrait refuse l'ajout. Pas de remplacement de la plus ancienne, ni de glisser obligatoire vers une place occupée.

**Prendre toute une valeur.** Sous le groupe survolé, une petite commande temporaire « Choisir les 3 Q » permet de prendre toute la valeur, même si sa position est sur une autre page. Si tous ses exemplaires sont déjà préparés, la même commande les retire ; si l'ajout dépasserait quatre, refus intégral. Le groupe est seulement développé pour lire et choisir, jamais proposé comme « meilleur coup ». Le double clic ne sert pas à jouer.

**Vider, clavier et messages.** Échap remet tout dans les places réservées ; Entrée joue, D maintenu doute, Tab ouvre le récapitulatif. Les éventuelles pages changent par commandes souris ; pas de détournement de Tab ou des touches de debug. L'extension clavier commune pourrait naviguer entre rangées et préparation avec les flèches, mais seulement après validation d'une évolution de D-57.

La réserve sous le rouleau doit comprendre **les deux rangées, la préparation et la loupe**, donc davantage de hauteur que le concept 1. Essayer de n'exposer que le haut utile des rangées, sans couper les lettres ; tester le rectangle commun avant tout embellissement. Si cette hauteur ne tient pas à 720p, le concept échoue dans D-136 : il exige une autre composition à faire choisir. Le rouleau ne doit jamais être caché par la préparation.

**Coût et risques.** **22 à 36 heures** de code/intégration et **8 à 12 heures** d'essais/revue, hors nouvelle animation éventuelle des mains. **0 image Nano Banana Pro nécessaire** ; conserver cartes et rouleau actuels. Risques : plus de hauteur, aspect « présentoir » moins naturel, confusion préparation/tas, coupure des valeurs entre rangées et coût des pages après ramassage. Les pages gardent de grosses cibles, mais réintroduisent une recherche séquentielle : raison du classement en deuxième.

### Arbitrages à ne pas cacher dans la production

| Variante étudiée | Position proposée |
|---|---|
| Élargir simplement l'éventail actuel | Faible changement de code, mais il faut presque doubler le pas disponible à 26 et encore gérer les ramassages ; insuffisant comme concept complet sans preuve à 720p. |
| Défilement horizontal de la main | Garde de grandes cartes mais masque une partie de l'inventaire et rallonge la recherche ; réserver au repli après ramassage du concept 2. Montrer les bornes et garder les choix visibles hors page. |
| Remplacer automatiquement le premier choix au cinquième clic | Rapide, mais peut retirer une carte que le joueur voulait conserver. Contredit la convention actuelle d'UX §4 ; non recommandé sans choix explicite. |
| Armer une carte « à remplacer », puis cliquer la nouvelle | Évite de passer par trois choix mais ajoute un état à reconnaître. À essayer seulement si le remplacement en deux clics échoue aux critères. |
| Double clic pour toute une valeur | Peu visible, exige une cadence et peut déclencher d'abord le clic simple. Préférer une commande de groupe explicite ; double clic éventuellement en supplément après étude. |
| Glisser directement au tas | Risque de pose involontaire et geste plus exigeant ; conserver la confirmation Jouer. |
| Choisir automatiquement les cartes de la valeur annoncée | Non retenu : l'interface doit aussi faciliter le bluff et les mélanges. Le joueur choisit quelle valeur regrouper ; l'annonce ne pilote pas ses cartes. |
| Préparer pendant le tour adverse / annuler une pose envoyée | Évolution distincte d'UX et, pour l'engagement, à confronter à RULES. Aucun de ces changements n'est nécessaire aux deux concepts. |

**Images de conception :** après choix d'une piste, on pourrait demander **deux maquettes Nano Banana Pro**, chacune montrant les mêmes 26 cartes et les mêmes quatre choix, pour comparer l'allure des deux concepts. Elles seraient des références, pas des preuves de clic ou de lisibilité réelle. Aucun besoin de générer 52 nouvelles faces, badges numériques ou états de sélection ; les lettres et comptes doivent rester rendus par le jeu. Aucun quota ni coût en euros n'est supposé ici.

## Critères mesurables

**Seuils proposés pour Dubito, à faire accepter avant le prototype. Aucun n'a été mesuré par cette recherche.** Protocole exploratoire avec au moins cinq personnes, dont trois découvrant l'interface ; noter chaque résultat individuel, pas seulement une moyenne. Prévoir un court essai d'apprentissage identique, trois mains différentes par taille et alterner l'ordre des concepts. Ne pas utiliser une main mémorisée comme seule démonstration.

**Chaque série comprend 2, 4 et 6 joueurs**, aux résolutions 1920 × 1080 et 1280 × 720, avec les vrais chronos de partie. Les tâches contrôlées emploient des mains connues pour isoler l'interface ; elles ne modifient pas les règles d'une partie normale.

| Mesure | Cible proposée et manière de vérifier |
|---|---|
| **Trouver puis choisir trois cartes d'une valeur présente trois fois** | À 26 cartes : **≤8 s pour au moins 4 personnes sur 5**, sans aide ; à 13 et 8/9 : **≤5 s**. Départ au moment où la valeur demandée est donnée ; arrêt à la troisième sélection correcte, avant Jouer. |
| **Reconnaître sa main au repos** | Sans survol, répondre « combien de Q ? » et repérer une valeur absente : réponse exacte en **≤3 s sur au moins 90 %** de dix demandes par personne. Dans le concept 1, lecture par groupe ; dans le 2, par les coins. |
| **Lire les valeurs** | Toutes les valeurs présentes sont identifiables au repos à 8/9, 13 et 26 cartes ; sous loupe, chaque carte individuelle et son enseigne sont lisibles, y compris aux extrémités. Aucun zoom de capture nécessaire. |
| **Changer à quatre** | À 26 cartes, remplacer une carte désignée parmi quatre par une autre désignée : **deux clics utiles et ≤4 s**, réussite au premier essai sur au moins **90 %** des demandes. Les trois cartes conservées restent identiques. |
| **Choisir toute une valeur** | Groupe de trois : **une commande de groupe**, choix exact en **≤3 s** après repérage. Si l'ajout excède quatre : **0 changement partiel** dans vingt tentatives. |
| **Désélectionner / tout vider** | Chaque carte levée est directement cliquable ; vingt retraits, **0 mauvaise carte retirée**. Échap vide tous les choix en une pression hors confirmation. |
| **Cinquième carte** | Vingt refus : **0 remplacement silencieux**, quatre choix conservés et message entier. Tester aussi le message « retire une carte », sans l'assimiler à un bug de pose. |
| **Lire les quatre choix** | Quatre cartes voisines, quatre mêmes valeurs et quatre valeurs dispersées : au moins 4/5 personnes énumèrent les valeurs et le nombre choisi en **≤3 s**, curseur sorti de la main. |
| **Stabilité de la loupe** | Curseur immobile **2 s** au centre et aux frontières : aucun aller-retour de cible ; clic pendant la transition sur la carte visée, pas sa voisine. Tous les exemplaires d'un groupe restent accessibles. |
| **Messages et disposition A** | **0 pixel de recouvrement** entre rouleau complet et main complète ; viser **16 px de marge à 1080p**, au moins **11 px à 720p**. Aucun recouvrement du tas, des visages ou des mains utiles. Inclure quatre choix + loupe + message de deux lignes + confirmation de Défausser. |
| **Grandes mains après ramassage** | À 40/51 cartes, aucune carte inaccessible ; trouver trois exemplaires en **≤12 s pour 4/5 personnes**. Le concept 1 doit garder ses groupes lisibles au repos ; compter les changements de page et erreurs du concept 2. |
| **Tour et délai** | En partie à 45 s, puis scénario avec **10 s restantes**, choisir trois cartes et en changer une sans délai d'animation imposé. À expiration : **0 pose automatique, 0 restauration au tour suivant**. Identifier clairement la fin de tour. |
| **Confidentialité et réseau** | Depuis un second client : **0 face privée supplémentaire visible**, même dans la préparation et pendant le vol. Envoi/refus/retard hôte ne changent pas les comptes avant l'état accepté ; pas de doublon après clic répété. |
| **Accessibilité et commandes** | D-135 pour les textes d'interface ; valeurs principales visées à **24 px rendus**, comptes à **18 px minimum**, même à 720p. Contraste cible **4,5:1** des textes utiles sur le pire fond. Sélection reconnaissable en gris et son coupé, avec réduction des animations ; Entrée/D/Échap/Tab et clic droit conservent leur rôle. |
| **Regard et mouvements** | Pour **2/4/6**, regard neutre puis −60°, −30°, +30°, +60°, limites verticales réelles et balayage continu ; aucun clic à travers un panneau, aucun message qui traverse la sélection. Refaire en réduction des animations. |

Une mesure en pixels doit porter sur l'image native, pas la planche réduite. La police des cartes fait partie de leur texture : les seuils « 18/24 px » servent à juger leur taille projetée, ils ne changent pas en réglant seulement le texte d'un bouton.

**Choix de conception à présenter après les preuves :** A — groupes par valeur, recommandé / B — deux rangées et préparation privée / C — reprendre la disposition avant de choisir. Une fois la piste retenue, rédiger la fiche de production selon D-120. La présente note ne vaut ni validation visuelle du propriétaire ni autorisation de changer D-57, D-91, D-136 ou D-140.

## Sources

Pages effectivement ouvertes le **2 décembre 2026**. Publications et témoignages retenus dans la période demandée 2016–2026 ; documentations vivantes signalées comme telles. Les dates relatives des centres d'aide ne sont pas transformées en dates exactes. Les liens de forum BBO, BGA et Reddit qui n'ont pas livré leur page complète ne servent pas à établir un comportement. Les avis ne sont pas une étude représentative. Aucun fichier ou visuel externe n'est importé.

- **S01 — Nielsen Norman Group**, Raluca Budiu, [Memory Recognition and Recall in User Interfaces](https://www.nngroup.com/articles/recognition-and-recall/), **15 janvier 2024**. Pourquoi rendre les choix reconnaissables réduit la charge de mémoire.
- **S02 — Nielsen Norman Group**, Maria Rosala, [User Control and Freedom](https://www.nngroup.com/articles/user-control-and-freedom/), **29 novembre 2020**. Corriger, quitter et annuler une préparation.
- **S03 — Aides des éditeurs**, [MobilityWare, Hand Sorting](https://mobilityware.helpshift.com/hc/en/53-gin-rummy/faq/4095-hand-sorting/?p=all) ; [GameDuell, Why can I not manually sort my cards and choose my own melds?](https://gameduell.helpshift.com/hc/en/10-grand-gin-rummy-2/faq/739-why-can-i-not-manually-sort-my-cards-and-choose-my-own-melds/), pages vivantes. Options et raisons du tri automatique ; aucun chiffre de gain de temps indépendant.
- **S04 — World of Card Games**, [sort cards in Gin Rummy](https://worldofcardgames.com/blog/2017/03/sort-cards-in-gin-rummy), **19 mars 2017**. Retour du créateur sur tri, saisie des cartes et réactions au changement.
- **S05 — CardzMania**, [President](https://www.cardzmania.com/President) et [Big Two](https://www.cardzmania.com/BigTwo), pages officielles vivantes. Groupes de valeurs et distribution ; ne documentent pas précisément les gestes du client.
- **S06 — Ian Boschung, ETH Zürich**, [Development of a decentralised communication framework for an online Tichu game](https://pub.tik.ee.ethz.ch/students/2020-HS/SA-2020-37.pdf), **7 janvier 2021**, chapitre 5, pages imprimées 12–13. Texte décrivant sélection puis bouton Jouer et figure de disposition ; PDF textuel consulté, rendu de page indisponible.
- **S07 — CardGames.io**, [Hearts](https://cardgames.io/hearts/) et [Spades](https://cardgames.io/spades/), pages vivantes des jeux, option « Spread cards ». Aucun essai joué de leur interface pendant cette recherche.
- **S08 — Berserk Games**, [Player Hands](https://kb.tabletopsimulator.com/host-guides/player-hands/) et [Zone Tools, Layout Zone](https://kb.tabletopsimulator.com/game-tools/zone-tools/), documentation vivante de Tabletop Simulator. Zones privées, groupes, rangées, écartements et remplissage facultatif des trous.
- **S09 — Hasan Tayem**, [Accessible Rummikub](https://www.rummikub.app/), projet indépendant **2026**, aide intégrée et section clavier/souris. Groupes, sélection, retour et annulation ; pas l'éditeur officiel de Rummikub.
- **S10 — Éditeurs des jeux web**, [Wobblox, Cheat](https://wobblox.com/games/cheat) et [OnlineCardGames, Cheat Card Game](https://www.onlinecardgames.io/cheat-card-game/), pages vivantes, date de publication non affichée. Sélection puis confirmation ; bouton de tri dans le second.
- **S11 — Game Design Lab**, [Controls & Hand-Building Interface: Balatro systems](https://teemo.dev/game-design/balatro/systems/controls-and-hand-building-interface/), analyse secondaire non datée, repères de version 1.0.1o ; [Steam, Keyboard Shortcuts?](https://steamcommunity.com/app/2379780/discussions/0/4293690852337836941/), **mars–décembre 2024**, témoignages ; [page officielle Balatro](https://store.steampowered.com/app/2379780/Balatro/), sortie **20 février 2024**. Les raccourcis de mods évoqués dans le forum ne sont pas attribués au jeu de base.
- **S12 — Second Dinner**, [Patch Notes – Mar 12, 2024](https://marvelsnap.com/patch-notes-mar-12-2024/), **12 mars 2024** ; [ancienne FAQ sur l'annulation](https://marvelsnap.helpshift.com/hc/en/3-marvel-snap/faq/27-can-i-undo-actions-if-i-have-already-ended-my-turn/), page encore accessible mais contradictoire. Le correctif daté décrit explicitement la nouvelle condition.
- **S13 — Aides officielles**, [Bridge Base Online, Help](https://news.bridgebase.com/help/) ; [PokerStars, Table appearance settings](https://www.pokerstars.com/help/articles/table-appearance-feature/232136/), pages vivantes. Confirmation, dessin des cartes et animations selon le client ; aucune preuve de grande main en poker.
- **S14 — Nielsen Norman Group**, Kelley Gordon, [Button States: Communicate Interaction](https://www.nngroup.com/articles/button-states-communicate-interaction/), **25 avril 2025**. Différences entre survol, visée, appui et sélection.
- **S15 — Game Accessibility Guidelines**, [Full list](https://gameaccessibilityguidelines.com/full-list/), guide vivant : cibles larges, commandes simples, éléments stationnaires et alternative aux gestes simultanés.
- **S16 — Snap Finger Click / Ubisoft**, [annonces officielles UNO sur Steam](https://steamcommunity.com/app/470220/announcements/), **17 février et 29 octobre 2026** notamment : mode Big Hands à douze cartes ; correctifs de sélection tactile et de commandes Flex/Play superposées à une main. Le défilement du classement mentionné ailleurs dans cette archive n'est pas du défilement de cartes.
- **S17 — Forum officiel Hearthstone**, [Font Size too small on mobile](https://us.forums.blizzard.com/en/hearthstone/t/font-size-too-small-on-mobile/133921), **août 2024–juin 2026**. Retours directs sur lecture, survol et perte de temps ; réponse du support le 2 juin 2026.
- **S18 — Microsoft**, [XAG 116: Time limits](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/116), guide vivant. Distingue les délais de menus des chronos qui constituent une mécanique ; ne prescrit pas une durée pour Dubito.
- **S19 — Game Accessibility Guidelines**, [Ensure no essential information is conveyed by a fixed colour alone](https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-a-fixed-colour-alone/), guide vivant. Forme, texte ou autre signal en complément de la couleur.
- **S20 — Blizzard et communauté**, [26.4 Patch Notes](https://news.blizzard.com/en-us/article/23957168/26-4-patch-notes), **2023**, actualisation des textes au survol ; [27.2 Known Issues, page 6](https://us.forums.blizzard.com/en/hearthstone/t/272-known-issues/112122?page=6), **septembre 2023**, réponse communautaire mentionnant une limite de dix dans Battlegrounds. Ce témoignage ne décrit pas toutes les variantes et exceptions du jeu.
- **S21 — Microsoft**, [XAG 102: Contrast](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102), guide vivant. Lecture des textes et contraste sur fonds variables. Corps de recommandations accessible malgré le bandeau d'autorisation du site.
- **S22 — Curve Animation**, [Liar's Bar, page officielle Steam](https://store.steampowered.com/app/3097560/Liars_Bar/), sortie **2 octobre 2024**, page évolutive. Face-à-face multijoueur et Liar's Deck ; aucun comportement de sélection à 26 cartes documenté.
- **S23 — App Store**, [UNO! — Ratings & Reviews](https://apps.apple.com/in/app/uno/id1344700142?platform=iphone&see-all=reviews), avis visibles datés notamment **2024** et dates relatives. Consultés pour les retours d'application ; aucune preuve exploitable ici sur le défilement ou la vitesse de sélection, accusations d'équité non retenues comme faits.
- **S24 — GDC 2018**, Max Szlagor, [Halo Wars 2: A UX Postmortem](https://www.gdcvault.com/play/1024961/contactUs) ; Steph Chow, [Immersing a Creative World into a Usable UI](https://www.gdcvault.com/play/1025162/Immersing-a-Creative-World-into). Notices ouvertes uniquement : itération, compromis de commandes et relation entre immersion et usage.
