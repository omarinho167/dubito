# Comment le juge tient et joue ses cartes : étude et proposition (3D.1)

Étude du 29 novembre 2026, faite avant toute nouvelle production : le bricolage direct dans Unity (IK réglée à l'œil) a échoué. Sources : la vidéo Liar's Bar du propriétaire, avec 12 images d'adversaires et une séquence de 13 images d'un coup joué toutes les 0,5 s. Ces images restent hors du dépôt, dans `art/references/liars-bar/hands/`. On s'appuie aussi sur la fiche personnage (ASSETS §5) et sur le juge v2, dont le squelette a 30 os de doigts.

## 1. Ce qu'on observe (Liar's Bar)

**Adversaires** : une seule main tient un petit paquet de 3 à 5 cartes. Trois prises reviennent :

| Prise | Fréquence | Description |
|---|---|---|
| **Basse, sur la table** | la plus courante | Avant-bras posé sur le bord de la table, main à plat au-dessus du paquet. Les cartes sont presque à l'horizontale, pincées entre le pouce (dessous) et les doigts (dessus), et dépassent nettement des doigts vers le centre de la table. |
| **Levée, « je regarde mes cartes »** | de temps en temps | Avant-bras relevé, main à hauteur de la poitrine ou de l'épaule. Le paquet est presque vertical, tenu par le coin bas : pouce côté faces, doigts derrière. Les cartes sortent largement au-dessus du poing. |
| **Posées sous la main** | parfois | Paquet posé à plat sur la table, bout des doigts dessus. |

L'**autre main** reste posée sur la table (à plat ou doigts repliés), ou fait un geste (menton, pointer).

**Le joueur, en vue à la 1re personne**, pendant un coup (environ 3 s) :

1. Au repos, la main gauche tient le paquet bas, en bas à gauche de l'écran, et la main droite est posée.
2. « Regarder ses cartes » lève la main gauche au centre et ouvre l'éventail.
3. Pour jouer, la main droite vient pincer les cartes choisies dans l'éventail, puis les lance au centre.
4. Les deux mains reviennent au repos.

**Ce qui rend la prise crédible :**

- La main ne couvre que le **coin bas** du paquet : la plus grande partie des cartes dépasse.
- Le pouce et les doigts sont **de part et d'autre** du paquet, jamais devant lui.
- Le poignet est **cassé** : la main n'est pas dans l'axe de l'avant-bras.
- Le bras est **posé ou plié près du corps**, jamais tendu dans le vide.
- Chaque prise est une **pose fixe**, pas un réglage calculé à chaque image.

## 2. Pourquoi nos essais ont échoué

1. **Le paquet était flottant** : l'ancre `HandFan` était fixée devant la poitrine, puis on tirait la main vers elle par IK. Dans un jeu, on fait l'inverse : le paquet est **accroché à la main**.
2. **La forme de la main était calculée** (angle du poignet, direction des doigts, courbure) avec des réglages sans référence visuelle. Les jeux, eux, utilisent des **poses de main préparées** par un animateur.
3. **L'éventail était large** (13 cartes sur un grand arc), alors qu'un paquet serré tient dans la main.
4. **On a tout testé en même temps** (modèle, squelette, IK, doigts, disposition des cartes) au lieu de valider chaque étape en image.

## 3. Proposition de conception

### 3.1 Principe : méthode standard des jeux

- **Accroche du paquet** : un point d'accroche (`CardSocket`) est fixé sur l'os de la main droite, entre le pouce et l'index. Les cartes de l'adversaire sont des **enfants** de ce point : elles suivent la main sans calcul.
- **Poses préparées dans Blender**, une par état. Une pose couvre le bras et la main, doigts compris. On les exporte en courts clips Humanoid d'une image, joués sur une couche de l'Animator avec un masque bras et main. Il n'y a plus de calcul de poignet ni de doigts en jeu.
- **IK seulement en finition**, si besoin, pour coller exactement la main au bord de la table. Elle ne sert plus à fabriquer la prise.

### 3.2 États d'un adversaire et poses

| État | Main droite (paquet) | Main gauche |
|---|---|---|
| **Attente** (par défaut) | Pose « paquet bas » : avant-bras sur le bord de la table, paquet presque horizontal, pincé (pouce dessous, doigts dessus), cartes dépassant vers le centre | Pose « main posée » à plat sur la table |
| **Regarde ses cartes** (variation d'attente, et pendant son tour) | Pose « paquet levé » : main à hauteur de poitrine, paquet presque vertical tenu par le coin bas | Posée, ou au menton (« méfiant ») |
| **Joue** | Garde le paquet | Pose « pince » : va prendre les cartes dans le paquet et les lâche au centre (court clip) |
| **Doute** | Garde le paquet | Pose « pointe » vers l'accusé, ou « poing » sur le marteau |
| **Réaction** (rire, colère) | Garde le paquet, bras qui suit le corps | Libre (geste de la réaction) |
| **Sans cartes** | Pose « main posée » | Pose « main posée » |

### 3.3 Paquet

- Petit éventail **serré** : un arc d'environ 15° au maximum. Son épaisseur suit le nombre de cartes, et le nombre exact reste affiché au-dessus du joueur (D-92).
- **Taille** : les cartes restent au format poker (0,063 × 0,088 m). La main du juge v2 est plus grande ; la pose doit laisser **au moins 70 % de la carte visible**.

### 3.4 Tes propres mains (1re personne, D-88)

Mêmes mains et mêmes poses, vues de près :

- main gauche « paquet bas » en bas à gauche de l'écran ;
- main droite posée sur la table ;
- au survol, la main gauche se lève, et l'effet loupe ouvre l'éventail (D-91) ;
- pour jouer, la main droite pince les cartes sélectionnées et les lance au centre.

## 4. Étapes proposées, chacune validée en image avant la suivante

1. **Poses dans Blender** : sur le juge v2, préparer « paquet bas », « paquet levé », « main posée », « pince », « pointe » et « poing », avec un paquet de 5 cartes accroché à la main. Rendus de face, depuis un siège et en gros plan. **Le propriétaire valide.**
2. **Export** des poses en clips Humanoid, et accroche `CardSocket` sur l'os de main.
3. **Unity** : couche d'Animator masquée sur le bras et la main, paquet enfant de l'accroche, passage d'un état à l'autre. Captures en mode Play. **Le propriétaire valide.**
4. **Ensuite** : le jeu à la 1re personne et les clips « jouer » et « douter » ; les gestes filmés en vidéo viendront plus tard (DA.4).

On retire le placement actuel par IK (`SeatedOpponentHands`) une fois l'étape 3 validée.
