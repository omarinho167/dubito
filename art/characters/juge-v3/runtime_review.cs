using System;
using System.Linq;
using UnityEngine;
using UnityEditor;
using Dubito.Presentation;

public static class JudgeRuntimeReview
{
    public static object Shift(float along, float normal, bool raised)
    {
        foreach(var a in UnityEngine.Object.FindObjectsByType<Animator>(FindObjectsSortMode.None)) {
            var socket=a.GetComponentsInChildren<Transform>().Single(t=>t.name==(raised?"CardSocketLeve":"CardSocketBas"));
            socket.localPosition=new Vector3(-.07251f,.10235f,-.00540f)+socket.localRotation*(Vector3.up*along-Vector3.forward*normal);
            a.transform.parent.Find("HandFan").SetPositionAndRotation(socket.position,socket.rotation*Quaternion.Euler(-90,0,0));
        }
        return true;
    }
    public static object Measure()
    {
        if(!Application.isPlaying) throw new InvalidOperationException("Review requires Play Mode");
        EditorApplication.isPaused=true;
        var a=UnityEngine.Object.FindObjectsByType<Animator>(FindObjectsSortMode.None).OrderByDescending(x=>x.transform.position.z).First();
        var fan=a.transform.parent.Find("HandFan");
        var renderer=a.GetComponentInChildren<SkinnedMeshRenderer>(); var mesh=new Mesh(); renderer.BakeMesh(mesh);
        var world=mesh.vertices.Select(v=>renderer.transform.TransformPoint(v)).ToArray(); var indices=mesh.triangles;
        int crossed=0; float minCardY=float.PositiveInfinity;
        foreach(Transform card in fan) {
            if(!card.gameObject.activeInHierarchy)continue;
            for(int i=0;i<indices.Length;i+=3) {
                var p=card.InverseTransformPoint(world[indices[i]]);var q=card.InverseTransformPoint(world[indices[i+1]]);var r=card.InverseTransformPoint(world[indices[i+2]]);
                if(Mathf.Min(p.y,Mathf.Min(q.y,r.y))>=-.0005f || Mathf.Max(p.y,Mathf.Max(q.y,r.y))<=.0005f)continue;
                bool Edge(Vector3 x,Vector3 y) { if(x.y*y.y>0||Mathf.Abs(x.y-y.y)<1e-8f)return false; var hit=Vector3.Lerp(x,y,x.y/(x.y-y.y));return Mathf.Abs(hit.x)<.0305f&&Mathf.Abs(hit.z)<.043f; }
                if(Edge(p,q)||Edge(q,r)||Edge(r,p))crossed++;
            }
            foreach(var x in new[]{-.0315f,.0315f})foreach(var z in new[]{-.044f,.044f})minCardY=Mathf.Min(minCardY,card.TransformPoint(x,0,z).y);
        }
        UnityEngine.Object.DestroyImmediate(mesh);
        return new{cardCount=fan.childCount, handSurfaceTriangleCrossings=crossed,minCardY};
    }
    public static object Pose(int pose)
    {
        if(!Application.isPlaying) throw new InvalidOperationException("Review requires Play Mode");
        var reviewLight=GameObject.Find("ReviewLight"); if(reviewLight!=null) UnityEngine.Object.DestroyImmediate(reviewLight);
        foreach (var h in UnityEngine.Object.FindObjectsByType<SeatedOpponentHands>(FindObjectsSortMode.None))
        {
            h.Gesture((SeatedOpponentHands.HandPose)pose, 10000);
            var a=h.GetComponent<Animator>(); a.cullingMode=AnimatorCullingMode.AlwaysAnimate;
            a.Play("Idle",0,0); a.SetLayerWeight(1,1); a.SetInteger("HandPose",pose);
            a.Play(new[]{"paquet_bas","paquet_leve","pince","pointe","poing","main_posee"}[pose],1,0); a.Update(0);
            var socket=a.GetComponentsInChildren<Transform>().Single(t=>t.name==(pose==1?"CardSocketLeve":"CardSocketBas"));
            a.transform.parent.Find("HandFan").SetPositionAndRotation(socket.position,socket.rotation*Quaternion.Euler(-90,0,0));
        }
        var anim=UnityEngine.Object.FindObjectsByType<Animator>(FindObjectsSortMode.None).OrderByDescending(a=>a.transform.position.z).First();
        void Camera(string name, bool right, Vector3 offset) {
            var old=GameObject.Find(name); var c=old==null?new GameObject(name).AddComponent<Camera>():old.GetComponent<Camera>();
            c.enabled=false; c.nearClipPlane=.005f; c.fieldOfView=35;
            var hand=anim.GetBoneTransform(right?HumanBodyBones.RightHand:HumanBodyBones.LeftHand);
            var middle=anim.GetBoneTransform(right?HumanBodyBones.RightMiddleIntermediate:HumanBodyBones.LeftMiddleIntermediate);
            var target=(hand.position+middle.position)*.5f;
            c.transform.position=target+offset; c.transform.LookAt(target);
        }
        Camera("ReviewRight",true,new Vector3(-.12f,.25f,-.35f));
        Camera("ReviewRightSide",true,new Vector3(-.35f,.08f,-.08f));
        Camera("ReviewLeft",false,new Vector3(.10f,.25f,-.35f));
        using var hp=new HumanPoseHandler(anim.avatar,anim.transform); var human=new HumanPose(); hp.GetHumanPose(ref human);
        return new {Time.frameCount, pose, hand=anim.GetBoneTransform(HumanBodyBones.RightHand).position.ToString(),
            fingerValues=HumanTrait.MuscleName.Select((n,i)=>new{n,value=human.muscles[i]}).Where(x=>x.n.Contains("Index")||x.n.Contains("Thumb")).ToArray(),
            sockets=anim.GetComponentsInChildren<Transform>().Where(t=>t.name.StartsWith("CardSocket")).Select(t=>new {t.name,pos=t.localPosition.ToString("F5"),rot=t.localRotation.ToString("F5")}).ToArray()};
    }
}
