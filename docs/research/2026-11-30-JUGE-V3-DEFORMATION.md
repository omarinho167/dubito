# Juge v3 : axes locaux et contrôle de déformation

Recherche du 2026-11-30, dans le cadre de la [fiche 3D.1 validée](../fiches/3D.1-juge.md). Elle conserve l'autorité sur les méthodes autorisées ; cette note ne la modifie pas.

- L'API Blender distingue la matrice de repos (`Bone.matrix_local`) des rotations de pose. Une rotation identique en Euler X sur chaque doigt ne tient donc pas compte des rolls différents.
- Méthode testée : normale de paume calculée à partir des métacarpiens index/auriculaire et du poignet/majeur ; axe de flexion perpendiculaire à cette normale et à la phalange, ramené dans la base locale de chaque os. Pouce traité par une direction d'opposition vers l'auriculaire.
- Les matrices objet du FBX ont été appliquées aux données, sans changer la topologie ni les poids. Échelles finales unitaires. Les rendus utilisent Cycles GPU OptiX, sans Preserve Volume ajouté.
- Les six poses préparatoires révèlent encore des plis sévères. Un rendu sans normal map exclut cette texture comme cause des plis observés. Cela **ne prouve pas** que toute pose acceptable est impossible ; cela interdit de déclarer ces poses validées.
- Le poing modéré testé (60°/65°/40°) étire 87 arêtes de la main gauche à plus de deux fois leur longueur au repos ; maximum 4,32. Les arêtes de moins de 0,5 mm sont exclues de ce calcul.
- La retouche des poids proposée par le brief n'a pas été essayée : elle contredit « maillage et poids Meshy gardés tels quels » dans la fiche D-122. Pas de nouvel outil, de nouveau rig ou de réduction substitué.
- Unity recommande de vérifier l'association des os facultatifs et les doigts même si l'Avatar est valide. Ce contrôle n'a pas été réalisé pour le v3 : arrêt avant remplacement du FBX.
- URP attend Metallic dans R et Smoothness dans A. La carte préparatoire assemble les données Meshy sans cuisson ; base color/normal natives 4096², metallic/roughness natives 2048², dupliquées 2× pour le conditionnement 4096².

Preuves et limites détaillées : [rapport](../../art/characters/juge-v3/REPORT.md), scripts et mesures dans le même dossier.

Sources officielles consultées :

- [Blender API : PoseBone](https://docs.blender.org/api/current/bpy.types.PoseBone.html?highlight=bpy+bone) — matrices et rotations de pose (page repérée via la recherche ; plusieurs ouvertures directes de docs.blender.org ont renvoyé HTTP 402).
- [Unity 6000.3 : importer un Humanoid et vérifier son Avatar](https://docs.unity.com/en-us/engine/6000.3/manual/assets-and-media/asset-types/models/importing/configuringthe-avatar).
- [Unity 6000.3 : canaux Metallic/Smoothness](https://docs.unity.com/en-us/engine/6000.3/manual/materials-and-shaders/built-in/shader-built-in-configure-properties/standard-shader-material-parameter-metallic) — cette page couvre aussi le workflow URP.

Recherche complémentaire de retours récents : [discussion de déformation de doigts](https://blender.stackexchange.com/questions/347593/why-is-my-rigged-models-finger-deforming-when-moving-the-fingers). Retour communautaire lu pour comparaison ; aucune de ses corrections n'a été appliquée et il ne sert pas à attribuer définitivement la cause à ce rig.
