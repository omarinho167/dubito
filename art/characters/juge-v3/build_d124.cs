using UnityEngine;
using UnityEditor;
using UnityEditor.SceneManagement;
using Dubito.EditorTools;
if(Application.isPlaying) throw new System.InvalidOperationException("Build requires Edit Mode");
// Reopen production scene to discard temporary inspection cameras/poses, never save a test scene.
EditorSceneManager.OpenScene("Assets/Dubito/Scenes/Table.unity");
DubitoAssetBuilder.BuildAll(false);
DubitoTableSceneBuilder.Build();
return AnimationUtility.GetEditorCurve(AssetDatabase.LoadAssetAtPath<AnimationClip>(JudgeHandPoseBuilder.Folder+"/Pose_paquet_bas.anim"),EditorCurveBinding.FloatCurve("",typeof(Animator),"RightHand.Index.1 Stretched")).Evaluate(0);
