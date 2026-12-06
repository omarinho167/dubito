---
name: dubito-3d-pipeline
description: Chaîne complète d'un modèle 3D de Dubito, de l'image Nano Banana au prefab Unity - vues multiples Flow, Meshy 7.1 (API, Ultra, PBR 4K, rig avec os des doigts), finition Blender (réduction, cuisson, textures), import Unity, revue. Pour tout objet, décor ou personnage.
---

# Chaîne 3D de Dubito (image → Meshy → Blender → Unity)

Lire la fiche 3D de l'étape et les décisions qu'elle cite. Le contenu et le style sont dans `docs/ASSETS.md`. Pour le juge v3, partir de la [fiche 3D.1](../../../docs/fiches/3D.1-juge.md), de la [fiche de raccord manchette](../../../docs/fiches/3D.1-juge-manchettes.md) et de l'état d'intégration dans la ROADMAP.

## 0. Choisir la méthode (avant toute image)

| Objet | Méthode |
|---|---|
| Forme tournée ou simple (lampe, marteau, horloge, balustre) | **À la main dans Blender** (profil + Spin/Screw), sans Meshy. Plus propre et gratuit. |
| Objet détaillé vu de près (chaise, table, banc, rideaux) | **Méthode qualité D-114** : vues Flow → Meshy 7.1 multi-vues → Blender (réduction + cuisson). |
| Personnage | Méthode qualité + **rig Meshy avec os des doigts** (§3). |
| Décor modulaire (murs, sol, fenêtres) | Kit à la main dans Blender + plan JSON (`art/decor/`). |

**Jamais** `meshy-t2` + `meshy-n1` pour un objet vu de près (rendu « plastique », bosses). Coûts toujours vérifiés avec `get_balance` et annoncés avant de lancer.

## 1. Images (Flow, Nano Banana Pro)

Mode d'emploi de l'outil : `google-flow-image`. Règles apprises :

- **1 variante par génération** (D-111) ; on corrige en régénérant avec **une seule** consigne changée.
- **Vues** : face d'abord (image validée), puis profil et dos générés **avec la face en référence**. Fond gris uni, lumière plate sans ombre, pose A bras à 45°. 2 à 4 vues ; écarter une vue qui contredit les autres (ex. une marche en trop).
- **Le mot « dos » / « back view » peut être refusé** par le filtre de Flow : écrire « 3D character turnaround, rear view ».
- **Nano Banana recopie les proportions de la référence** : pour changer une taille (mains trop grandes, D-118), la changer **par script** sur l'image (fond uni : découper, réduire autour du poignet, recoller), puis demander à Nano Banana de **nettoyer** seulement. Éviter les adjectifs comme « grandes » : donner une mesure (« main = longueur du visage »).
- **Agrandissement 2K de Flow : à contrôler** ; il ajoute parfois une bande sombre en bas ou décale l'image. Si c'est le cas, effacer la bande par script, ou garder le 1K (suffisant pour Meshy).
- **Blocage « info-panel-overlay »** de l'outil Flow : injecter le CSS correctif par CDP (port 9333), voir la mémoire `flow-hover-overlay-fix` ; à refaire après chaque redémarrage du Chrome de Flow.
- Seul le propriétaire valide les images **avant** de dépenser des crédits Meshy.

## 2. Meshy 7.1 (API)

Le connecteur MCP n'expose pas tout : passer par `tools/meshy/meshy_api.py` (clé `MESHY_API_KEY`, jamais affichée). Il enregistre l'identifiant de la tâche **avant** d'attendre : ne jamais relancer une création sans lire ce fichier (sinon on paie deux fois).

```powershell
python tools/meshy/meshy_api.py multi art/<x>/meshy/task-multi.json <face.png> <profil.png> <dos.png> --polycount 200000
python tools/meshy/meshy_api.py download multi <task_id> art/<x>/meshy/
```

Réglages du script : `ai_model meshy-7.1` (`latest` = 7.1 ; `meshy-7` retiré le 31/12/2026), `geometry_resolution 2k` (Ultra, +5 ; `4k` refusé en multi-vues), `texture_model meshy-7`, `enable_pbr`, `texture_resolution 4k`, `pose_mode a-pose`, `should_remesh` à 200 000 triangles (limite du rig : 380 000) avec `save_pre_remeshed_model` (version complète gardée pour la cuisson). Coût : 30 + 5 = **35 crédits**. À `texture_resolution 4k`, seules la couleur et la normal map sont en 4096 ; métal et rugosité restent en 2048. Un objet sans rig peut aussi passer par le connecteur (`multi_image_to_3d`, `ai_model: latest`).

**Télécharger tout de suite** (Meshy garde 3 jours) dans `art/<x>/meshy/`. Première image envoyée = la face.

## 3. Rig avec os des doigts (personnages)

```powershell
python tools/meshy/meshy_api.py check art/<x>/meshy/task-check.json <task_id_multi>
python tools/meshy/meshy_api.py rig art/<x>/meshy/task-rig.json <task_id_multi> --height 1.82 --skeleton unity_humanoid
```

`check` (1 crédit) dit si le modèle est riggable (bras écartés, debout, de face). `rig` (5 crédits) : `include_fingers: true`, squelette `unity_humanoid` (Avatar Humanoid direct), marche et course en bonus. Ensuite `dubito-character-import`.

**Tester les doigts dans Unity par les muscles Humanoid** (`art/characters/juge-v3/unity_finger_test.cs`, D-124). Vérifier l'Avatar, le poing, l'index et la prise du paquet sur le modèle à livrer. Une rotation locale arbitraire dans Blender a faussé le diagnostic initial des poids. Pour le juge v3, utiliser les clips de muscles Humanoid et la plage de flexion de D-124.

Pour le raccord greffé de D-126, rouvrir la [fiche manchettes](../../../docs/fiches/3D.1-juge-manchettes.md) et les scripts de `art/characters/juge-v3/greffe/`. Contrôler le raccord peau, manchette et revers aux angles et gestes de la fiche. Pour vérifier le paquet, passer au prefab réimporté et à une partie en Play avec `dubito-character-import`.

## 4. Finition Blender

Appliquer la réduction et la cuisson ci-dessous aux objets prévus dans leur fiche. Pour le juge v3, appliquer le choix de maillage et de textures D-122. Mesurer le coût avec six juges en jeu avant de proposer un autre budget.

Scripts réutilisables dans `art/props/scripts/` (lancés en ligne de commande, `--factory-startup --python-exit-code 1`) :

- `decor_props.py -- <objet> prepare|finish|render|verify` : mise à l'échelle calibrée, remesh voxel, réduction, suppression des petits îlots, plateau refait plat si besoin ; cuisson du haut vers le bas en **OptiX** (script du skill `blender-texture-baking`, `bake_maps.run`), QA, export FBX Unity ; `render` refait les vues de revue sans recuire.
- `retexture_wood.py` (D-116) : texture tuilable générée par Nano Banana (raccords fondus par script) recuite à la place d'une couleur ratée ; brillance et relief réglés dans Blender, pas générés.
- `compose_reviews.py <objet…>` : planche `review/comparison.png` (référence + face, dos, profil, volume, dessous).
- Pièges : comparer les objets `bpy` par **nom**, jamais avec `is` ; si une cuisson dit « No valid selected objects », passer par `bake_maps.run`. Une normal map ratée donne des taches triangulaires : la refaire ou l'aplanir.

## 5. Unity

- Import et matériaux URP/Lit : `art/props/scripts/import_unity*.cs`, lancés par `unity command script eval --file <script>` (éditeur ouvert). Supprimer des dossiers Unity les textures propres à Blender (`_M`, `_R`) ; Unity n'utilise que `_BC`, `_N`, `_MetallicSmoothness`.
- Salle : `DubitoCourtroomBuilder` (plan `Art/Decor/salle-layout.json`) appelé par `Dubito/Build Table Scene`.
- Captures : `unity command capture game_view --source camera --camera SeatCamera`, **en Play** pour voir les personnages animés (hors Play ils ne sont pas posés).
- Tests : `dubito-core-tests` ; validation visuelle : `dubito-visual-review`.

## 6. Codex

- Brief complet d'un coup (fichiers, réglages, critère de fin) ; **ne jamais lui écrire pendant qu'il travaille** : un message crée un second tour parallèle qui écrase ses fichiers (et peut payer Meshy deux fois). Pour l'arrêter vraiment : `TaskStop`, puis tuer l'arbre du processus `codex.exe app-server --listen stdio://` du plugin (pas l'application Codex de bureau), puis relancer un agent neuf.
- S'il atteint sa limite d'usage, Claude finit avec ses scripts (§4).
