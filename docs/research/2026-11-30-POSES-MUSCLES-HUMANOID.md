# Poses du juge v3 par clips Humanoid (D-124)

La fiche [3D.1](../fiches/3D.1-juge.md) retient des clips créés dans l'éditeur et lus par la couche masquée existante. Les poids Meshy restent la source.

- `HumanTrait.MuscleName` fournit les noms des muscles sans index codé en dur. Les doigts utilisent toutefois des noms de courbes Animator différents : `Left Index 1 Stretched` devient `LeftHand.Index.1 Stretched`.
- `AnimationUtility.SetEditorCurve` et `EditorCurveBinding.FloatCurve` permettent d'enregistrer les courbes `Animator` dans des `.anim`. Deux clés identiques à 0 et 1/30 s constituent une pose constante ; le masque conserve l'animation assise du reste du corps.
- `HumanPoseHandler` sert uniquement à capturer les muscles des bras lors de la création des assets. Aucun handler ne concurrence l'Animator en jeu. Les doigts sont définis par leurs muscles, avec une flexion minimale de -0,7 conformément à D-124.

Sources primaires consultées le 2026-11-30 :

- [Unity 6000.3 — HumanTrait.MuscleName](https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanTrait.MuscleName.html)
- [Unity 6000.3 — HumanPoseHandler](https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanPoseHandler.html)
- [Unity 6000.3 — AnimationClip.SetCurve](https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationClip.SetCurve.html)
- [Unity 6000.3 — AnimationUtility.SetEditorCurve](https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.SetEditorCurve.html)
- [Unity 6000.3 — EditorCurveBinding.FloatCurve](https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorCurveBinding.FloatCurve.html)
- [UniVRM — implémentation de conversion HumanPose/AnimationClip](https://github.com/vrm-c/UniVRMUtility/blob/master/Assets/UniHumanoid/Scripts/AnimationClipUtility.cs), consultée pour la convention de nommage des doigts ; aucun code tiers ajouté.
