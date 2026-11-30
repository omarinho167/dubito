using System;
using System.Linq;
using UnityEditor;
using UnityEngine;

namespace Dubito.EditorTools
{
    // D-124: editor-only authoring. Runtime uses the Animator; it never writes HumanPose muscles.
    public static class JudgeHandPoseBuilder
    {
        public const string Folder = "Assets/Dubito/Art/Characters/Juge/Poses";
        static readonly string[] Names = { "paquet_bas", "paquet_leve", "pince", "pointe", "poing", "main_posee" };

        public static void Build()
        {
            if (!AssetDatabase.IsValidFolder(Folder))
                AssetDatabase.CreateFolder("Assets/Dubito/Art/Characters/Juge", "Poses");
            var model = AssetDatabase.LoadAssetAtPath<GameObject>(DubitoArtPostprocessor.JudgeModelPath);
            var idle = AssetDatabase.LoadAllAssetsAtPath(DubitoArtPostprocessor.MannequinFolder +
                "Animations/Y Bot@Sitting Idle.fbx").OfType<AnimationClip>().First(c => !c.name.StartsWith("__preview__"));
            var go = UnityEngine.Object.Instantiate(model);
            go.hideFlags = HideFlags.HideAndDontSave;
            var animator = go.GetComponent<Animator>();
            try
            {
                using var handler = new HumanPoseHandler(animator.avatar, go.transform);
                for (int p = 0; p < Names.Length; p++)
                {
                    go.transform.SetPositionAndRotation(Vector3.zero, Quaternion.identity);
                    idle.SampleAnimation(go, 0f);
                    var hips = animator.GetBoneTransform(HumanBodyBones.Hips).position;
                    go.transform.position = new Vector3(-hips.x, .55f - hips.y, -hips.z);
                    // Solve only arms in Unity world space, then capture their Humanoid muscles.
                    // This is an authoring operation; no transform/IK curves are saved in the clips.
                    var right = p == 1 ? new Vector3(.24f, .95f, .40f) : new Vector3(.20f, p == 5 ? .775f : .815f, .30f);
                    var left = p == 2 ? new Vector3(.12f, .82f, .30f) :
                        p == 3 ? new Vector3(-.24f, .98f, .38f) :
                        p == 4 ? new Vector3(-.20f, .99f, .27f) : new Vector3(-.20f, .775f, .30f);
                    Arm(animator, true, right, p == 1 ? new Vector3(-1, .05f, .1f) : new Vector3(-.12f, 0, 1),
                        p == 1 ? Vector3.forward : Vector3.up);
                    Arm(animator, false, left, p == 3 ? new Vector3(-.3f, .08f, 1) :
                        p == 4 ? new Vector3(0, -.2f, 1) : p == 2 ? new Vector3(.4f, -.2f, 1) : new Vector3(.12f, 0, 1), Vector3.up);
                    var pose = new HumanPose(); handler.GetHumanPose(ref pose);
                    string path = Folder + "/Pose_" + Names[p] + ".anim";
                    var clip = AssetDatabase.LoadAssetAtPath<AnimationClip>(path);
                    if (clip == null) { clip = new AnimationClip(); AssetDatabase.CreateAsset(clip, path); }
                    clip.ClearCurves(); clip.name = "Pose_" + Names[p]; clip.frameRate = 30f;
                    for (int i = 0; i < HumanTrait.MuscleCount; i++)
                    {
                        string n = HumanTrait.MuscleName[i];
                        if (!n.StartsWith("Left ") && !n.StartsWith("Right ")) continue;
                        bool finger = IsFinger(n);
                        if (!finger && !n.Contains("Arm") && !n.Contains("Forearm") && !n.Contains("Hand") && !n.Contains("Shoulder")) continue;
                        float value = finger ? Finger(p, n) : pose.muscles[i];
                        AnimationUtility.SetEditorCurve(clip, EditorCurveBinding.FloatCurve("", typeof(Animator), CurveName(n)),
                            AnimationCurve.Constant(0f, 1f / 30f, value));
                    }
                    var settings = AnimationUtility.GetAnimationClipSettings(clip); settings.loopTime = true;
                    AnimationUtility.SetAnimationClipSettings(clip, settings);
                    EditorUtility.SetDirty(clip);
                }
                AssetDatabase.SaveAssets();
            }
            finally { UnityEngine.Object.DestroyImmediate(go); }
        }

        static bool IsFinger(string n) => new[] { "Thumb", "Index", "Middle", "Ring", "Little" }.Any(n.Contains);

        static string CurveName(string muscle)
        {
            if (!IsFinger(muscle)) return muscle;
            var words = muscle.Split(' ');
            // HumanTrait uses "Left Index 1 Stretched"; Animator uses "LeftHand.Index.1 Stretched".
            return words[0] + "Hand." + words[1] + "." + string.Join(" ", words.Skip(2));
        }

        static float Finger(int pose, string name)
        {
            bool right = name.StartsWith("Right"), thumb = name.Contains("Thumb");
            if (name.Contains("Spread")) return thumb && (right && pose != 5 || !right && pose == 2) ? -.7f : 0f;
            if (right)
            {
                if (pose == 5) return thumb ? .4f : .85f;
                return thumb ? -.7f : -.55f;
            }
            if (pose == 3 || pose == 4) return pose == 3 && name.Contains("Index") ? 1f : -.7f;
            if (pose == 2) return name.Contains("Index") ? -.55f : -.7f;
            return thumb ? .4f : .85f;
        }

        static void Arm(Animator a, bool right, Vector3 target, Vector3 fingers, Vector3 dorsal)
        {
            var upper = a.GetBoneTransform(right ? HumanBodyBones.RightUpperArm : HumanBodyBones.LeftUpperArm);
            var lower = a.GetBoneTransform(right ? HumanBodyBones.RightLowerArm : HumanBodyBones.LeftLowerArm);
            var hand = a.GetBoneTransform(right ? HumanBodyBones.RightHand : HumanBodyBones.LeftHand);
            var index = a.GetBoneTransform(right ? HumanBodyBones.RightIndexProximal : HumanBodyBones.LeftIndexProximal);
            var little = a.GetBoneTransform(right ? HumanBodyBones.RightLittleProximal : HumanBodyBones.LeftLittleProximal);
            var middle = a.GetBoneTransform(right ? HumanBodyBones.RightMiddleProximal : HumanBodyBones.LeftMiddleProximal);
            var f = (middle.position - hand.position).normalized;
            var d = Vector3.Cross(index.position - little.position, f).normalized * (right ? 1 : -1);
            var localFrame = Quaternion.Inverse(hand.rotation) * Quaternion.LookRotation(f, d);
            float l1 = Vector3.Distance(upper.position, lower.position), l2 = Vector3.Distance(lower.position, hand.position);
            var axis = (target - upper.position).normalized;
            float distance = Mathf.Min(Vector3.Distance(target, upper.position), l1 + l2 - .001f);
            float along = (l1*l1 - l2*l2 + distance*distance) / (2*distance);
            var pole = new Vector3(right ? 1 : -1, -.4f, -.3f);
            pole = Vector3.ProjectOnPlane(pole, axis).normalized;
            var elbow = upper.position + axis * along + pole * Mathf.Sqrt(Mathf.Max(0, l1*l1-along*along));
            upper.rotation = Quaternion.FromToRotation(lower.position-upper.position, elbow-upper.position) * upper.rotation;
            lower.rotation = Quaternion.FromToRotation(hand.position-lower.position, target-lower.position) * lower.rotation;
            hand.rotation = Quaternion.LookRotation(fingers, dorsal) * Quaternion.Inverse(localFrame);
        }
    }
}
