# Interface « tribunal » à matières et éléments d'interface produits par IA image

Question : comment les jeux à thème fort font une interface en bois, laiton, parchemin ou cuir sans tomber dans le kitsch ni perdre la lisibilité ? Et comment produire avec Nano Banana Pro des éléments isolés (boutons et leurs états, badges, jauge, cadres, icônes), lesquels gardés comme référence, lesquels comme textures Unity (D-153) ?

Recherche du 3 au 4 décembre 2026 (sources en anglais et en français, D-154). Contexte lu : charte `ASSETS §6–8`, `art/style/PROMPTS.md`, `art/style/ui/da7/` (01, 05, 06, NOTES), recherches du 28 novembre et du 1er décembre, D-95, D-116, D-130, D-135, D-140, D-147 à D-154.

## Ce qu'on retient

- Les sources convergent : la matière sert le thème si chaque matière garde **une seule fonction** et que le style reste homogène. Ce qui gêne, c'est un décor qu'on confond avec un bouton ou des styles mélangés. Le réalisme de la matière n'est pas en cause (Furniss sur *Frozen Free Fall*, Beastieball).
- Les jeux de cartes à thème cités pour leur lisibilité retirent des détails plutôt qu'ils n'en ajoutent. Inscryption a supprimé le texte des cartes. Cultist Simulator se limite à des cartes sur une table. Balatro est loué pour sa clarté et permet d'éteindre ses effets.
- La typographie d'époque marche si elle a une **base lisible** et une option simple. Pentiment s'appuie sur sa « Humanist Script », qu'on peut imposer partout dans les réglages d'accessibilité. Pour les textes courts, les recommandations d'accessibilité préfèrent un sans-serif net sur un fond calme.
- La règle « thème par petites touches » (D-130) et les trois matières du pupitre (D-151) vont dans le sens de ces sources. Aucune source ne justifie de revenir dessus.
- **Nano Banana Pro ne sort pas de transparence** : la doc Google n'en parle pas, et les développeurs génèrent sur un fond vert uni qu'ils retirent par script. Google prévient aussi que les petits textes et l'orthographe peuvent être faux. Aucun libellé ne doit donc être généré.
- Pour un bouton, les états se **déduisent d'une forme maîtresse** (teinte, superposition, décalage) au lieu d'être redessinés par l'IA à chaque fois. C'est le seul moyen d'avoir des contours identiques. La zone cliquable et le texte restent dans le moteur.
- La voie la plus sûre pour Dubito est **hybride**. L'IA fournit des **matières** (parchemin, noyer, velours bordeaux, laiton, cire). Les **formes** (coins, filets, biseaux, 9-slice) viennent du script et d'Unity, comme déjà prévu par D-130 et D-116.
- Steam (formulaire révisé en janvier 2026) : tout contenu généré par IA et livré dans le jeu se déclare comme « pré-généré ». Dubito est déjà concerné (textures D-116, figures des cartes, Meshy), donc l'interface ne change pas la case cochée. Elle doit seulement figurer dans le texte affiché sur la page du jeu.
- Risque réel côté joueurs : en 2025, les images 2D visibles reconnues comme IA ont provoqué de fortes réactions. Cela vaut pour les cartes de profil de Black Ops 7, l'écran de chargement d'Anno 117 et les textures provisoires de Clair Obscur, privé de deux prix aux Indie Game Awards. Une **image de référence ne doit jamais finir dans le jeu par erreur**.

## Constats sourcés

### 1. Matières et thème sans perdre la lecture

- **L'interface « objet » se justifie quand elle a du sens dans le monde du jeu**, et le défaut à éviter est l'incohérence. Furniss (Game Developer, 2014) défend l'interface « jouet » et la friction voulue de *Papers, Please* : « Interface mastery is a core part of the experience ». Il cite *Frozen Free Fall*, où le thème de glace rend les boutons difficiles à distinguer du décor, et des écrans qui mélangent boutons plats et boutons rendus. Preuve : analyse d'un designer, exemples précis. [Furniss 2014]
- **Un petit système appliqué partout vaut mieux que la souplesse.** Pour Beastieball, Lobanov fixe d'abord la direction artistique, puis crée quelques fonctions d'aide réutilisées partout. Il utilise une seule forme de base pour panneaux et cartouches, et une palette courte appelée par index. Il reconnaît que cette rigueur gêne parfois la lisibilité d'une information. Preuve : retour d'expérience d'un studio. [Beastieball 2024]
- **L'interface doit rester fonctionnelle dans les limites de la direction artistique du jeu.** Unity (Nobbs, 2022) rappelle que les joueurs acceptent les conventions du HUD. Les jeux compétitifs gagnent à une interface efficace plutôt qu'intégrée au monde, et il conseille de montrer le minimum de texte. Opinion d'un designer Unity, cohérente avec les autres sources. [Unity Nobbs 2022]
- **Hearthstone** : la session GDC 2015 de Derek Sakamoto porte sur l'interface « immersive » du jeu. Seule la description est lisible sans compte, et elle ne dit rien des matières. Les détails « plateau physique » trouvés ailleurs ne viennent que de résumés non ouverts. **Non retenu comme preuve.** [GDC Vault Hearthstone]
- **Moins de détails pour plus de lecture.** Pour Inscryption, Mullins dit avoir passé beaucoup de temps à s'inquiéter de la lisibilité des cartes. Il a supprimé le texte sauf le nom et remplacé des détails par des icônes. [Inscryption 2022] L'interface de Cultist Simulator, réduite à des cartes sur une table, est voulue minimale, à la fois pour l'immersion et pour le budget. [Cultist Simulator 2018] Balatro est décrit comme d'une lisibilité « cristalline ». Ses effets (filtre CRT, tremblement) se coupent et un mode de cartes à fort contraste existe. [TechRadar Balatro 2024]
- **Card Shark** (même époque d'inspiration que Dubito, jeu de cartes en Unity) : art entièrement fait main puis scanné, plus de mille éléments. Le studio a dû regrouper les textures (Sprite Atlas) pour faire passer la taille du jeu de près de 3 Go à 0,9 Go. Les touches s'affichent comme des sprites dans TextMeshPro. Preuve technique. Le document ne dit rien de la lisibilité. [Unity Card Shark 2021]

### 2. Typographie à empattements en jeu

- **Pentiment** : cinq polices sur mesure (plus de 2 700 glyphes), dont certaines lettres ont été modernisées pour les lecteurs d'aujourd'hui. La « Humanist Script » sert de base lisible, et un réglage d'accessibilité l'impose pour tous les personnages. C'est le modèle « police d'ambiance + base lisible + option ». [Lettermatic Pentiment]
- **Recommandations d'accessibilité** : pour les textes courts, une police sans-serif nette aux formes distinctes sur un fond sans motif. Pas de police fantaisie, ni de contour ou d'espacement pauvre. Majuscules et minuscules pour les textes plus longs. [GAG formatage] Taille par défaut : 28 px en 1080p, cité pour la télé à 3 m, est un plancher. Le mieux reste que le joueur puisse agrandir le texte. [GAG taille] Dubito a déjà fixé 18 px au minimum et 24 à 26 px pour l'essentiel sur PC (D-135).

### 3. Ce qui fait « amateur » ou « IA »

- Les sources ouvertes s'accordent sur un point : un manque de cohérence (styles mélangés, cadres un coup oui un coup non) se voit avant tout le reste. [Furniss 2014] [Beastieball 2024] Les avis de forums sur le « look asset store » n'ont pas pu être ouverts (blog Bugnet redirigé, Reddit inaccessible à l'outil) : **pas de preuve directe** au-delà de ces deux articles.
- Exemple du prompt générique à éviter : un panneau d'interface vendu sur une boutique d'assets générés (GPT Image 2, août 2026) empile cuir vieilli, ferrures ornées, runes et rivets. C'est l'accumulation d'ornements que la charte de Dubito exclut. Observation d'un seul exemple. [SummerEngine 2026]
- **Réactions des joueurs** : les cartes de profil, affiches et icônes de récompense de *Black Ops 7* ont été dénoncées comme générées par IA dès la sortie. La page Steam ne disait que « des outils d'IA générative » sans préciser où. [VGC Black Ops 7 2025] Ubisoft a reconnu qu'un écran de chargement IA « provisoire » d'*Anno 117* avait échappé à sa relecture. [VGC Anno 117 2025] Les Indie Game Awards ont retiré deux prix à *Clair Obscur* pour des textures provisoires générées, restées un temps dans le jeu. Leur règlement exclut tout jeu fait avec de l'IA générative. [Engadget Clair Obscur 2025]
- **Avis Steam** : l'adresse JSON publique `appreviews` renvoyait vers l'accueil du magasin le 3 décembre 2026, sans doute à cause d'une limite de requêtes. Seule la première page des avis négatifs les mieux notés (9 avis par jeu) a pu être lue, pour Liar's Bar, Balatro, Inscryption et Darkest Dungeon. Aucun avis n'y parle d'interface « cheap » ou « IA ». **Résultat trop mince pour conclure** dans un sens ou dans l'autre.

### 4. Produire des éléments d'interface avec une IA image

- **Transparence** : la doc officielle de Gemini 3 Pro Image ne parle pas de canal alpha. Elle donne 1K, 2K et 4K, jusqu'à 14 images de référence (6 objets, 5 personnages, 3 styles) et un filigrane SynthID sur toutes les images. [AI Studio doc] Un ingénieur de Google DeepMind génère sur un fond vert `#00FF00` uni, sans ombre ni dégradé, puis retire le vert par script (teinte HSV), élargit le masque et coupe l'alpha. Il signale que la méthode marche mal avec des sujets verts. [Schmid 2026]
- **Texte** : Google conseille de donner les mots exacts entre guillemets et de décrire la police. Il prévient que petits textes, détails fins et orthographe peuvent être faux, et que les traductions peuvent contenir des erreurs. [Google 7 conseils 2025] [DeepMind guide]
- **Références et séries** : dire le rôle de chaque image de référence (style, pose, fond) et produire une série image par image plutôt que tout d'un coup. Le guide prévient que les retouches complexes peuvent créer des artefacts. [Google 7 conseils 2025]
- **Partir d'un concept d'écran complet, puis demander les composants à part** en le donnant comme référence. Redemander seulement les pièces manquantes avec la même référence. Ne pas découper les composants dans le concept, qui embarquerait le fond. Marquer ensuite les bordures 9-slice. Source d'éditeur (SpriteCook), à prendre comme méthode à tester. [SpriteCook 2026]
- **États d'un bouton** : faire valider d'abord **une seule forme maîtresse** (gabarit, coins, épaisseur du filet, zone de texte), puis en déduire les états au lieu de laisser le modèle redessiner le contour. Ne refaire un dessin que si le relief change vraiment. L'état « focus » (clavier) n'est pas le survol. « Désactivé » doit rester lisible et se bloque dans le code. « Pressed art can shift the visual face inward while the hit area stays fixed. » Source d'éditeur (Framesprite, novembre 2026). [Framesprite 2026]
- **Libellés** : jamais dans l'image. On les pose avec le composant texte du moteur, ce qui permet la traduction, le redimensionnement et l'accessibilité. [Framesprite 2026] C'est déjà la règle des cartes de Dubito (D-42, D-97).
- **Unity** : l'Image uGUI en mode *Sliced* garde les coins et étire le centre selon les bordures définies dans le Sprite Editor. *Tiled* répète le centre au lieu de l'étirer. *Filled* remplit le sprite depuis une origine selon une quantité, ce qui convient à une jauge. [Unity uGUI] [Unity 9-slice] Le générateur d'interface d'Unity AI (bêta) accepte des consignes négatives (« no text, no border, no background »). Unity rappelle que le développeur doit vérifier ses droits et faire les déclarations demandées par Steam. [Unity AI UI 2026]
- **Traçabilité** : ranger les assets générés dans un dossier dédié pour les repérer et les faire relire avant la sortie, avec un passage obligé de validation. Source d'éditeur. [Layer Unity] Un développeur qui a fait son jeu avec des IA note qu'une texture générée n'est validée qu'une fois testée dans le moteur. Les vérifications automatiques ne disent pas si le jeu est lisible pour un nouveau joueur. Les mentions « IA : non » de ses fichiers étaient trompeuses et il a dû les préciser. [itch.io Deleted Move 2026]

### 5. Steam : déclaration du contenu généré

- Le Content Survey de Steamworks couvre l'IA générative utilisée pendant le développement ou intégrée au jeu, en distinguant deux cas. **Pré-généré** : contenu fait avec l'IA pendant le développement et livré, soumis aux mêmes règles que le reste et revu avant la sortie. **Généré en direct** : il faut en plus décrire les garde-fous. Les outils de productivité ne sont pas visés : « Efficiency gains through the use of these tools is not the focus of this section. » [Steamworks Content Survey]
- La révision de janvier 2026 recentre le formulaire sur ce que le joueur voit : illustrations, son, récit, traduction, contenu du jeu et matériel marketing de la page Steam. Une case par type, et un texte à rédiger qui s'affiche sur la page du jeu. [GamingOnLinux 2026]
- Exemples de textes affichés : Anno 117 indique que des outils d'IA ont aidé à créer certains assets du jeu. [VGC Anno 117 2025] Black Ops 7 dit la même chose sans préciser, ce que les joueurs ont reproché. [VGC Black Ops 7 2025]

## Conséquences pour Dubito

1. **Méthode hybride « matière IA, forme script ».** Nano Banana Pro produit des **matières planes** : parchemin clair, noyer sombre, velours ou plaque bordeaux, laiton brossé, cire. Ces matières sont vues de face, sous une lumière égale, et tuilables si besoin (méthode D-116 : raccords fondus par script). Coins, filets de laiton, biseaux et marges 9-slice sont **dessinés par script** (D-130), puis la matière est posée dans la forme. On obtient des contours identiques entre les trois boutons, ce que demande D-151. Sources : [Framesprite 2026], [Unity uGUI], [Beastieball 2024].
2. **Ce qu'on garde en asset (texture Unity détourable)** :
   - les matières de fond des trois boutons, de la bande publique et des panneaux du pupitre ;
   - le sceau de cire (déjà D-130) ;
   - de petits ornements fixes **sans texte ni chiffre**, par exemple une applique de laiton ou une plaque d'étiquette de juge vide.

   Les chiffres et les noms sont toujours posés par TextMeshPro. Sources : [Google 7 conseils 2025], [Framesprite 2026], [Schmid 2026].
3. **Ce qui reste en référence de style seulement** :
   - écrans complets ;
   - boutons entiers dans chaque état ;
   - jauge de Douter ;
   - cadres complexes ;
   - icônes (marteau, sablier, flèche du tas) ;
   - badges avec texte ;
   - typographie.

   Ces éléments sont refaits par script ou dans Unity d'après la référence. Les icônes sont redessinées en formes simples, parce qu'à petite taille un détail généré devient du bruit (leçon d'Inscryption). Sources : [Inscryption 2022], [Framesprite 2026], [SpriteCook 2026]. À arbitrer : **D-153** (l'étude dit lesquels : voici la liste proposée).
4. **États par le moteur, pas par l'image.** Une texture par bouton (état normal). Survol : éclaircissement léger et filet plus clair. Appui : décalage de 1 à 2 px vers le bas avec une ombre intérieure. Indisponible : désaturé mais lisible (D-135). Focus : liseré ajouté par-dessus. Maintien de Douter : Image *Filled* horizontale couleur ivoire. Si on veut une **référence** d'états, la générer en un seul appel, sous forme de planche à partir du bouton maître validé (seule référence, rôle annoncé). Comparer les contours en superposition. Sources : [Framesprite 2026], [Unity uGUI], [Google 7 conseils 2025].
5. **Prompt type pour une matière ou un élément isolé (une variante, D-111).** Le prompt se compose de quatre blocs fixes et d'un bloc variable :
   - (a) **verrou de style**, recopié mot pour mot : « stylized hand-painted 3D game material, soft painted texture, warm courtroom palette » + couleurs hex de la charte ;
   - (b) **cadrage** : « single isolated element, strictly front-facing orthographic view, no perspective, flat even shadowless lighting, no cast shadow, no reflections of the surroundings, centered with wide margin » ;
   - (c) **fond** : « perfectly flat uniform pure green #00FF00 background, no gradient, no green on the object » ;
   - (d) **interdits** : « no text, no letters, no numbers, no symbols, no frame unless asked » ;
   - (e) **variable** : la matière ou l'élément.

   Référence : `05-doute-maintien.png` avec le rôle « style et matières seulement ». En 2K, avec le nom et l'identifiant Flow notés dans `PROMPTS.md`. Sources : [Schmid 2026], [Google 7 conseils 2025], [DeepMind guide], [Unity AI UI 2026].
6. **Détourage.** Fond vert retiré par script, car la palette de Dubito ne contient pas de vert. Mais le laiton et le vernis peuvent refléter le vert. Pour ces matières, générer sur un gris neutre moyen et découper avec le **masque géométrique du script** : un rectangle arrondi suffit pour tout le pupitre. Garder un alpha progressif sur les bords, et non un seuil dur comme pour les autocollants de Schmid, car l'interface se pose sur une scène 3D. Ce point est une déduction à tester. Sources : [Schmid 2026], [Unity uGUI].
7. **Résolution et import.** Générer en 2K (4K réservé à Ultra, voir recherche Flow du 27 novembre), recadrer la matière, réduire à environ 2 fois la taille d'affichage en 1080p, regrouper en Sprite Atlas. Fond de bouton : *Tiled* si le grain doit rester à l'échelle, *Sliced* si les bordures sont peintes. Vérifier à la résolution de revue D-174. Sources : [Unity uGUI], [Unity 9-slice], [Unity Card Shark 2021].
8. **Ornement jamais sous le texte.** Le grain du bois et les fibres du parchemin restent faibles dans la zone du libellé. Les filets de laiton restent au bord. Le contraste du texte ivoire sur noyer sombre et sur bordeaux est à mesurer : viser au moins 4,5:1, à confirmer par un test. Une matière correspond à une fonction et ne sert jamais à décorer ailleurs, pour qu'on ne confonde pas un décor avec un bouton. Sources : [Furniss 2014], [GAG formatage], [Beastieball 2024].
9. **Spectral reste la police**, à tester pour les chiffres. Les recommandations d'accessibilité préfèrent un sans-serif pour les textes courts. Pentiment montre qu'une police d'ambiance passe avec une base lisible. Tester Spectral à 18 et 24 px sur les trois matières, surtout pour « 31 s », « ×N » et « 7 cartes ». Si les chiffres déçoivent, ajouter un chiffrage plus simple pour les compteurs, et plus tard une option « police simple ». Sources : [GAG formatage], [GAG taille], [Lettermatic Pentiment]. À arbitrer : **D-130 / D-135**, seulement si le test échoue.
10. **Un petit kit de composants, écrit à un seul endroit** (ASSETS §8, règle 1 d'AGENTS). Il comprend :
    - des rôles de couleur pris dans la palette de la charte : fond, surface, texte, accent laiton, danger bordeaux ;
    - un rayon de coin, une épaisseur de filet et un pas d'espacement ;
    - un composant bouton avec ses 5 états ;
    - un traitement de panneau et une étiquette de joueur.

    Les couleurs sont appelées par rôle dans le code, pas recopiées dans chaque élément. Sources : [Beastieball 2024], [Framesprite 2026].
11. **Pas de surcharge « fantasy » dans les prompts.** Bannir des prompts d'interface : filigrane doré, runes, rivets, ferrures, cuir vieilli, dorure ornée. Les matières de la charte (D-95) suffisent. Sources : [SummerEngine 2026], [Furniss 2014].
12. **Traçabilité des images générées.** Un dossier `art/ui/gen/` pour les assets retenus. Un manifeste par fichier : identifiant Flow, prompt, retouches, statut « référence » ou « asset ». Les références restent hors du projet Unity, pour qu'aucune ne soit livrée par erreur. Une relecture humaine avant chaque version publique. Sources : [Layer Unity], [VGC Anno 117 2025], [Engadget Clair Obscur 2025], [itch.io Deleted Move 2026].
13. **Déclaration Steam précise.** Cocher « pré-généré » (déjà nécessaire avec D-116, les figures des cartes et Meshy). Dans le texte public, dire **où** l'IA a servi : « textures de matières (bois, tissus, parchemin) et de l'interface, figures des cartes, base de certains modèles 3D, retouchées et intégrées par l'équipe ». Le flou a été reproché à Black Ops 7. Le jeu ne peut pas concourir aux Indie Game Awards, qui excluent tout jeu fait avec de l'IA générative. Sources : [Steamworks Content Survey], [GamingOnLinux 2026], [VGC Black Ops 7 2025], [Engadget Clair Obscur 2025]. À arbitrer : **D-153** (texte de la déclaration à valider par le propriétaire avant la page Steam).
14. **Ordre de production proposé.**
    1. Finir la retouche D-151 sur 05 (référence maîtresse de style).
    2. Générer 4 à 5 matières isolées : parchemin, noyer, bordeaux, laiton, ivoire de la jauge.
    3. Créer par script les formes 9-slice et le bouton maître.
    4. Monter le pupitre dans Unity avec les états du moteur.
    5. Préparer la capture à la résolution de revue D-174 pour la validation du propriétaire.

    Sources : [SpriteCook 2026], [Framesprite 2026], [Unity AI UI 2026].

## Incertitudes à tester

- Qualité du détourage de Nano Banana Pro sur le laiton et l'ivoire (reflets verts, franges). À comparer : fond vert contre fond gris neutre avec masque du script.
- Les matières générées sont-elles vraiment tuilables et assez « vues de face » ? Le modèle ajoute souvent un éclairage ou une perspective. Effet de répétition visible au centre d'un bouton large en *Tiled* ?
- Lisibilité réelle de Spectral pour les chiffres à 18 px sur noyer sombre, et contraste mesuré des trois boutons.
- Une image de référence **non livrée** relève-t-elle de la déclaration Steam ? Le texte de Valve vise le contenu livré et vu par le joueur. Probablement non, mais aucune source ne le dit en clair.
- Perception par les joueurs d'une interface aux matières générées dans un petit jeu entre amis : aucun avis Steam trouvé sur le sujet (échantillon trop petit, adresse JSON bloquée).
- Non consultés : talks GDC complets (Hearthstone, Inscryption, réservés aux membres), Reddit (inaccessible à l'outil de recherche), Polycount, Game UI Database (refus d'accès automatique, erreur 403). Une seconde passe par un autre outil pourrait les ajouter.

## Sources

Consultées le 3 et le 4 décembre 2026. Les dates sont celles de publication quand elles sont connues.

- [Furniss 2014] Game Developer, 15/12/2014, [Building context: toy-like interfaces in games](https://www.gamedeveloper.com/design/building-context-toy-like-interfaces-in-games) : friction utile (Papers, Please), décor confondu avec les boutons, styles mélangés.
- [Beastieball 2024] Game Developer, 12/11/2024, [Deep Dive: visual language in the UI of Beastieball](https://gamedeveloper.com/art/deep-dive-developing-a-clear-and-consistent-visual-language-in-the-ui-of-beastieball) : système réutilisé, forme unique, palette par index, coût en lisibilité.
- [Unity Nobbs 2022] Unity, 25/11/2022, [How to immerse your players through effective UI and game design](https://unity.com/blog/games/how-to-immerse-your-players-through-effective-ui-and-game-design) : interface fonctionnelle dans la direction artistique, conventions, peu de texte.
- [GDC Vault Hearthstone] GDC 2015, [Hearthstone: How to Create an Immersive User Interface](https://gdcvault.com/play/1022036/Hearthstone-How-to-Create-an) : description seule, non utilisée comme preuve.
- [Inscryption 2022] Game Developer, 14/03/2022, [Inscryption – Daniel Mullins Games](https://www.gamedeveloper.com/design/inscryption---daniel-mullins-games) : lisibilité des cartes, texte supprimé, icônes.
- [Cultist Simulator 2018] Game Developer, 22/05/2018, [Why the Cultist Simulator devs built their game on a house of cards](https://gamedeveloper.com/design/why-the-i-cultist-simulator-i-devs-built-their-lovecraftian-game-on-a-house-of-cards) : interface minimale, immersion, budget.
- [TechRadar Balatro 2024] TechRadar, 28/02/2024, [Balatro review](https://www.techradar.com/gaming/balatro-review) : lisibilité, effets désactivables, cartes à fort contraste.
- [Unity Card Shark 2021] Unity, 27/09/2021, [Card Shark case study](https://unity.com/resources/card-shark-case-study) : art fait main scanné, Sprite Atlas (3 Go → 0,9 Go), sprites dans TextMeshPro.
- [Lettermatic Pentiment] Lettermatic, 2022, [Pentiment custom fonts](https://lettermatic.com/custom/pentiment) : cinq polices, base lisible, option d'accessibilité.
- [GAG formatage] Game Accessibility Guidelines, sans date, [Use simple clear text formatting](https://gameaccessibilityguidelines.com/use-simple-clear-text-formatting/) : sans-serif pour les textes courts, fond calme, pas de police fantaisie.
- [GAG taille] Game Accessibility Guidelines, sans date, [Use an easily readable default font size](https://gameaccessibilityguidelines.com/use-an-easily-readable-default-font-size/) : 28 px en 1080p comme plancher (télé), taille réglable.
- [SummerEngine 2026] SummerEngine, 29/08/2026, [A dark fantasy RPG UI panel](https://www.summerengine.com/asset-store/a-dark-fantasy-rpg-ui-panel-24dd560a) : exemple de prompt d'interface générique surchargé.
- [VGC Black Ops 7 2025] VGC, 15/11/2025, [Fans think Black Ops 7 is filled with generative AI art](https://www.videogameschronicle.com/news/it-honestly-sucks-fans-think-call-of-duty-black-ops-7-is-filled-with-generative-ai-art) : cartes de profil et icônes critiquées, déclaration Steam vague.
- [VGC Anno 117 2025] VGC, 17/11/2025, [AI-generated art in Anno 117 was a placeholder](https://www.videogameschronicle.com/news/ubisoft-says-ai-generated-art-in-anno-117-was-a-placeholder-which-slipped-through-our-review-process) : image provisoire livrée par erreur, texte de la déclaration Steam.
- [Engadget Clair Obscur 2025] Engadget, 22/12/2025, [Indie Game Awards takes back two trophies from Clair Obscur](https://www.engadget.com/gaming/the-indie-game-awards-snatches-back-two-trophies-from-clair-obscur-over-its-use-of-generative-ai-164730842.html) : textures provisoires générées, règlement excluant l'IA.
- [Steamworks Content Survey] Valve, page consultée le 03/12/2026, [Content Survey](https://partner.steamgames.com/doc/gettingstarted/contentsurvey) : pré-généré et généré en direct, outils de productivité exclus.
- [GamingOnLinux 2026] GamingOnLinux, 17/01/2026, [Valve tweak Steam AI disclosure form](https://gamingonlinux.com/2026/01/valve-tweak-steam-ai-disclosure-form-for-developers-to-clarify-its-for-content-consumed-by-players) : révision de janvier 2026, contenu vu par le joueur, texte public.
- [AI Studio doc] Google, page consultée le 03/12/2026, [Image generation](https://aistudio.google.com/docs/image-generation) : Gemini 3 Pro Image, 1K/2K/4K, 14 références, SynthID, aucune mention d'alpha.
- [Google 7 conseils 2025] Google, 20/11/2025, [7 tips to get the most out of Nano Banana Pro](https://blog.google/products/gemini/prompting-tips-nano-banana-pro/) : rôle de chaque référence, texte exact, limites sur les petits textes, série image par image.
- [DeepMind guide] Google DeepMind, sans date, [Nano Banana prompt guide](https://deepmind.google/models/gemini-image/prompt-guide/) : texte entre guillemets, sujets nommés pour la cohérence, 2K/4K.
- [Schmid 2026] Philipp Schmid, 19/01/2026, [Transparent PNG stickers with Nano Banana Pro](https://www.philschmid.de/generate-stickers) : fond vert, retrait HSV, nettoyage des bords, limites.
- [SpriteCook 2026] SpriteCook (éditeur), 11/08/2026, [Generate game UI with AI, from concept to components](https://www.spritecook.ai/blog/generate-game-ui-with-ai) : concept d'abord, composants à part, demandes ciblées, 9-slice.
- [Framesprite 2026] Framesprite (éditeur), mis à jour le 16/11/2026, [Game UI button state art checklist](https://www.framesprite.com/guides/game-ui-button-state-art-checklist) : forme maîtresse, états déduits, focus, libellés dans le moteur.
- [Layer Unity] Layer (éditeur), 2026, [Layer + Unity](https://layer.ai/integrations/unity) : dossier dédié aux assets générés, relecture avant sortie, 9-slice dans Unity.
- [Unity AI UI 2026] Unity, 13/05/2026, [Unity AI: UI Generator](https://unity.com/blog/unity-ai-ui-generator) : consignes négatives, étapes, droits et déclarations à la charge du développeur.
- [Unity uGUI] Unity, uGUI 2.0, [Visual Components](https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/UIVisualComponents.html) : Image *Simple*, *Sliced*, *Tiled*, *Filled*.
- [Unity 9-slice] Unity 6.2, [9-slice a sprite](https://docs.unity3d.com/6000.2/Documentation/Manual/sprite/9-slice/9-slice-sprite.html) : ce qui s'étire en *Sliced* et ce qui se répète en *Tiled*.
- [itch.io Deleted Move 2026] itch.io, novembre 2026 (date exacte non affichée), [Directing a game with AI](https://txttt.itch.io/deleted-move/devlog/1782805/deleted-move-directing-a-game-with-ai-decisions-revisions-and-the-final-cut) : texture validée seulement dans le moteur, mentions IA trompeuses.
- Avis Steam, 03/12/2026 : première page des avis négatifs les mieux notés sur steamcommunity.com pour Liar's Bar (3097560), Balatro (2379780), Inscryption (1092790) et Darkest Dungeon (262060). Aucune mention d'interface « cheap » ou « IA ». L'adresse `appreviews?json=1` renvoyait vers l'accueil du magasin.
