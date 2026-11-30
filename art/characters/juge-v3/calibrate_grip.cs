using System;
using System.Linq;
using UnityEngine;
using Dubito.Presentation;
public static class JudgeGripCalibration
{
    public static object Trial(float curl, float thumbStretch, float thumbSpread, bool raised)
    {
        var a=UnityEngine.Object.FindObjectsByType<Animator>(FindObjectsSortMode.None).OrderByDescending(a=>a.transform.position.z).First();
        a.enabled=false; a.GetComponent<SeatedOpponentHands>().enabled=false;
        using var hp=new HumanPoseHandler(a.avatar,a.transform); var p=new HumanPose(); hp.GetHumanPose(ref p);
        for(int i=0;i<HumanTrait.MuscleCount;i++) {var n=HumanTrait.MuscleName[i]; if(!n.StartsWith("Right "))continue;
            if(n.Contains("Thumb")) p.muscles[i]=n.Contains("Spread")?thumbSpread:thumbStretch;
            else if(n.Contains("Index")||n.Contains("Middle")||n.Contains("Ring")||n.Contains("Little")) p.muscles[i]=n.Contains("Spread")?0:curl;
        }
        hp.SetHumanPose(ref p);
        var h=a.GetBoneTransform(HumanBodyBones.RightHand);
        var index=a.GetBoneTransform(HumanBodyBones.RightIndexDistal);
        var thumb=a.GetBoneTransform(HumanBodyBones.RightThumbDistal);
        Vector3 Tip(HumanBodyBones distal,HumanBodyBones intermediate) {
            var d=a.GetBoneTransform(distal); var mid=a.GetBoneTransform(intermediate);
            return d.position+(d.position-mid.position).normalized*.016f;
        }
        var it=Tip(HumanBodyBones.RightIndexDistal,HumanBodyBones.RightIndexIntermediate);
        var tt=Tip(HumanBodyBones.RightThumbDistal,HumanBodyBones.RightThumbIntermediate);
        var sock=a.GetComponentsInChildren<Transform>().Single(t=>t.name==(raised?"CardSocketLeve":"CardSocketBas"));
        var grip=(it+tt)/2;
        // Flat card frame: +Z along the cards, +Y towards the face underneath the hand.
        var along=raised?Vector3.up:-Vector3.forward;
        var normal=raised?-Vector3.forward:Vector3.down;
        var card=Quaternion.LookRotation(along,normal);
        sock.SetPositionAndRotation(grip,card*Quaternion.Euler(90,0,0));
        var fan=a.transform.parent.Find("HandFan"); fan.SetPositionAndRotation(sock.position,sock.rotation*Quaternion.Euler(-90,0,0));
        return new{curl,thumbStretch,thumbSpread,it=h.InverseTransformPoint(it).ToString("F5"),tt=h.InverseTransformPoint(tt).ToString("F5"),socket=h.InverseTransformPoint(sock.position).ToString("F5"),rotation=sock.localRotation.ToString("F5"),distance=Vector3.Distance(it,tt)};
    }
    public static object Restore() {foreach(var a in UnityEngine.Object.FindObjectsByType<Animator>(FindObjectsSortMode.None)){a.enabled=true; var h=a.GetComponent<SeatedOpponentHands>();if(h!=null)h.enabled=true;}return true;}
}
