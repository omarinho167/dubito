# Intégrer un personnage riggé par Meshy dans Unity (3D.1, juge v3)

Question : comment alléger le juge riggé (206 000 triangles, squelette `unity_humanoid`, 3 os par doigt) pour le jeu sans casser ses poids, et faire marcher ses poses de mains dans Unity Humanoid ?

## Ce qu'on retient

1. **Alléger** : Decimate en mode Collapse garde les groupes de sommets (poids) et les UV, mais floute les poids aux articulations si on descend trop bas. Bonne pratique citée : placer Decimate en haut de la pile et **protéger les zones qui plient** (doigts, poignets, coudes, épaules, visage) par un groupe de sommets. Aucun outil automatique ne garantit une topologie parfaite pour la déformation ; pour un personnage vu de près, vérifier les articulations après coup.
2. **Repli plus propre** : faire réduire le modèle par Meshy (remesh à la cible) puis **re-rigger** sur le maillage réduit (5 + 5 crédits) : les poids sont alors calculés directement sur la géométrie du jeu.
3. **Unity Humanoid** : Unity associe automatiquement les noms d'os ; **vérifier l'association des doigts** dans l'Avatar et corriger à la main ce qui manque. Les axes des doigts doivent être cohérents avec ceux du bras. Les doigts Humanoid ont peu de degrés de liberté (fléchir, écarter) : une pose très tordue peut être simplifiée à l'import.
4. **Poses de mains** : clips d'une image lus sur une couche masquée (méthode D-110, déjà en place) ; alternative : écrire les valeurs de muscles (`HumanPoseHandler`), mais un Animator actif les écrase et les index de muscles sont fragiles. On garde les clips.
5. Notre test de poing dans Blender (rotation sur un axe arbitraire) n'est pas probant : le vrai test est une pose Humanoid dans Unity.

## À tester

- Decimate à environ 40 000 triangles avec doigts et visage protégés : déchirures aux phalanges ?
- Association des 30 os de doigts dans l'Avatar.

## Sources

- [Réduire un modèle IA : Decimate, Remesh ou Smart Topology (Strayspark, 2026)](https://www.strayspark.studio/blog/reduce-polycount-ai-3d-model-blender-decimate-vs-remesh)
- [Retopologie IA : décimer, remailler ou régénérer ? (Voyager)](https://voyager.so/blog/ai-retopology)
- [Guide Decimate (bake3d)](https://bake3d.ai/guides/reduce-polygon-count)
- [Guide de pipeline Meshy vers Unity (dépôt meshy-dev)](https://github.com/meshy-dev/game-asset-pipeline)
- [Test d'acceptation d'un rig IA avant Unity (Tripo)](https://www.tripo3d.ai/blog/unity-rig-export-acceptance-test)
- [Doigts déformés en Humanoid (Unity Discussions)](https://discussions.unity.com/t/animation-fingers-off-mismatch-distorted-when-set-to-humanoid-rig/832695)
- [HumanPoseHandler (doc Unity 6000.6)](https://docs.unity.com/en-us/engine/6000.6/script-reference/unityengine/humanposehandler)
- [Poser des muscles à la main avec HumanPoseHandler (Unity Discussions)](https://discussions.unity.com/t/issues-using-humanposehandler-to-manually-set-muscle-poses/895395)
- [Animer des poses de mains dans Unity (Extra Ordinary)](https://extra-ordinary.tv/2020/10/12/animating-hand-poses-in-unity/)
