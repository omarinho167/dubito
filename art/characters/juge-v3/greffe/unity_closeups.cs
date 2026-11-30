// Play mode: gestures on the opponents and close-up cameras on the LEFT hand (gestures are made by the left hand; the right holds the packet). Review only.
using UnityEngine; using Dubito.Presentation; using System.Linq;
var hands = Object.FindObjectsByType<SeatedOpponentHands>(FindObjectsSortMode.None).OrderBy(h => h.transform.position.x).ToArray();
var poses = new[] { SeatedOpponentHands.HandPose.Fist, SeatedOpponentHands.HandPose.Point, SeatedOpponentHands.HandPose.Pinch };
for (int i = 0; i < hands.Length; i++) hands[i].Gesture(poses[i % poses.Length], 60f);
foreach (var c in Object.FindObjectsByType<Camera>(FindObjectsSortMode.None)) if (c.name.StartsWith("Close")) Object.Destroy(c.gameObject);
int k = 0;
foreach (var h in hands) {
    var anim = h.GetComponentInChildren<Animator>();
    var rh = anim.GetBoneTransform(HumanBodyBones.LeftHand);
    var cam = new GameObject("Close" + k).AddComponent<Camera>(); cam.enabled = false; cam.fieldOfView = 30; cam.nearClipPlane = 0.01f;
    var mid = anim.GetBoneTransform(HumanBodyBones.LeftMiddleProximal);
    var target = Vector3.Lerp(rh.position, mid.position, 0.7f);
    var toTable = new Vector3(-target.x, 0, -target.z);
    cam.transform.position = target + toTable.normalized * 0.38f + Vector3.up * 0.16f;
    cam.transform.LookAt(target); k++;
}
return hands.Length + " opponents, gestures: " + string.Join(",", hands.Select(h => h.Pose));
