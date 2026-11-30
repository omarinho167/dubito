// Play mode, after unity_closeups.cs has started the gestures: side cameras on each wrist (review only).
using UnityEngine; using Dubito.Presentation; using System.Linq;
var hands = Object.FindObjectsByType<SeatedOpponentHands>(FindObjectsSortMode.None).OrderBy(h => h.transform.position.x).ToArray();
foreach (var c in Object.FindObjectsByType<Camera>(FindObjectsSortMode.None)) if (c.name.StartsWith("Wrist")) Object.DestroyImmediate(c.gameObject);
int k = 0;
foreach (var h in hands) {
    var a = h.GetComponentInChildren<Animator>();
    foreach (var side in new[] { (HumanBodyBones.LeftHand, HumanBodyBones.LeftLowerArm), (HumanBodyBones.RightHand, HumanBodyBones.RightLowerArm) }) {
        var w = a.GetBoneTransform(side.Item1).position; var e = a.GetBoneTransform(side.Item2).position;
        var dir = (w - e).normalized; var perp = Vector3.Cross(dir, Vector3.up).normalized;
        for (int s = 0; s < 2; s++) {
            var cam = new GameObject("Wrist" + k++).AddComponent<Camera>(); cam.enabled = false; cam.fieldOfView = 30; cam.nearClipPlane = 0.01f;
            var off = (s == 0 ? perp : Vector3.up + perp * 0.3f).normalized;
            cam.transform.position = w + off * 0.3f; cam.transform.LookAt(w);
        }
    }
}
return k + " wrist cameras";
