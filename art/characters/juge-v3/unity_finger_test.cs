// Decisive finger test (D-123 follow-up): Unity Humanoid muscles close the fingers with the avatar's own axes.
// Run: unity command script eval --file ../art/characters/juge-v3/unity_finger_test.cs  (test scene, never saved)
using UnityEngine; using UnityEditor; using UnityEditor.SceneManagement;
var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
var model = AssetDatabase.LoadAssetAtPath<GameObject>("Assets/_TestJugeV3/JugeV3Test.fbx");
var go = (GameObject)PrefabUtility.InstantiatePrefab(model); go.name = "JugeTest";
var anim = go.GetComponent<Animator>(); if (anim == null) anim = go.AddComponent<Animator>();
var avatar = AssetDatabase.LoadAssetAtPath<Avatar>("Assets/_TestJugeV3/JugeV3Test.fbx"); anim.avatar = avatar;
var handler = new HumanPoseHandler(avatar, go.transform);
var pose = new HumanPose(); handler.GetHumanPose(ref pose);
string log = ""; float CURL = float.Parse(System.Environment.GetEnvironmentVariable("DUBITO_CURL") ?? "-0.7", System.Globalization.CultureInfo.InvariantCulture);
for (int i = 0; i < HumanTrait.MuscleCount; i++) {
    var n = HumanTrait.MuscleName[i];
    bool finger = n.Contains("Thumb") || n.Contains("Index") || n.Contains("Middle") || n.Contains("Ring") || n.Contains("Little");
    if (!finger) continue;
    if (n.StartsWith("Left")) pose.muscles[i] = n.Contains("Spread") ? 0f : CURL;          // left hand: fully curled (fist)
    else if (n.Contains("Index")) pose.muscles[i] = n.Contains("Spread") ? 0f : 1f;     // right index: straight
    else pose.muscles[i] = n.Contains("Spread") ? 0f : CURL;                             // right: pointing pose
}
// arms down, forearms forward a bit so hands are visible
handler.SetHumanPose(ref pose);
var lh = anim.GetBoneTransform(HumanBodyBones.LeftHand); var rh = anim.GetBoneTransform(HumanBodyBones.RightHand);
var light = new GameObject("Key").AddComponent<Light>(); light.type = LightType.Directional; light.intensity = 1.6f; light.transform.rotation = Quaternion.Euler(40, -30, 0);
RenderSettings.ambientLight = new Color(0.45f, 0.45f, 0.5f);
void Cam(string name, Transform t, Vector3 offset) {
    var c = new GameObject(name).AddComponent<Camera>(); c.clearFlags = CameraClearFlags.SolidColor; c.backgroundColor = new Color(0.55f,0.55f,0.58f);
    c.nearClipPlane = 0.01f; c.fieldOfView = 35; c.transform.position = t.position + offset; c.transform.LookAt(t.position + t.rotation * new Vector3(0, 0.06f, 0) * 0 + (t.position - anim.GetBoneTransform(HumanBodyBones.LeftLowerArm).position).normalized * 0.0f);
    c.transform.LookAt(t.position); c.enabled = false;
}
var fl = lh.position + Vector3.down * 0.09f; var fr = rh.position + Vector3.down * 0.09f;
void Cam2(string name, Vector3 target, Vector3 from) { var c = new GameObject(name).AddComponent<Camera>(); c.clearFlags = CameraClearFlags.SolidColor; c.backgroundColor = new Color(0.55f,0.55f,0.58f); c.nearClipPlane = 0.01f; c.fieldOfView = 30; c.transform.position = target + from; c.transform.LookAt(target); c.enabled = false; }
Cam2("CamLeft", fl, new Vector3(-0.05f, -0.05f, 0.4f));
Cam2("CamLeftSide", fl, new Vector3(-0.4f, -0.02f, 0.05f));
Cam2("CamRight", fr, new Vector3(0.05f, -0.05f, 0.4f));
return "ok left=" + lh.position + " right=" + rh.position + " forward=" + go.transform.forward;
