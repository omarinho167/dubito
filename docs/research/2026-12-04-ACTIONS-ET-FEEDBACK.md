# Actions risquées et retours sobres : Douter, Défausser le tas, Jouer

Comment protéger les actions irréversibles de Dubito (Douter, Défausser le tas, et dans une moindre mesure Jouer) sans ralentir la table, et
quels retours donner à chaque état d'un bouton pour que le jeu paraisse « pro » sans devenir bruyant, dans un jeu de bluff calme et en réseau ?

Recherche du 3–4 décembre 2026 pour l'étude UX/UI complète (D-152, sources anglais et français D-154). Elle **complète** sans les refaire la [recherche des retours d'interaction](2026-12-02-RETOURS-INTERACTION.md) (états, loupe, jauge, sons, coûts) et l'[étude du doute](2026-12-03-DOUTE-ET-MENUS.md) (séquence et points de vue). Les règles restent dans [RULES](../RULES.md) ; ce document propose, il ne décide rien. Image examinée : [05-doute-maintien.png](../../art/style/ui/da7/05-doute-maintien.png).

## Ce qu'on retient

1. **Le maintien de Douter est le bon outil**, et 0,6 s est une durée courte : les guides d'accessibilité visent les maintiens de 2–3 s et plus [A05], Unity règle son maintien par défaut à 0,4 s [A09]. Douter ne peut pas avoir d'« annuler » (il révèle des cartes), c'est exactement le cas où une barrière avant l'action se justifie [A01, A03].
2. **Il faut quand même une alternative au maintien** dans les Options : c'est une recommandation constante (Game Accessibility Guidelines, Xbox, Unity) et des jeux connus l'offrent (Celeste, The Long Dark) [A04, A05, A10, A12].
3. **La confirmation de Défausser doit nommer la conséquence** (« Retirer les 7 cartes du tas »), ne jamais avoir de « Oui » par défaut, et ne pas pouvoir être validée par un double clic ou un Entrée réflexe [A01, A03, A19].
4. **Pas d'annulation après coup** : l'hôte a déjà appliqué l'action pour toute la table. La « zone d'essai » de Dubito, c'est la sélection libre avant confirmation (comme la préparation de Marvel Snap) [A18, A19].
5. **Déclencher au relâchement**, et laisser annuler en sortant du bouton : règle d'accessibilité standard pour Jouer, Défausser et le Oui de confirmation [A05, A06].
6. **Le chrono de l'hôte gagne toujours** : une jauge ou une confirmation ouverte à 0 s n'a aucune valeur ; le client doit le montrer clairement (RULES §8).
7. **En réseau, ne rien prédire qui touche à l'équité** : attendre l'hôte pour la pose, le doute et la défausse ; montrer seulement le geste local [A20, A21]. Au-delà d'environ 1 s d'attente, il faut un signe visible [A02].
8. **Le pire défaut constaté chez les concurrents n'est pas le manque d'effets, c'est l'excès de lenteur** : animations longues et impossibles à passer dans Buckshot Roulette (14 avis négatifs sur 300 lus) et Liar's Bar (5 sur 300), clic sans réponse qui bloque toute la partie [R01–R08].
9. **Le « juice » se dose** : ni zéro ni extrême ; les études de Kao trouvent les deux extrêmes moins bons, et une amplification sans lien clair avec l'action réduit la motivation [A29, A30]. Le contexte compte : un tribunal calme n'appelle pas de rebonds [A24, A25].
10. **Tremblement d'écran et hit-stop : non pour les boutons**, à la rigueur un court temps suspendu avant le verdict. Sakurai lui-même limite le gel quand plusieurs joueurs attendent [A27].
11. **« Réduire les animations » doit couper les mouvements, pas l'information** ; Balatro a dû séparer tremblement et mouvement réduit, et des joueurs réclamaient l'immobilité complète [A07, A13, A14].
12. **Un bouton désactivé sans raison est vécu comme un sabotage** (avis Marvel Snap) : la raison au survol (UX §1.4) est confirmée [R09].
13. **Un retour trop discret crée le doute** : « les cartes bougent à peine quand je clique, je ne sais pas ce qui se passe » (avis Balatro) : la sélection D-140 « nettement plus haut » va dans le bon sens [R11].

## Constats sourcés

### 1. Protéger une action : maintien, double clic, confirmation, annulation

- **Confirmation modale** : utile seulement pour les actions graves ; utilisée trop souvent, on clique sans lire. Elle doit dire précisément ce qui va se passer, avec des boutons qui portent le nom de l'action, et sans réponse « Oui » par défaut. L'annulation après coup reste la meilleure solution quand elle est possible [A01]. Même conseil chez Smashing Magazine : titre et bouton qui nomment l'objet et le nombre, pas « Êtes-vous sûr ? » [A03]. *Preuve : synthèses d'experts UX, non spécifiques au jeu.*
- **Annulation (undo)** : Marvel Snap permet de revenir à la préparation tant que l'adversaire n'a pas fini son tour, car les tours y sont simultanés [A18]. Sur Board Game Arena, les développeurs autorisent l'annulation d'un mauvais clic, pas d'un coup délibéré, et plusieurs jeux y ont ajouté une **préférence par joueur** : confirmation immédiate, compte à rebours ou rien [A19]. *Préférences de développeurs, discussion de 2020.* Pour Dubito, une annulation après acceptation est impossible (cartes révélées, tour passé) ; une fenêtre d'annulation avant envoi retarderait chaque action et mangerait le chrono : non retenu.
- **Maintien pour valider** : les guides d'accessibilité acceptent un « appui long de moins de 3 s » comme alternative et ne qualifient de prolongé qu'un maintien de 2–3 s ou plus [A05]. La base familiale d'accessibilité compte un maintien comme contrainte à partir d'**une seconde** [A15]. Unity fixe 0,4 s par défaut pour son interaction Hold, avec les phases début / exécution / annulation et un pourcentage de progression lisible [A08, A09]. Celeste utilise justement un maintien pour la remise à zéro des commandes, une action destructrice de menu [A12]. *Preuve convergente.*
- **Double clic** : non retenu. Unity considère deux appuis comme une seule intention s'ils arrivent dans un délai court (0,75 s par défaut pour le multi-appui) [A09] : un double clic involontaire sur Défausser puis sur un Oui placé au même endroit validerait sans lecture. Les guides demandent aussi d'éviter les entrées rapides répétées [A04, A05].
- **Activation au relâchement** : l'action se déclenche quand on relâche le bouton de la souris, et glisser hors du bouton avant de relâcher annule [A05, A06]. Le maintien est couvert par le même principe : relâcher avant le seuil annule [A06].
- **Rendre la fin de tour difficile à rater** : un joueur de Faeria terminait son tour par erreur parce que le repère « unité encore active » était un halo trop pâle ; un joueur daltonien demande un changement de **forme**, pas seulement de couleur [A17]. Hearthstone fait briller en vert le bouton Fin de tour quand il ne reste rien à faire [A16]. *Témoignages isolés, mais cohérents avec XAG 103 déjà cité.*

### 2. Accessibilité du maintien

- Game Accessibility Guidelines : maintenir demande beaucoup plus de capacité motrice qu'appuyer ; offrir une bascule ou un mode automatique, au choix du joueur (niveau intermédiaire) [A04].
- Xbox XAG 107 : éviter les actions qui exigent un maintien long avant d'être prises en compte ; sinon offrir une option moins exigeante. Exemple cité : The Long Dark convertit tous les « appuyer et maintenir » en simples appuis [A05].
- Unity (blog FR, 2026) : éviter de faire maintenir longtemps, sinon proposer « un interrupteur au lieu d'un maintien » ; l'accessibilité ne rend pas le jeu plus facile [A10].
- Celeste 1.4 : « Grab Mode » permet d'utiliser la prise comme bascule ; le Crouch Dash existe en mode Appui ou Maintien [A12].
- Les consoles offrent aussi des options système (« Réduire les animations » sur PS5), signe que les joueurs attendent ces réglages [A11].

### 3. Chrono, latence et double action

- **Seuils de temps de réponse** : 0,1 s paraît instantané, 1 s garde le fil de la pensée, au-delà d'1 s il faut montrer que le système travaille [A02]. D-138 prévoit déjà « Jouer… » après 150 ms ; ce seuil est plus prudent que nécessaire, à garder.
- **Prédire ou attendre** : Duolingo prédit les petites actions mais attend le serveur pour tout ce qui touche à l'argent ou à l'équité [A20]. L'article de 2005 de Shelley et Katchabaw réserve l'exécution optimiste aux résultats prévisibles **et récupérables**, et rappelle que retarder la présentation pour la synchroniser coûte du temps [A21]. Un doute n'est ni prévisible ni récupérable.
- **Ce qui casse chez les concurrents** :
  - Buckshot Roulette : on clique sur un objet, le curseur disparaît, rien ne se passe et toute la partie attend le joueur bloqué (avis de janvier, juillet et novembre 2026) [R04, R05, R06].
  - Liar's Bar : quand un joueur part au mauvais moment, les mains se figent pour tout le monde [R07].
  - *Ce sont des bugs, pas des choix de design, mais ils montrent qu'un état « en attente » sans sortie est ce que les joueurs punissent dans leurs avis.*
- **Le chrono comme objet visible** : Hearthstone fait apparaître une mèche qui brûle à travers le plateau pendant les 20 dernières secondes, et raccourcit le tour suivant d'un joueur inactif [A16]. Dans un jeu de bluff, Coup sur Board Game Arena garde un compte à rebours de validation « pour l'esprit du bluff » [A19].

### 4. Juice, tremblement, hit-stop : doser

- **Origine** : « Juice It or Lose It » (Jonasson et Purho, 2012) et « The Art of Screenshake » (Nijman) montrent qu'une série de petits ajouts change la sensation d'un jeu ; l'article de Game Developer sur Nijman ne détaille que deux des 30 réglages (dont le tremblement d'écran) [A26]. Swink décrit le polish comme ce qui vend la physique propre du monde, à limiter aux effets qui transmettent la sensation voulue [A22].
- **Contre-courant** : Folmer Kelly (GDC Europe 2014) rappelle qu'un effet qui ignore le contexte (rebond sur une surface dure) peut nuire à l'immersion [A24, A25].
- **Mesures** :
  - Kao (2020, 3 018 joueurs) : les versions sans juice et avec juice extrême sont toutes deux moins bonnes que les niveaux moyen et élevé. Lu à travers Fabre et al., l'article original n'a pas pu être ouvert [A30].
  - Kao et al. (CHI 2024, 1 699 joueurs) : une amplification de retour mal reliée à la réussite **réduit** la motivation ; l'effet tient au lien clair action → résultat [A29].
  - L'étude de synthèse de Pichlmair et Johansen voit le juice comme un moyen de clarté et d'importance d'un événement [A28].
- **Hit-stop** : Sakurai le définit comme un court gel des deux protagonistes pour marquer l'impact, plafonné, et l'évite quand d'autres joueurs attendent [A27].
- **Lenteur, la vraie plainte** : sur 300 avis négatifs « les plus utiles » de Buckshot Roulette, 14 se plaignent d'animations lentes ou impossibles à passer (« laissez-moi appuyer sur Espace »), et un joueur demande un chrono de tour réglable par l'hôte [R01, R02, R03]. Dans Liar's Bar, 5 avis sur 300, dont l'animation de 6 s pour poser une balle répétée pour chaque joueur [R08]. *Lecture manuelle par mots-clés, pas un comptage statistique.*

### 5. Réduire les animations

- WCAG 2.3.3 : toute animation déclenchée par une interaction doit pouvoir être coupée sauf si elle est essentielle ; on peut respecter le réglage du système ou offrir son propre réglage [A07].
- Balatro : les joueurs sujets au mal des transports ont demandé dès février 2024 de couper le balancement des cartes ; couper le tremblement ne suffisait pas, et ils ont réclamé une immobilité totale et des options séparées [A14]. La mise à jour 1.0.1 (avril 2024) a ajouté « Reduced Motion », qui retire le fond tournant et le mouvement des cartes [A13].
- Celeste a ajouté un tremblement à 50 % et en a fait la valeur par défaut [A12].

### 6. États, sons, clarté

- **Désactivé sans explication** : sur Marvel Snap, un joueur de 1 700 h décrit un bouton Retraite « mystérieusement désactivé » comme un sabotage [R09].
- **Raccourcis et annulation** : un autre regrette qu'annuler son tour demande plusieurs menus et confirmations, sans raccourci [R10].
- **Retour trop discret** : sur Balatro, un débutant ne comprend pas ce qui se passe quand les cartes bougent « à peine » au clic [R11] ; un autre avis, pourtant négatif, salue que « tout s'enclenche et claque » de façon satisfaisante [R12].
- **Interaction directe** : sur Liar's Bar, un avis reproche de ne pas pouvoir cliquer directement sur les cartes et de devoir passer par des touches arbitraires [R13]. Cela conforte la sélection à la souris de D-57.
- **Couleur seule** : sur Buckshot Roulette, un joueur demande un crâne sur les cartouches réelles parce que le rouge ne lui suffit pas [R04].
- **Sons d'interface** : un guide de 2026 recommande des sons de survol très courts et plus discrets que ceux de confirmation et d'erreur. La confirmation y est consonante, l'erreur sourde ou dissonante sans être agressive ; de légères variations évitent la lassitude, et chaque action garde un son fixe [A31]. *Avis d'un seul auteur, cohérent avec la recherche du 2 décembre.*

### 7. Lecture de l'image 05 (maintien de Douter)

Ce qui marche :

- trois boutons de matière et de taille proches, Défausser porte « 7 cartes » ;
- la jauge reste dans le bouton, sous le libellé, et « Maintenir » est écrit ;
- le chrono « 31 s » reste près du pupitre.

À surveiller :

- la jauge est fine et beige sur bordeaux : vérifier son contraste et sa lisibilité à 720p ;
- aucun rappel de touche (D, Entrée) n'est visible, alors que D-135 prévoit ce rappel pendant les 3 premiers tours ;
- le parchemin clair de Jouer est l'élément le plus voyant : c'est logique pour l'action la plus fréquente, mais il ne doit pas inciter à cliquer pendant un maintien de Douter.

## Conséquences pour Dubito

1. **Garder le maintien de Douter à 0,6 s** (UX §4), clavier D et souris identiques, une seule charge à la fois. Relâcher, sortir du bouton, Échap, perte de focus ou fin du droit de douter **annulent** (déjà dans la recherche du 2 décembre). Ne pas descendre à 0,4 s : Dubito n'a pas d'urgence d'action, et la protection prime. [A05, A08, A09]
2. **Option « Douter sans maintien »** dans Options (UX §6) : un clic ouvre une confirmation à côté du bouton, avec « Douter de Hugo » et « Annuler », sans délai maximal entre les deux clics. Recommandée plutôt qu'une durée de maintien réglable, plus simple à expliquer. **À arbitrer : UX §4 et §6** (ajout d'un réglage). [A04, A05, A10, A12]
3. **Confirmation de Défausser, forme précise** :
   - **Texte** : titre « Défausser le tas ? », avec la conséquence « 7 cartes retirées du jeu, ton tour passe ».
   - **Boutons** : « Retirer les 7 cartes » et « Garder le tas ».
   - **Pas de défaut sur la validation** : Entrée ne valide pas cette confirmation, alors qu'il reste « Confirmer Jouer » ailleurs ; Échap annule.
   - **Placement** : le bouton de validation ne doit pas se trouver sous le curseur du premier clic, pour qu'un double clic ne vaille pas confirmation.
   - **Délai d'armement** : ignorer un clic sur la validation dans les 250 ms qui suivent l'ouverture (valeur de départ à tester).

   Ces choix précisent la « confirmation légère » d'UX §4 sans la changer. [A01, A03, A09, A19]
4. **Pas d'annulation après acceptation, pas de délai « annuler l'envoi »**. La préparation (sélection, valeur d'ouverture) reste librement modifiable jusqu'au clic ; c'est notre équivalent de la préparation de Marvel Snap. [A18, A20, A21, RULES §4.2 et §8]
5. **Déclenchement au relâchement pour Jouer, Oui et Défausser**, appui visible dès l'enfoncement, sortie du bouton = annulation (déjà esquissé le 2 décembre, à inscrire dans la fiche). Pour Entrée : un seul envoi par appui, la répétition automatique du clavier est ignorée. [A05, A06]
6. **Chrono pendant un maintien ou une confirmation** :
   - le chrono **continue** et reste affiché près du pupitre ;
   - à partir de 10 s, l'alerte existante s'applique aussi à la confirmation ouverte ;
   - à 0 s côté hôte, la confirmation se ferme et la jauge se vide, avec le message « Temps écoulé : tour de [nom] sauté » ;
   - si une action partie juste avant est refusée, le message dit « Trop tard : le temps était écoulé », jamais une erreur générique.

   Ne rien prédire localement. [A16, RULES §5 et §8, UX §5]
7. **Une seule commande en vol** :
   - chaque envoi porte un numéro de demande et l'hôte ignore les doublons ;
   - envoyer Jouer annule un maintien de Douter en cours ;
   - ouvrir la confirmation de Défausser annule le maintien ;
   - maintenir D pendant une confirmation ouverte ne fait rien.

   C'est une piste d'implémentation pour la phase réseau, pas un changement de règle. [A02, A20, R04–R06]
8. **Attente graduée** :
   - moins de 150 ms : rien d'autre que l'appui ;
   - 150 ms : « Jouer… » sur le bouton (D-138) ;
   - 1 s : « Réponse de l'hôte attendue… » dans le rouleau (seuil abaissé de 2 s à 1 s, à tester) ;
   - au-delà d'un délai de sécurité (point de départ 5 s), redemander l'état complet à l'hôte et réafficher les boutons selon cet état, sans jamais renvoyer l'action automatiquement.

   But : ne jamais laisser un joueur bloqué avec un bouton mort comme dans Buckshot Roulette. [A02, R04–R06]
9. **Tableau des états de bouton recommandés** (complète D-138 ; les valeurs d'échelle et de durée viennent de D-138 et de la recherche du 2 décembre, les autres sont des points de départ) :

| État | Ce que le joueur voit | Texte / aide | Son (étape 5.2) | Animations réduites |
|---|---|---|---|---|
| Masqué (hors tour) | Pupitre absent, l'annonce publique reste lisible (UX §3). | Aucune. | Aucun. | Identique. |
| Repos disponible | Matière pleine (D-151), libellé net. Douter : liseré fixe quand on peut douter. | « Douter · maintenir » toujours écrit (D-135). | Aucun. | Identique. |
| Survol | 102 %, liseré ivoire 2 px, 90 ms. | Aide courte après 300 ms (raccourci, effet). | Facultatif, très discret, désactivé par défaut. | Liseré seul, pas d'échelle. |
| Focus clavier (si navigation activée plus tard) | Double cadre clair/sombre 2 px, distinct du survol. | Même aide. | Aucun. | Identique. |
| Appui | 97–98 %, voile 10–12 %, 50 ms ; déclenchement au relâchement. | — | Clic mat de la matière (laiton / cire / bois). | Voile seul. |
| Maintien (Douter) | Jauge continue 0→100 % en 600 ms dans le bouton, rail contrasté ≥ 4 px à 720p. Annulation : vidage immédiat. | « Maintenir… » puis « Doute envoyé ». | Contact de cire au début, petit sceau au seuil (= envoyé, pas « gagné »). | Jauge conservée (information essentielle, WCAG 2.3.3). |
| Désactivé | Assombri mais lisible (contraste ≥ 3:1), jamais de pulsation ni de survol « cliquable ». | Raison au survol : « Interdit : Léa attend sa victoire »… Jamais sans raison. | Aucun au survol ; toc sourd seulement si on clique. | Identique. |
| En attente (envoyé) | Tous les boutons bloqués ; après 150 ms, « Jouer… » et sablier fixe sur le bouton d'origine. | À 1 s : « Réponse de l'hôte attendue… ». | Aucun (pas de son de succès avant l'hôte). | Sablier fixe, sans rotation. |
| Refusé | Repère barré 180 ms sur le bouton, état reçu réaffiché, sélection revalidée. | Raison concrète : « Trop tard : le temps était écoulé », « La partie a changé ». | Toc sourd bref, au plus un toutes les 300 ms. | Repère barré sans mouvement. |
| Accepté | Le bouton disparaît avec le pupitre, l'effet public prend le relais : cartes vers le tas, révélation, défausse. | L'annonce publique apparaît. | Son de l'événement (papier, retournement), pas du bouton. | Effet appliqué directement. |
| Expiré (chrono à 0) | Confirmation fermée, jauge vidée, pupitre masqué. | « Temps écoulé : tour de [nom] sauté ». | Fin de l'alerte des 10 s. | Identique. |

10. **Ne jamais allonger un tour pour embellir** :
    - les effets de bouton sont locaux et ne retardent pas l'envoi ;
    - la seule cérémonie reste la révélation (UX §5), avec une durée totale à mesurer, environ 3 s ;
    - aucune animation de pose ou de ramassage ne doit dépasser ce que la table attend ;
    - tester le temps cumulé d'une manche à 6 joueurs : c'est la plainte n°1 des concurrents.

    [R01–R03, R08, A27]
11. **Pas de tremblement d'écran ni de hit-stop au clic**. Pour le verdict, un **temps suspendu** de 150–250 ms entre la dernière carte retournée et le mot « Menti » / « Vrai » est l'équivalent sobre d'un hit-stop, à essayer. Un éventuel coup de marteau peut faire vibrer la table, mais pas la caméra du joueur. Rien de tout cela ne doit dépendre du bouton maintenu. [A24, A25, A27, A29, A30]
12. **« Réduire les animations » couvre tout le mouvement non essentiel** : pulsation de Douter, échelles, trajets, rapprochement de caméra. Il garde la jauge, les textes, les faces révélées et le verdict. L'option est prise en compte **dès le premier lancement** et rappelée sur l'écran Options. Une option distincte « Mouvements de caméra » n'est utile que si la révélation garde un rapprochement. [A07, A13, A14, UX §8]
13. **Pulsation de Douter (UX §3)** : la garder lente et de faible amplitude, et seulement quand on peut douter. Ajouter un repère de forme fixe (liseré, icône), pour que l'information ne repose ni sur la couleur ni sur le mouvement. **À arbitrer légèrement : UX §3**, en remplaçant « pulsation » par « liseré fixe + pulsation facultative », si le test montre que la pulsation pousse à douter ou fatigue. [A17, A29, R04]
14. **Rappels de touches** : afficher « D » et « Entrée » sur les boutons pendant les 3 premiers tours (D-135) dans les prochaines maquettes, car ils manquent sur l'image 05. Associer à Défausser un raccourci seulement avec la même confirmation ; sinon pas de raccourci. [R10, D-135]
15. **Sons, quand l'étape 5.2 arrive** :
    - survol muet par défaut ;
    - les gestes qui engagent (appui, seuil de Douter) ont un son de matière ;
    - le refus a un son sourd ;
    - les événements publics (pose, retournement, verdict) ont les sons les plus présents ;
    - chaque action garde un son fixe, avec de légères variations seulement pour les sons répétés (cartes).

    Cela complète le tableau des sons du 2 décembre. [A31]

## Incertitudes à tester en playtest

- **Durée du maintien** : 0,6 s gêne-t-elle les joueurs pressés en fin de chrono ? Combien de maintiens sont relâchés trop tôt involontairement ? Mesurer les relâchements entre 300 et 590 ms.
- **Doute en deux clics** : la confirmation de l'option « Douter sans maintien » est-elle validée par réflexe, comme le craint NN/g [A01] ? Comparer avec le maintien sur 5 personnes.
- **Défausser** : le délai d'armement de 250 ms et le placement du bouton de validation empêchent-ils les doubles clics sans gêner ? Compter les défausses regrettées (« je ne voulais pas »).
- **Indice de bluff par le temps** : la durée d'hésitation avant d'agir est publique (chrono). Le maintien lui-même est privé ; vérifier qu'aucun signe public (geste de personnage, son entendu par les autres) ne trahit un doute en cours avant l'acceptation par l'hôte.
- **Seuils d'attente** (150 ms, 1 s, 5 s) avec une latence simulée de 100, 300 ms et 2 s entre deux PC via Steam.
- **Temps suspendu avant le verdict** : est-il perçu comme du suspense ou comme un ralentissement ? Comparer 0, 150 et 250 ms.
- **Durée d'une manche à 6 joueurs** avec toutes les animations, puis la même avec « Réduire les animations » : l'écart est-il remarqué ?
- **Pulsation de Douter** : pousse-t-elle à douter plus souvent ? Comparer avec un liseré fixe seul.
- **Lisibilité de la jauge** (beige sur bordeaux, image 05) à 720p, en niveaux de gris et en pleine lumière de lampe.

## Sources

Consultées les 3 et 4 décembre 2026. Reddit, demandé dans la mission, n'a pas pu être ouvert : accès refusé depuis cet outil. Les communautés retenues sont donc les avis et discussions Steam, le forum de Board Game Arena et le forum de Faeria. Les pages consultées sur Destiny 2, Overwatch 2, Apex Legends, Hades et Fortnite n'ont rien donné de vérifiable sur le maintien et ne sont pas utilisées.

**Méthode des avis Steam** : l'adresse JSON publique `appreviews` renvoyait vers l'accueil du magasin. Les avis ont donc été lus sur les pages publiques « avis négatifs » de la communauté Steam, triés par utilité : 300 en anglais par jeu, et 60 à 100 en français. Ils ont été lus pour Liar's Bar (3097560), Buckshot Roulette (2835570), Balatro (2379780) et Marvel Snap (1997040), puis filtrés par mots-clés (*misclick, accidentally, hold, button, unresponsive, lag, animation, slow, skip*, *bouton, clic*). Peu de résultats en français. Une date sans année désigne 2026.

### Professionnels et documentation

- **A01** — Jakob Nielsen, NN/g, [Confirmation Dialogs Can Prevent User Errors](https://www.nngroup.com/articles/confirmation-dialog/), 18 février 2018, revu le 7 août 2026. Quand confirmer, accoutumance, texte précis, pas de Oui par défaut, préférer l'annulation.
- **A02** — Jakob Nielsen, NN/g, [Response Times: The 3 Important Limits](https://www.nngroup.com/articles/response-times-3-important-limits/), 1993, mis à jour en 2014. Seuils 0,1 / 1 / 10 s et retours associés.
- **A03** — Victor Ponamariov, Smashing Magazine, [How To Manage Dangerous Actions In User Interfaces](https://www.smashingmagazine.com/2024/09/how-manage-dangerous-actions-user-interfaces), 27 septembre 2024. Libellés d'action, saisie de confirmation, annulation ; ne traite pas du maintien.
- **A04** — Game Accessibility Guidelines, [Avoid / provide alternatives to requiring buttons to be held down](https://gameaccessibilityguidelines.com/avoid-provide-alternatives-to-requiring-buttons-to-be-held-down/), non daté. Bascule au choix du joueur, niveau intermédiaire.
- **A05** — Microsoft, [Xbox Accessibility Guideline 107: Input](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/107), version archivée datée du 13 novembre 2026. Maintien prolongé (2–3 s), alternatives, activation au relâchement, The Long Dark.
- **A06** — W3C, [Understanding SC 2.5.2 Pointer Cancellation (WCAG 2.2)](https://www.w3.org/WAI/WCAG22/Understanding/pointer-cancellation.html), document évolutif. Relâchement, annulation, inversion au relâchement.
- **A07** — W3C, [Understanding SC 2.3.3 Animation from Interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html), document évolutif. Couper les animations non essentielles, troubles vestibulaires.
- **A08** — Unity, [Input System 1.11 — Interactions](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.11/manual/Interactions.html), 2024. Phases du Hold, `GetTimeoutCompletionPercentage`.
- **A09** — Unity, [Input System 1.11 — InputSettings](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.11/api/UnityEngine.InputSystem.InputSettings.html), 2024. Valeurs par défaut : maintien 0,4 s, appui 0,2 s, délai de multi-appui 0,75 s.
- **A10** — Unity, [Bases de l'accessibilité : comment rendre votre jeu plus accessible](https://unity.com/fr/blog/video-game-accessibility-basics), page datée du 20 octobre 2026 (source française). Éviter maintiens, appuis répétés et simultanés ; interrupteur au lieu de maintien.
- **A11** — PlayStation, [Paramètres d'accessibilité PS5](https://www.playstation.com/fr-be/support/hardware/ps5-accessibility-settings/), non daté (source française). Option système « Réduire les animations ».
- **A12** — Maddy Makes Games, [Celeste v1.4.0.0 Changelog](https://maddymakesgamesinc.itch.io/celeste/devlog/237097/v1400-changelog), 29 mars 2021. Prise en bascule, Crouch Dash appui/maintien, maintien pour réinitialiser les commandes, tremblement à 50 % par défaut.
- **A13** — Andy Robinson, VGC, [Balatro's first major update…](https://www.videogameschronicle.com/news/balatros-first-major-update-tweaks-difficulty-adds-new-joker-types), 8 avril 2024. Notes de version 1.0.1 : option « Reduced Motion ».
- **A15** — Family Gaming Database, [Balatro — accessibility](https://www.familygamingdatabase.com/accessibility/Balatro), dates relatives seulement. Critère : un maintien compte à partir d'une seconde ; tremblement désactivable.
- **A16** — Hearthstone Wiki, [Gameplay](https://hearthstone.wiki.gg/wiki/Gameplay), wiki communautaire évolutif. Fin de tour qui s'illumine, tours de 75 s, mèche des 20 dernières secondes, tour raccourci après inactivité.
- **A20** — Xuanji Li, Duolingo Engineering, [Frontend prediction](https://blog.duolingo.com/frontend-prediction/), 15 avril 2026. Prédire les actions légères, attendre le serveur pour l'équité.
- **A21** — G. Shelley et M. Katchabaw, [Patterns of Optimism for Reducing the Effects of Latency in Networked Multiplayer Games](https://www.csd.uwo.ca/~mkatchab/pubs/futureplay2005.pdf), FuturePlay 2005. Optimisme seulement pour des résultats prévisibles et récupérables ; coût d'un délai de présentation.
- **A22** — Steve Swink, Game Developer, [Game Feel: The Secret Ingredient](https://www.gamedeveloper.com/design/game-feel-the-secret-ingredient), 23 novembre 2007. Polish limité aux signes qui vendent la physique voulue.
- **A24** — Game Developer, [Video: Indies, resist the urge to 'juice it or lose it'](https://gamedeveloper.com/design/video-indies-resist-the-urge-to-juice-it-or-lose-it-), 17 octobre 2014. Folmer Kelly : le contexte avant l'effet.
- **A25** — GDC Vault, [Don't Juice It or Lose It](https://gdcvault.com/play/1020861/Don-t-Juice-It-or), GDC Europe 2014, notice seule. Polish contraire au contexte.
- **A26** — Game Developer, [Vlambeer co-founder shares advice on building better action games](https://gamedeveloper.com/design/vlambeer-co-founder-shares-advice-on-building-better-action-games), date non affichée (conférence de 2013 selon d'autres sources). « The Art of Screenshake », 30 petits réglages dont deux seulement sont cités.
- **A27** — Source Gaming, [Thoughts on Hitstop (chronique Famitsu de Sakurai, vol. 490-491)](https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/), 11 novembre 2015, traduction de fan. Gel plafonné ; éviter quand d'autres joueurs attendent.
- **A28** — M. Pichlmair et M. Johansen, [Designing Game Feel. A Survey](https://arxiv.org/abs/2011.09201), arXiv, 18 novembre 2020. Le juice comme clarté et importance d'un événement.
- **A29** — D. Kao, N. Ballou, K. Gerling, H. Breitsohl, S. Deterding, [How does juicy game feedback motivate?](https://spiral.imperial.ac.uk/entities/publication/253c32f5-d124-4a23-88b5-9aaaf114608d), CHI 2024, mai 2024. L'amplification réduit la motivation si le lien avec la réussite manque.
- **A30** — É. Fabre et al., [Juicy Text](https://arxiv.org/html/2512.13695), ICMI 2024, version arXiv du 3 novembre 2025. Cite Kao 2020 (*Entertainment Computing* 34) : un juice excessif dégrade l'expérience. L'article de Kao n'a pas pu être ouvert (403).
- **A31** — Kuba Rogut, SFX Engine, [Best Practices for Game UI Sounds](https://sfxengine.com/blog/best-practices-for-game-ui-sounds), 2 février 2026. Hiérarchie survol / confirmation / erreur, familles de sons ; avis d'un seul auteur.

### Communautés

- **A14** — Steam, Balatro, [Graphics setting request](https://steamcommunity.com/app/2379780/discussions/0/4201364375109001844), à partir du 5 février 2024. Nausées, balancement à couper, demandes d'options séparées et d'immobilité totale.
- **A17** — Forum Faeria, [I keep ending my turn when creatures can act!](https://boards.faeria.com/t/i-keep-ending-my-turn-when-creatures-can-act-can-the-sfx-be-improved/1572), 21–22 septembre 2016. Fins de tour involontaires, repère trop pâle, forme plutôt que couleur.
- **A18** — Out of Games, [Marvel Snap's latest patch adds… Undo End Turn](https://outof.games/news/7156-marvel-snaps-latest-patch-adds-graveyard-viewing-undo-end-turn-balance-changes-and-more/), date relative (environ début 2024). Retour à la préparation tant que l'adversaire n'a pas fini.
- **A19** — Forum Board Game Arena, [End Turn button and BGA guidelines](https://forum.boardgamearena.com/viewtopic.php?p=66646), juillet–août 2020. Annulation des mauvais clics, préférences de confirmation, compte à rebours de Coup, second clic dans Hive.

### Avis Steam négatifs (lus le 3 décembre 2026)

- **R01** — Buckshot Roulette, [avis du 20 janvier 2025](https://steamcommunity.com/id/RodsDesk/recommended/2835570/). « Laissez-moi passer les longues animations avec Espace. »
- **R02** — Buckshot Roulette, [avis du 29 mars 2026](https://steamcommunity.com/id/menansdead/recommended/2835570/). Trop lent ; impossible d'accélérer ou de passer les animations.
- **R03** — Buckshot Roulette, [avis du 25 septembre 2026](https://steamcommunity.com/profiles/76561198928105878/recommended/2835570/). Demande un chrono de tour réglable par l'hôte.
- **R04** — Buckshot Roulette, [avis du 20 juin 2024](https://steamcommunity.com/profiles/76561198818892117/recommended/2835570/). Mauvais clics sur un objet sans pouvoir le reposer ; rouge insuffisant, propose un crâne ; rythme lent.
- **R05** — Buckshot Roulette, [avis du 24 janvier 2026](https://steamcommunity.com/id/NateDawg_lost_the_game/recommended/2835570/). Clic sur un objet, curseur disparu, partie bloquée pour tous.
- **R06** — Buckshot Roulette, [avis du 13 juillet 2026](https://steamcommunity.com/id/LarFra/recommended/2835570/). À son tour, sélectionner ne fait rien ; la partie ne répond plus.
- **R07** — Liar's Bar, [avis du 19 mars 2025](https://steamcommunity.com/id/DattaBabu/recommended/3097560/). Départ d'un joueur au moment du tir : mains figées pour tous.
- **R08** — Liar's Bar, [avis du 5 juillet 2026](https://steamcommunity.com/id/56764832352437214/recommended/3097560/). Animation d'environ 6 s pour poser une balle, répétée par chaque joueur ; le jeu gagnerait à être accéléré.
- **R09** — Marvel Snap, [avis du 12 mai 2025](https://steamcommunity.com/id/saorenao/recommended/1997040/). Bouton Retraite désactivé sans explication, vécu comme un sabotage.
- **R10** — Marvel Snap, [avis du 1er septembre 2026](https://steamcommunity.com/profiles/76561198043641816/recommended/1997040/). Pas de raccourci pour annuler son tour ; trop de menus et de confirmations.
- **R11** — Balatro, [avis du 3 décembre 2024](https://steamcommunity.com/profiles/76561197993215519/recommended/2379780/). Les cartes bougent à peine au clic : le débutant ne comprend pas.
- **R12** — Balatro, [avis du 30 avril 2026](https://steamcommunity.com/id/joleclodo/recommended/2379780/). Avis négatif qui salue pourtant des retours qui « s'enclenchent et claquent ».
- **R13** — Liar's Bar, [avis du 10 décembre 2025](https://steamcommunity.com/id/FruitNDoggie/recommended/3097560/). Impossible de cliquer directement sur les cartes, touches jugées arbitraires.
