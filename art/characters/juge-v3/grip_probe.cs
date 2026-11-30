using UnityEngine;
using UnityEditor;
using System.Linq;
var a=Object.FindObjectsByType<Animator>(FindObjectsSortMode.None).OrderByDescending(a=>a.transform.position.z).First();
var h=a.GetBoneTransform(HumanBodyBones.RightHand);
return new {handMatrix=h.localToWorldMatrix.ToString(), bones=System.Enum.GetValues(typeof(HumanBodyBones)).Cast<HumanBodyBones>().Where(b=>b.ToString().StartsWith("Right") && (b.ToString().Contains("Thumb") || b.ToString().Contains("Index") || b.ToString().Contains("Middle"))).Select(b=>new{bone=b.ToString(),pos=h.InverseTransformPoint(a.GetBoneTransform(b).position).ToString("F5")}).ToArray()};
