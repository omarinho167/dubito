# Dubito : assets de la V1

> Ce qu’il faut à l’écran, d’où ça vient et qui le fait. La table de test en formes simples est décrite au §1. La charte et le décor choisis figurent aux §6–7.
> Ce que le joueur voit : [UX.md](UX.md). Méthodes de fabrication : skills listés par `dubito-route`.

## 1. Phase 2 : table jouable (greybox)

| Asset | Contenu | Source | Qui |
|---|---|---|---|
| **Pièce neutre** | Sol, 4 murs sombres, plafond. Aucune fenêtre ni thème. | Formes simples dans Unity | Claude |
| **Lumière** | Une suspension chaude au-dessus de la table (lumière principale avec ombres), ambiance faible. La table est l'endroit le plus éclairé. | Unity (URP) ; abat-jour simple modélisé dans Blender | Claude ; Codex pour l'abat-jour |
| **Table** | Ronde, plateau + pied central, couleur unie (tapis de jeu). | Formes simples (Unity ou Blender) | Codex |
| **Chaise** | Une chaise, dupliquée pour les 6 places. **Test** : modélisée d'après des photos du propriétaire (D-41). Repli : formes simples. | Blender, d'après photos | Codex (photos : propriétaire) |
| **Carte (modèle)** | Carte fine aux coins arrondis, une face recto et une face verso (deux matériaux). | Blender | Codex |
| **Faces des cartes** | 52 faces + 1 dos. Valeurs A, 2…10, J, Q, K (RULES §1) en grand au centre et en petit dans deux coins opposés (lisibles en éventail) ; pour J, Q, K, la figure illustrée remplace la valeur au centre (greffier, avocate, juge, D-97), sources dans `art/cards/ref/` ; symboles ♣ ♦ ♥ ♠, rouges pour ♦ ♥, noirs pour ♣ ♠ (le symbole suffit, UX §8). Dos : parchemin crème, cadre bordeaux, sceau de cire au centre (D-97). | Générées par script (D-42) | Codex |
| **Adversaires** | Mannequin **Y Bot** de Mixamo, un par siège, teinté de la couleur du siège, assis au repos. | Mixamo (Adobe), téléchargé par le propriétaire (D-43) | Propriétaire → Claude (import) |
| **Animations** | Assis au repos (obligatoire) + 2 ou 3 réactions assises (penser, rire, désapprouver). | Mixamo | Propriétaire → Claude |
| **Interface** | Panneau d'action, annonce, chronos, bannières, noms. Police par défaut de TextMesh Pro (Liberation Sans, licence OFL). | Unity uGUI | Claude |
| **Sons** | Aucun en phase 2 (phase 5). | — | — |

## 2. Dimensions de référence

En mètres, pour que tout s'assemble sans retouche :

| Élément | Valeur |
|---|---|
| Table | diamètre 1,6 ; hauteur 0,75 |
| Assise de chaise | hauteur 0,45 |
| Distance centre de la table → bassin d'un joueur assis | 1,05 |
| Yeux d'un joueur assis (caméra) | hauteur ≈ 1,15 |
| Carte | 0,063 × 0,088 (format poker), épaisseur visuelle ≈ 0,001 |
| Pièce | environ 6 × 6, hauteur 3 |

## 3. Fournis par le propriétaire

1. **Photos de chaise** : 1 de face et 1 de côté (et 3/4 si possible), chaise entière, fond dégagé. À déposer dans `art/chair/ref/`.
2. **Mixamo** (compte Adobe), à déposer dans `art/mixamo/` :
   - personnage **Y Bot** : *Download* → Format **FBX for Unity (.fbx)**, Pose **T-pose** ;
   - animations : avec **Y Bot sélectionné**, chercher « sitting » et appliquer **Sitting Idle** + 2 ou 3 réactions assises. Pour chacune : *Download* → **FBX for Unity**, **Without Skin**, 30 images/s.

Licence Mixamo : libre de droits dans un jeu, redistribution des fichiers bruts interdite ; le propriétaire accepte de les versionner dans le dépôt public (D-44).

## 4. Plus tard

Pour les personnages et le décor du tribunal, voir §5–7. Les sons relèvent de la phase 5 (UX §7).

## 5. Personnage jouable (fiche DA.6)

Vue cible : `art/style/2-tribunal/A-maquette-jeu.png` (D-93).

Un seul personnage, le juge (D-83, D-89), sur toutes les places, varié par textures (D-80). Pensé pour être vu **en buste au-dessus de la table, de près** (caméra plus large, D-90). Étude : `docs/research/2026-11-28-ETUDE-LIARS-BAR.md`.

| Élément | Exigence |
|---|---|
| Silhouette | Celle du juge actuel : maigre, voûté, perruque à rouleaux, lunettes rondes à monture moyenne (D-118), veste noire, ceinture rouge. |
| Mains | **Taille réelle** (D-118) et simples, sans détail fin : main de la longueur du visage (menton → racine des cheveux), main ouverte ≈ 2 × la hauteur d'une carte ; jamais géantes. 5 doigts bien séparés. Mêmes mains pour les adversaires et pour **tes mains à l'écran** (D-88). |
| Os | Squelette Humanoid + 3 os par doigt. Poses de main préparées : tenir le paquet, main à plat, pointer, poing, tapoter. |
| Cartes des adversaires | **Paquet serré tenu dans une main** (D-92), attaché à l'os de la main, épaisseur selon le nombre ; l'autre main libre. Nombre exact affiché en 3D au-dessus du joueur (RULES §9). |
| Tes cartes | Tenues par tes mains visibles, effet loupe à la souris (UX, D-91). |
| Visage | Lisible de 1 à 2 m. **4 expressions** (D-103) : neutre, méfiant, rire moqueur, colère ; référence `art/style/2-tribunal/E-expressions.png`. Technique (os, formes ou textures) : au test du pipeline. |
| Variantes | **Couleur de veste par siège** (D-103) : rouge, bleu nuit, vert, prune, ocre, gris ardoise ; tout le reste identique. Référence `art/style/2-tribunal/V-variantes.png`. |
| Animations | Attente assise (2 ou 3 variantes), tête qui suit celui qui parle, jouer (poser des cartes au centre), douter (pointer ou taper la table), réactions à la révélation (rire, colère, dépit), victoire. |
| Budget | Environ 25 000 triangles, 1 ou 2 matériaux, texture 2K. |

## 6. Charte de style (D-95)

Planche : `art/style/charte/charte-v1.png` ; matières et objets de référence : `art/style/charte/C-matieres.png`.

| Élément | Règle |
|---|---|
| Rendu | 3D stylisée, textures peintes douces, sans contours (D-78). |
| Formes | Rondes, généreuses, légèrement exagérées, peu de détails fins. |
| Matières | Bois verni, velours rouge, laiton, parchemin, laine noire ; pas de métal chromé. |
| Lumière | Spot ambre au-dessus de la table, ombres bleu-gris douces (D-74) ; fond sombre mais jamais noir pur (D-54). |
| Table | Plateau en **bois verni** (plus de tapis vert). |

| Couleur | Hex | Usage |
|---|---|---|
| Nuit chaude | `#1A1316` | Fonds, coins sombres |
| Brun d'ombre | `#422620` | Boiseries dans l'ombre |
| Bois verni | `#8B5A3C` | Table, chaises, balustrades |
| Spot ambre | `#F2C27B` | Lumière principale, reflets chauds |
| Peau | `#E0B08C` | Mains, visages |
| Perruque | `#EDE6DA` | Perruques, jabots, cartes |
| Veste noire | `#1E1B22` | Vestes des juges |
| Rouge justice | `#9E2A2B` | Rideaux, ceintures, velours |
| Laiton | `#C9A24A` | Lampe, horloge, détails métal |
| Ombre froide | `#3E4357` | Ombres, contre-jour |

## 7. Décor du tribunal (D-96)

Vue d'ensemble de référence : `art/style/2-tribunal/D-salle.png`. Style : charte §6.

- **Salle** : grande salle d'audience, **vide, la nuit** ; aucun personnage hors des joueurs.
- **Centre** : table ronde en bois verni, chaises hautes en bois à assise de velours rouge (une par joueur), lampe suspendue en laiton (spot ambre, seule lumière forte).
- **Autour** : enceinte de balustrades autour de la table, banc du juge surélevé derrière (horloge en laiton, rideaux rouges), bancs du public vides, hautes fenêtres en arc avec clair de lune bleu.
- **Objet de jeu** : **marteau du juge** posé sur la table ; il frappe quand un joueur doute (son et animation à définir avec l'interface).
- Dimensions de la table et place de la caméra : à fixer avec le test de caméra plus large (D-90).

## 8. Interface du tribunal

La finition des commandes du pupitre suit [D-151](DECISIONS.md#2026-12-03--reprise-de-la-conception-visuelle). Les [maquettes de l’interface en partie](../art/style/ui/da7/NOTES.md#maquettes-de-linterface-en-partie-validées) donnent les références de table, de révélation plein écran et de menu Échap. Les [variantes du catalogue DA.7](fiches/DA.7-inventaire-maquettes.md#variantes-qui-changent-la-lecture) indiquent quels gabarits réutiliser.

## 9. Sons (UX §7, D-196)

| Moment | Fichier(s) dans `unity/Assets/Dubito/Audio/Resources/Sounds/` | Source |
|---|---|---|
| Début de partie | `card-shuffle` | Kenney Casino Audio (CC0) |
| Poser des cartes | `card-place-1` à `4` | Kenney Casino Audio (CC0) |
| Retourner une carte (révélation) | `card-slide-5` à `7` | Kenney Casino Audio (CC0) |
| Verdict du doute | `gavel` | synthétisé pour Dubito (ffmpeg) |
| Ramasser le tas | `card-shove-1`, `2` | Kenney Casino Audio (CC0) |
| Défausser | `card-fan-1` | Kenney Casino Audio (CC0) |
| Victoire | `confirmation-004` | Kenney Interface Sounds (CC0) |
| 10 dernières secondes de son tour | `tick-001`, puis `tick-002` sous 3 s | Kenney Interface Sounds (CC0) |
| Action refusée, menu Échap | `error-004`, `open-002`, `close-002` | Kenney Interface Sounds (CC0) |

Licences recopiées dans `unity/Assets/Dubito/Audio/LICENSES.txt`. Pas de musique en V1.
