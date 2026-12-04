# Accessibilité d'un jeu de cartes multijoueur : ce que Dubito doit prévoir

Quelles règles d'accessibilité s'appliquent à Dubito (texte, contraste sur fond 3D, couleurs, maintien, chrono, mouvement, sons, noms, touches, curseur) ?
Qu'est-ce qui forme le minimum sérieux d'une V1 indépendante sur Steam, et qu'est-ce qui peut attendre ?

Recherche du 3 et 4 décembre 2026, sources en anglais et en français (D-154). Les mesures sur les maquettes sont **indicatives** : elles viennent d'images, pas du jeu dans Unity (règle 7 d'AGENTS).

## Ce qu'on retient

1. **Taille du texte** : Xbox demande au moins **18 px** de hauteur de corps (du haut des ascendantes au bas des descendantes) à 1080p sur PC, sans compter sur une loupe système [S01]. Sur les deux maquettes de référence, les petits libellés (« Maintenir », « 10 cartes », « TA MAIN · 6 CARTES ») mesurent environ **15 à 19 px** ramenés à 1080p. Ils sont donc juste au seuil ou en dessous. La fiche 5.1 prévoit des étiquettes de 17 px.
2. **Contraste** : la charte est solide pour le texte. Ivoire sur nuit chaude donne 14,7:1, laiton sur nuit 7,6:1, ivoire sur cire 6,0:1 (calcul selon la formule WCAG). Les **fonds** des boutons Douter et Défausser se distinguent mal de la barre (1,5 à 1,7:1, sous le 3:1 demandé aux composants) : ce sont les contours et les libellés qui les identifient [S02][S06].
3. **Couleur jamais seule** : la palette de sièges actuelle dans le code a des paires presque confondues. En tritanopie simulée, le vert et la sarcelle sont quasi identiques. En deutéranopie et protanopie, ce sont le bleu et le violet. Le nom affiché à côté de chaque siège suffit si la couleur n'est jamais le seul repère [S03][S04][S12].
4. **Cartes** : la couleur des enseignes ne compte pas dans les règles (RULES §1). Le rouge/noir n'est donc qu'un décor : pas besoin de jeu à 4 couleurs. Le problème de Balatro (cœur et carreau confondus) ne se pose pas [S16].
5. **Maintien de Douter (0,6 s)** : il est court et reste acceptable (Xbox tolère un appui long de moins de 3 s). Les guides demandent pourtant de proposer une **alternative sans maintien** [S03b][S05][S15].
6. **Chrono** : le chrono d'un tour multijoueur est une mécanique de jeu, exclue de l'obligation d'allonger le temps [S07][S06]. En revanche, les **messages importants** ne doivent pas disparaître trop vite [S07].
7. **Mouvement et flashs** : pas plus de 3 flashs par seconde sur 25 % de l'écran ou plus. Il faut aussi éviter les secousses et les flous, ou permettre de les couper [S08][S09]. L'option « Réduction des animations » d'UX §8 va dans ce sens ; il reste à la définir précisément.
8. **Steam** affiche depuis juin 2025 des fonctionnalités d'accessibilité sur la page du jeu, avec des critères chiffrés. Par exemple, la taille de texte réglable doit atteindre **38 px à 1080p**. Ces déclarations sont facultatives : il ne faut cocher que ce qui est vrai [S10][S11].
9. **Ce que reprochent les joueurs** : dans les sources trouvées, les plaintes d'accessibilité visent surtout des **couleurs porteuses d'information** (munitions de Buckshot Roulette, enseignes et sceaux de Balatro) et un **« grand texte » insuffisant** (Slay the Spire). Dans les 10 avis négatifs les mieux notés de Liar's Bar, aucun ne parle d'accessibilité : la triche et le départ de l'hôte dominent [S16][S17][S18][S19].
10. **Minimum V1 réaliste** : texte de taille suffisante, fonds opaques, couleur jamais seule, réduction des animations sans flash, volumes séparés, noms longs gérés, messages persistants. **Souhaitable** : échelle du texte, alternative au maintien, touches modifiables. **Plus tard** : mode contraste élevé, police sans empattements au choix, curseur réglable.

## Constats sourcés

### Cadre : guides et Steam

- **Les trois grands guides concordent.** Game Accessibility Guidelines classe en « Basic » la taille de police par défaut lisible, le fort contraste, l'absence d'information portée par la couleur seule, les touches modifiables, les volumes séparés et l'absence de clignotements. Il classe en « Intermediate » l'alternative au maintien et le choix du curseur [S12]. Les XAG de Microsoft donnent les chiffres. Ces pages Learn sont archivées, mises à jour le 13/11/2026 et renvoient vers docs.xbox.com [S01][S02][S03][S03b][S07][S09]. WCAG 2.2 fixe les seuils de contraste et de flash [S06].
- **Steam : fonctionnalités déclarées sur la page du jeu.** Annoncées en avril 2025, elles sont en place depuis juin 2025, avec un filtre de recherche [S11]. Pour chaque fonctionnalité, la documentation donne un critère [S10] :
  - *Adjustable Text Size* : texte agrandissable jusqu'à au moins 38 px à 1080p (76 px en 4K) ;
  - *Color Alternatives* : la couleur n'est pas le seul moyen de transmettre une information, sans filtre plein écran ;
  - *Camera Comfort* : secousses, balancement et flou de mouvement réductibles ou absents ;
  - *Custom Volume Controls* : volumes séparés pour la musique, les effets, l'ambiance et les voix ;
  - *Keyboard Only* / *Mouse Only* : jeu possible avec le clavier seul, ou la souris seule ;
  - *Playable at Your Own Pace* : pas de chrono quand le temps n'est pas au cœur du jeu.

  La liste de juin 2025 avait une seule entrée « Playable without Timed Input ». La documentation consultée le 3/12/2026 la sépare en deux entrées : sans QTE, et à son rythme.

### Taille du texte

- **Seuils par défaut** : Xbox demande au moins 18 px à 1080p sur PC (26 px sur console), mesurés en hauteur de corps. Le texte des icônes est soumis à la même règle [S01]. GAG cite 28 px à 1080p, pensé pour la télévision [S13]. Karen Stevens (EA Sports, GDC 2020) recommande aussi 28 px. Pour elle, une option de taille ne justifie pas un texte par défaut minuscule [S20].
- **Agrandissement** : Xbox demande jusqu'à 200 % sans perte de contenu [S01]. WCAG 1.4.4 fixe la même limite pour le Web [S06]. Pour son label, Steam s'arrête à 38 px à 1080p [S10]. Un agrandissement trop faible est critiqué : en 2025, AccessWorld juge l'option « Larger Text » de Slay the Spire négligeable [S19].
- **Mesure sur nos maquettes** (seuil de luminosité, hauteur des lettres ramenée à 1080p) :
  - [`2-choisies.png`](../review/2026-12-03-tour-normal-b/2-choisies.png) : « Maintenir », « 7 cartes », « 10 cartes » et « TA MAIN » mesurent environ 15 px sans descendante, soit environ 18 à 19 px de corps estimé ; « 2 cartes choisies » environ 19 px ; « Tas · 7 cartes » environ 17 px ; l'annonce « Hugo a annoncé 2 × Q » environ 39 px ;
  - [`05-doute-maintien.png`](../../art/style/ui/da7/05-doute-maintien.png) : « Maintenir », « 10 cartes » et « TA MAIN · 6 CARTES » environ 17 px ; « Hugo a annoncé 2 × Q » environ 31 px ; « À toi de jouer · 31 s » environ 37 px.
  - La fiche 5.1 fixe la taille de police des étiquettes à **17 px** au canevas 1080p. Comme la hauteur de corps se mesure sur une capture, avec la méthode Xbox, ce chiffre n'est pas directement comparable. Il est toutefois probablement juste.
- **À 720p**, le canevas mis à l'échelle donne 2/3 de ces valeurs (un libellé de 18 px fait 12 px). Sur un même écran, la taille physique ne change pas. Les guides chiffrent en 1080p, sans règle propre au 720p : c'est un point à tester (voir Incertitudes).

### Police à empattements

- Xbox demande au moins une police **sans empattements** au choix, et une version non stylisée si la police est décorative [S01]. GAG recommande une police sans empattements aux formes de lettres distinctes pour les textes courts. Il déconseille les petites capitales et les majuscules pour les textes longs [S14]. Pour les sous-titres, Steam recommande aussi une police sans empattements [S10]. AbleGamers propose plutôt de laisser choisir la police [S21].
- WCAG note que les polices **fines** sont rendues plus pâles que leur couleur nominale. Il conseille alors des traits plus épais ou un contraste au-dessus du minimum [S06b]. Pour Dubito, cela concerne Spectral Regular et l'italique à petite taille, ainsi que les libellés en capitales espacées (« DERNIÈRE ANNONCE », « TA MAIN »).
- Aucune source consultée ne mesure la lisibilité de **Spectral** en particulier. Ce point reste à tester.

### Contraste sur un fond 3D

- **Seuils** : 4,5:1 pour le texte normal, 3:1 pour le grand texte (36 px à 1080p sur PC chez Xbox ; 18 pt ≈ 24 px chez WCAG) et pour le texte des éléments inactifs. Un mode contraste élevé, s'il existe, doit atteindre 7:1 [S02][S06][S06b]. Les composants et leurs états doivent atteindre 3:1 contre les couleurs voisines (WCAG 1.4.11) [S06].
- **Texte sur la 3D** : le contraste se mesure contre la zone la **moins contrastée** du fond. La solution conseillée est un fond plein ou semi-opaque derrière le texte, ou un contour [S02][S09].
- **Calcul sur la charte** (formule WCAG, couleurs de la fiche 5.1 et échantillons de `2-choisies.png`) :

| Paire | Ratio | Lecture |
|---|---|---|
| Ivoire `#EDE6DA` / nuit `#1A1316` | 14,7:1 | Très bon (> 7:1) |
| Parchemin `#EDE2C8` / nuit | 14,2:1 | Très bon |
| Ambre `#F2C27B` / nuit | 11,1:1 | Très bon |
| Laiton `#C9A24A` / nuit | 7,6:1 | Bon |
| Ivoire / cire `#9E2A2B` | 6,0:1 | Bon |
| Ivoire / fond Douter `#643C45` | 7,5:1 | Bon |
| Nuit / fond Jouer `#E2C99B` | 11,4:1 | Très bon |
| Ivoire / bois verni `#8B5A3C` | 4,7:1 | Limite si un texte se pose sur la table sans pastille |
| Fond Douter `#643C45` / barre `#262128` | 1,7:1 | Sous 3:1 : le contour doit porter la forme |
| Fond Défausser `#4A3A35` / barre | 1,5:1 | Idem |
| Cire `#9E2A2B` / nuit | 2,5:1 | Un bouton rouge sur fond nuit ne ressort pas par sa seule couleur |

### Couleurs : sièges, cartes, états

- **Règle commune** : ne jamais porter une information essentielle par la couleur seule [S03][S06][S12]. Les filtres plein écran pour daltoniens sont un dernier recours, mal reçus par les joueurs concernés. Choisir librement les couleurs, notamment celles des joueurs ou des équipes, est la demande la plus fréquente [S04]. Le daltonisme rouge-vert touche environ 8 % des hommes ; Unity cite 1 homme sur 12 et 1 femme sur 200 [S04][S22].
- **Couleurs de joueurs** : Among Us, dont l'identité passait par la couleur, a ajouté en juin 2022 une option qui écrit le nom de la couleur sous chaque joueur [S23]. Okabe et Ito conseillent d'étiqueter directement et de jouer sur la **clarté**, pas seulement la teinte [S24].
- **Simulation sur `SeatPalette.cs`** (matrices de Machado 2009, sévérité maximale, écart ΔE76 en Lab ; calcul local, indicatif). Paires les plus proches : en vision normale, vert/sarcelle 22 ; en deutéranopie, bleu/violet 19 ; en protanopie, bleu/violet 15 ; en tritanopie, **vert/sarcelle 3** (indiscernables). D-103 prévoit d'autres couleurs de veste (rouge, bleu nuit, vert, prune, ocre, gris ardoise), sans valeurs hexadécimales : elles seront à simuler quand elles seront fixées. Rouge et vert seront le couple à risque en deutéranopie.
- **Cartes** : RULES §1 dit que seule la valeur compte. La plainte récurrente de Balatro (cœurs et carreaux confondus, même en « High Contrast Cards ») ne concerne pas Dubito tant qu'aucune règle ni aucun affichage ne s'appuie sur l'enseigne [S16]. Dans Balatro, la plainte porte aussi sur les sceaux bleu et violet, qui ne se distinguent que par la couleur [S16].
- **États des boutons** : Xbox demande qu'un bouton indisponible ne soit pas seulement grisé (cadenas, texte « non disponible ») et que son texte garde 3:1 [S02][S03]. UX §1.4 prévoit déjà l'explication au survol.
- **Sélection des cartes (D-140)** : la carte monte, s'incline et reçoit une lumière chaude. L'indice principal est la position, pas la couleur : D-140 respecte déjà la règle.

### Maintien ou bascule

- GAG : remplacer un maintien par une bascule ou laisser le choix. Pour certains joueurs, c'est indispensable [S15]. Xbox : éviter de devoir maintenir longtemps avant que l'action soit prise en compte. Un appui long de **moins de 3 s** reste une alternative acceptable aux gestes complexes. The Long Dark propose un réglage qui transforme tous les maintiens en simples appuis [S03b].
- Xbox et WCAG 2.5.2 : l'action se déclenche au **relâchement** ou peut être annulée avant [S03b][S06]. Le maintien de Douter (annulable en relâchant tôt, UX §4) respecte cette idée.
- The Last of Us Part II permet de basculer chaque maintien en appui, entrée par entrée [S25]. Balatro est noté « No Holds » par Family Gaming Database [S26].
- GAG propose aussi un délai de 0,5 s entre deux entrées pour éviter les doubles déclenchements (niveau « Advanced ») [S12].

### Chrono et messages temporaires

- XAG 116 exclut les chronos qui font partie du jeu et les comptes à rebours multijoueurs : les allonger pénaliserait les autres joueurs [S07]. WCAG 2.2.1 prévoit la même exception pour le temps réel [S06]. Le chrono de Dubito (RULES §5, 30 à 90 s au choix de l'hôte) est dans ce cas.
- XAG 116 vise en revanche la **durée d'affichage des éléments importants** (notifications, consignes). Le joueur doit pouvoir l'allonger jusqu'à 10 fois, ou fermer le message lui-même [S07]. Or le principe 4 de `2026-11-28-INTERFACE-PRINCIPES` prévoit des messages de 1 à 2 s.
- Steam : « Playable at Your Own Pace » n'est pas déclarable pour Dubito, puisque le chrono est au cœur du jeu [S10].

### Mouvement, flashs, mal des transports

- **Flashs** : risque au-delà de 3 flashs par seconde couvrant 25 % de l'écran ou plus. Un passage soudain au rouge vif compte comme un flash. Les motifs répétés sont aussi un risque au-delà de 25 % de l'écran en mouvement ou 40 % immobiles. Il ne faut jamais appeler un réglage « mode épilepsie » ni promettre un jeu « sans risque » [S08]. WCAG 2.3.1 fixe le même plafond de 3 flashs par seconde [S06].
- **Caméra** : Xbox demande d'éviter, ou de rendre désactivables, les secousses de caméra, le balancement, le flou de mouvement et les mouvements automatiques de caméra. Il demande aussi une sensibilité réglable et un champ de vision ajustable, ainsi que la possibilité d'arrêter les animations de fond qui gênent la lecture [S09]. WCAG 2.3.3 : pouvoir désactiver les animations déclenchées par une interaction [S06]. The Last of Us Part II propose un curseur de 1 à 10 pour les secousses et pour le flou [S25].
- Dans Dubito, la caméra est fixe et se déplace seulement au clic droit, dans une limite (UX §2). Les risques se limitent au zoom de révélation, au coup de marteau (secousse éventuelle), à la pulsation de Douter (UX §3) et aux éventuels flashs du verdict.

### Sons et leurs équivalents visuels

- Aucune information essentielle ne doit passer par le son seul. Les volumes doivent être séparés (effets, voix, musique) [S12][S03]. Dubito n'a pas de dialogue parlé : les sous-titres au sens strict sont sans objet. Seuls les sons d'événements (UX §7 : poser, verdict, alerte des 10 dernières secondes) doivent avoir leur équivalent visuel.
- Dans Liar's Bar, plusieurs avis négatifs visent les voix générées par IA, pas l'accessibilité [S18].

### Noms Steam longs et caractères spéciaux

- La limite du nom de profil Steam est de **32 caractères** selon les forums. Un fil de 2023 constate qu'un nom en cyrillique est coupé vers le 18e signe : la limite compterait plutôt des octets. Aucune source Valve n'a été trouvée [S27].
- TextMesh Pro cherche un glyphe manquant dans une chaîne de polices de secours : police principale, ses polices de secours, sprites, polices de secours globales, police par défaut, puis caractère « manquant » [S28]. Sans police de secours, un nom en cyrillique, en chinois ou avec des symboles s'affiche en carrés. La recherche du 3/12 recommandait déjà de tester les pseudos longs à 720p (`2026-12-03-DOUTE-ET-MENUS`).

### Touches et curseur

- Le remappage des touches est classé « Basic » par GAG et demandé par Xbox, Échap comprise [S12][S03b]. L'Input System de Unity sait réassigner une touche en jeu, sauvegarder le résultat et afficher le nom de la touche dans les rappels [S29]. Xbox demande que les rappels affichent la touche choisie [S03b].
- Dubito ne peut pas déclarer « Keyboard Only », car la sélection des cartes se fait à la souris seule (D-57). « Mouse Only » paraît possible si Douter, Jouer et Défausser sont des boutons cliquables. C'est le cas sur les maquettes ; Tab reste la seule fonction réservée au clavier (UX §4) [S10].
- GAG propose un choix de couleurs et de formes de curseur (niveau « Intermediate ») [S12]. La doc Unity de `Cursor.SetCursor` ne précise pas si un curseur personnalisé suit la taille de pointeur choisie dans Windows [S30]. C'est à vérifier si on change le curseur.

### Ce que disent les joueurs (témoignages, pas des mesures)

- **Buckshot Roulette** (fil du 6/4/2024) : un joueur daltonien ne distingue pas les munitions. Un mod communautaire apparaît le lendemain, et le développeur ajoute un mode daltonien en version 1.2.1 le 9/4/2024 [S17]. Quand la couleur est la règle, le manque se voit immédiatement.
- **Balatro** (fil du 6/4/2024, sans réponse) : un joueur au daltonisme rouge-vert confond carreaux et cœurs malgré le réglage contraste élevé, ainsi que les sceaux bleu et violet. Il demande un vrai mode daltonien [S16].
- **Slay the Spire** : en 2025, AccessWorld juge son « grand texte » à peine plus grand [S19].
- **Liar's Bar** : les 10 avis négatifs les plus utiles en anglais (consultés le 3/12/2026, rédigés de 2024 à 2025) portent sur la triche, le départ de l'hôte, les voix IA et l'optimisation. Aucun ne parle d'accessibilité [S18].
- **Limite** : le balayage systématique prévu des avis négatifs (mots-clés colorblind, font, small, flashing…) n'a pas été mené. L'endpoint JSON `appreviews` redirigeait vers l'accueil du magasin le 3/12/2026, et le balayage de remplacement n'a pas été lancé. Ces témoignages ne disent donc rien de la fréquence des plaintes.

## Conséquences pour Dubito

**Minimum V1**

1. **Plancher de texte** : tout texte utile à la partie doit mesurer au moins **18 px** de hauteur de corps à 1080p (mesure Xbox sur capture, sans compter les contours sous 2:1). Les informations de niveau 1 et 2 (annonce, chrono, libellés des boutons, nom des juges) doivent dépasser **24 px**. En pratique, les sous-libellés et compteurs passent d'environ 15-17 px à **20 px**. Mesurer sur une capture Unity à 1080p puis à 720p. Sources : [S01][S13][S20]. *À arbitrer : fiche 5.1 (étiquettes 17 px) et maquettes D-149 et D-151, dont les petits libellés semblent sous le seuil.*
2. **Fond sous tout texte posé sur la 3D** : étiquettes des juges, pastille du tas, bulle d'annonce. Viser **≥ 4,5:1** contre la zone la plus claire du fond (déjà 14,7:1 avec ivoire sur nuit), et ne jamais poser un texte directement sur le bois verni (4,7:1, trop juste). Sources : [S02][S06b][S09].
3. **Contour des boutons ≥ 3:1** contre la barre : les fonds de Douter et de Défausser ne dépassent pas 1,7:1, donc le liseré doit porter la forme. Garder pour les états indisponibles un texte à 3:1 et une marque autre que le grisé. Sources : [S02][S03][S06]. *À arbitrer : D-151 (finition des boutons), sans changer les matières.*
4. **Couleur de siège jamais seule** : le joueur actif, l'auteur de l'annonce et celui qui ramasse sont toujours désignés par le **nom**, en plus de la couleur et de la position. Vérifier les maquettes et les textes en niveaux de gris et en simulation (Color Oracle). Remplacer la sarcelle de `SeatPalette.cs`, indiscernable du vert en tritanopie. Sources : [S03][S04][S23][S24]. *À arbitrer : D-103, seulement pour fixer des couleurs de veste qui diffèrent aussi par la clarté, sans en faire un repère unique.*
5. **Cartes : ne rien ajouter**. La valeur en grand suffit, et le rouge/noir reste décoratif (RULES §1). Ne jamais afficher d'information de jeu par l'enseigne. Sources : [S16], RULES §1.
6. **Réduction des animations, définie précisément** : pas de zoom de révélation, pas de secousse au coup de marteau, pas de pulsation sur Douter (remplacée par un état fixe) et des fondus remplacés par des coupes. **Dans tous les modes** : aucun flash plein écran au verdict, pas plus de 3 changements brusques de luminosité par seconde, pas de passage au rouge vif sur plus de 25 % de l'écran. Libellé neutre, par exemple « Réduire les animations », jamais « mode épilepsie ». Sources : [S06][S08][S09][S25]. Complète UX §8.
7. **Messages importants persistants** : l'annonce à juger, le verdict, « tour sauté » et l'avertissement d'exclusion restent lisibles jusqu'au prochain état du jeu (ligne « dernier événement » du pupitre, D-147 et D-149). Le message bref en haut de l'écran n'est qu'un écho, jamais la seule trace. L'alerte des 10 dernières secondes est à la fois sonore et visible sur l'anneau du chrono. Sources : [S07][S03]. *À arbitrer : principe 4 de `2026-11-28-INTERFACE-PRINCIPES` (messages de 1 à 2 s).*
8. **Noms Steam** : une seule ligne, coupée par « … » au-delà d'une largeur fixe (environ 16 caractères à tester) ; nom complet dans le récapitulatif Tab et au survol. Ajouter des polices de secours TMP (cyrillique, grec, CJK, symboles) et prévoir un jeu de pseudos de test (32 caractères, cyrillique, chinois, emoji). Sources : [S27][S28].

**Souhaitable (V1 si le coût reste faible)**

9. **Volumes séparés** : général, effets, musique, ambiance. Ce sont trois ou quatre curseurs au lieu d'un, et cela ouvre la déclaration Steam « Custom Volume Controls ». Sources : [S10][S12]. Précise UX §6.4.
10. **Échelle du texte** (100 / 125 / 150 %, puis jusqu'à 200 %) pour le pupitre, les étiquettes et les menus. La déclaration Steam « Adjustable Text Size » demande d'atteindre 38 px à 1080p. Sources : [S01][S10][S19][S21].
11. **Alternative au maintien de Douter** : réglage « Douter : maintenir (0,6 s) / cliquer puis confirmer ». Le maintien reste le réglage par défaut (UX §4). L'autre mode utilise le même emplacement de confirmation, annulable par Échap. Même logique pour la touche D. Sources : [S03b][S15][S25]. *À arbitrer : UX §4 (Douter).*
12. **Touches modifiables** pour Entrée, D, Échap et Tab, avec un rappel des touches qui suit le choix (API de l'Input System). Sources : [S03b][S12][S29].

**Plus tard**

13. **Mode contraste élevé** (7:1, environnement atténué, éléments de jeu surlignés) et **police sans empattements au choix** pour les petits textes. Sources : [S01][S02][S14][S25]. *À arbitrer : D-130 (Spectral) seulement si les tests du point 1 échouent.*
14. **Curseur** : taille et couleur au choix, ou maintien du curseur système si le curseur personnalisé ignore la taille réglée dans Windows. Sources : [S12][S30].
15. **Page Steam** : déclarer seulement ce qui est vrai à la sortie. Probables : « Color Alternatives » (point 4), « Camera Comfort » (point 6), « Mouse Only » si Tab a un équivalent cliquable, « Custom Volume Controls » (point 9). Pas « Playable at Your Own Pace » ni « Keyboard Only ». Proposer une **durée de tour plus longue** (par exemple 120 s) serait un changement de règle. Sources : [S10][S11][S07]. *À arbitrer : RULES §5 (choix 30 à 90 s), à revoir après les tests de RULES §11.*

## Incertitudes à tester

- La **hauteur réelle** des textes dans Unity (TMP, Spectral) : la taille de police au canevas ne donne pas directement la hauteur de corps. Il faut mesurer sur une capture à 1080p et à 720p, et sur le Steam Deck (1280 × 800, écran de 7 pouces) si on vise ce support.
- La lisibilité de **Spectral** à 18-20 px sur le pupitre sombre, en Regular et en SemiBold, et des capitales espacées. Aucune source ne la mesure.
- Le **contraste effectif** des étiquettes au-dessus des juges selon l'éclairage ambré et le fond de la salle (mesurer contre la zone la plus claire, en jeu).
- Les **couleurs de veste** (D-103), à fixer en hexadécimal puis à simuler dans les trois types de daltonisme, avec un écart de clarté.
- Le maintien de 0,6 s gêne-t-il des joueurs en vrai ? À observer en playtest, avec le déclenchement par la touche D.
- La limite réelle des noms Steam (caractères ou octets) : à vérifier dans Steamworks ou avec un vrai compte.
- Un curseur Unity matériel suit-il la taille de pointeur de Windows ?
- La fréquence réelle des plaintes d'accessibilité dans les avis Steam des jeux comparables : le balayage par mots-clés reste à faire avec l'accord du propriétaire.

## Sources

Consultées les 3 et 4 décembre 2026. « Non datée » signifie que la page n'affiche pas de date.

- **S01** — Microsoft, [XAG 101 : affichage du texte](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101), page archivée, ms.date 13/11/2026 (version vivante sur docs.xbox.com). Seuils de 18 px sur PC et 26 px sur console, méthode de mesure, 200 %, police sans empattements au choix.
- **S02** — Microsoft, [XAG 102 : contraste](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/102), 13/11/2026. Seuils 4,5:1, 3:1 et 7:1 ; mesure contre la zone la moins contrastée ; fonds sous le texte.
- **S03** — Microsoft, [XAG 103 : canaux supplémentaires](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/103), 13/11/2026. Couleur jamais seule ; grisé doublé d'un autre indice ; couleurs au choix.
- **S03b** — Microsoft, [XAG 107 : entrées](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/107), 13/11/2026. Remappage (Échap compris), maintiens, appui long de moins de 3 s, déclenchement au relâchement, rappels de touches à jour.
- **S04** — Game Accessibility Guidelines, [Ensure no essential information is conveyed by a fixed colour alone](https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-a-fixed-colour-alone/), non datée. Prévalence, limites des filtres, choix des couleurs de joueurs.
- **S05** — Microsoft, [XAG 107](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/107) : même page que S03b, citée pour l'exemple de The Long Dark.
- **S06** — W3C, [WCAG 2.2](https://www.w3.org/TR/WCAG22/), Recommandation du 12/12/2024. Critères 1.4.1, 1.4.3, 1.4.4, 1.4.11, 2.2.1, 2.3.1, 2.3.3 et 2.5.2.
- **S06b** — W3C, [Understanding 1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), non datée. 18 pt ≈ 24 px ; polices fines rendues plus pâles.
- **S07** — Microsoft, [XAG 116 : limites de temps](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/116), 13/11/2026. Exception pour les chronos de jeu et le multijoueur ; durée d'affichage des messages réglable jusqu'à 10 fois.
- **S08** — Game Accessibility Guidelines, [Avoid flickering images and repetitive patterns](https://gameaccessibilityguidelines.com/avoid-flickering-images-and-repetitive-patterns/), non datée. Seuils de flash et de motifs ; ne pas parler de « mode épilepsie ».
- **S09** — Microsoft, [XAG 117 : distractions visuelles et mouvement](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117), 13/11/2026. Secousses, flou, mouvements automatiques, champ de vision, animations de fond.
- **S10** — Valve, [Steamworks : Accessibility Features](https://partner.steamgames.com/doc/accessibility_features), non datée, consultée le 3/12/2026. Liste des fonctionnalités déclarables et critères (38 px à 1080p, etc.).
- **S11** — GamingOnLinux, [Steam adds accessibility features to store pages and filters](https://www.gamingonlinux.com/2025/06/steam-adds-accessibility-features-to-store-pages-and-filters-for-searching), 12/06/2025. Date de mise en place et filtre de recherche.
- **S12** — Game Accessibility Guidelines, [Full list](https://gameaccessibilityguidelines.com/full-list/), non datée. Niveaux Basic, Intermediate et Advanced de chaque recommandation.
- **S13** — Game Accessibility Guidelines, [Use an easily readable default font size](https://gameaccessibilityguidelines.com/use-an-easily-readable-default-font-size/), non datée. Minimum de 28 px à 1080p (référence télévision).
- **S14** — Game Accessibility Guidelines, [Use simple clear text formatting](https://gameaccessibilityguidelines.com/use-simple-clear-text-formatting/), non datée. Police sans empattements, casse, interligne.
- **S15** — Game Accessibility Guidelines, [Avoid / provide alternatives to requiring buttons to be held down](https://gameaccessibilityguidelines.com/avoid-provide-alternatives-to-requiring-buttons-to-be-held-down/), non datée. Bascule ou choix entre maintien et bascule.
- **S16** — Steam, Balatro, [High Contrast Mode and Colorblindness](https://steamcommunity.com/app/2379780/discussions/0/4356744017101325379), 06/04/2024. Carreaux et cœurs, sceaux bleu et violet ; pas de réponse.
- **S17** — Steam, Buckshot Roulette, [GUYS IM COLOR BLIND](https://steamcommunity.com/app/2835570/discussions/0/4356744017099278611/), 06 au 09/04/2024. Munitions indiscernables ; mode daltonien ajouté en 1.2.1.
- **S18** — Steam, Liar's Bar, [avis négatifs les plus utiles (anglais)](https://steamcommunity.com/app/3097560/negativereviews/?browsefilter=toprated&filterLanguage=english), avis de 2024 à 2025 consultés le 3/12/2026. Triche, départ de l'hôte, voix IA ; pas d'accessibilité.
- **S19** — AFB AccessWorld, J. Brooks, [Low-vision game survey](https://afb.org/aw/spring2025/low-vision-game-survey), printemps 2025. Grand texte de Slay the Spire négligeable ; options difficiles à trouver.
- **S20** — Game Developer, K. Graft, [Legible font still one of the biggest accessibility issues in games](https://gamedeveloper.com/design/legible-font-still-one-of-the-biggest-accessibility-issues-in-games), 05/08/2020. Exposé de Karen Stevens (EA, GDC 2020) : 28 px, l'option ne justifie pas un petit défaut.
- **S21** — AbleGamers APX, [Clear Text](https://accessible.games/accessible-player-experiences/access-patterns/clear-text/), © 2022. Taille, contraste, police au choix, fonds sombres.
- **S22** — Unity, [Bases de l'accessibilité](https://unity.com/fr/blog/video-game-accessibility-basics), 20/10/2026. Synthèse en français : contraste, daltonisme (1 homme sur 12), remappage.
- **S23** — Colorblind Guide, [Among Us update (version 2022.6.21)](https://www.colorblindguide.com/news/among-us-update-out-now-on-switch-(version-2022.6.21)), juin 2022. Nom de la couleur affiché sous chaque joueur.
- **S24** — M. Okabe et K. Ito, [Color Universal Design](https://jfly.uni-koeln.de/color/), 2002, modifiée en 2008. Étiquetage direct, contraste de clarté, rouge et vert à éviter.
- **S25** — PlayStation, [Accessibilité de The Last of Us Part II](https://www.playstation.com/en-gb/games/the-last-of-us-part-ii/accessibility/), non datée. Maintien changé en bascule entrée par entrée, contraste élevé, secousses et flou réglables de 1 à 10.
- **S26** — Family Gaming Database, [Balatro, accessibilité](https://www.familygamingdatabase.com/accessibility/Balatro), non datée. Aucun maintien obligatoire, jeu à la souris seule, design adapté aux daltoniens selon leur grille.
- **S27** — Steam, forum, [Name length (Cyrillic)](https://steamcommunity.com/discussions/forum/1/3875966763780417327), 20/09/2023. Coupure vers 18 signes en cyrillique, contre environ 32 en ASCII ; aucune source Valve.
- **S28** — Unity, [TextMesh Pro : Fallback font assets](https://docs.unity3d.com/Packages/com.unity.textmeshpro@3.2/manual/FontAssetsFallback.html), doc du paquet 3.2. Ordre de recherche des glyphes manquants.
- **S29** — Unity, [Input System 1.11 : Action Bindings](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.11/manual/ActionBindings.html). `PerformInteractiveRebinding`, `SaveBindingOverridesAsJson`, `GetBindingDisplayString`.
- **S30** — Unity, [Cursor.SetCursor](https://docs.unity.com/en-us/engine/current/script-reference/unityengine/cursor/setcursor), doc actuelle. Curseur matériel ou logiciel ; rien sur la taille de pointeur de Windows.
