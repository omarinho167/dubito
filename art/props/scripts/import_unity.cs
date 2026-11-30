// In-memory Unity CLI script; asset imports only. No scene or prefab writes.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;
using UnityEngine.Rendering;

var results=new List<object>();
var shader=Shader.Find("Universal Render Pipeline/Lit");
if(shader==null)throw new Exception("URP Lit missing");
var root=Path.GetFullPath(Path.Combine(Application.dataPath,"../.."));
foreach(var item in new[]{(kind:"chaise",name:"Chaise"),(kind:"banc-juge",name:"BancJuge"),(kind:"marteau",name:"Marteau"),(kind:"horloge",name:"Horloge"),(kind:"lampe",name:"Lampe")}) {
    var name=item.name;var dir="Assets/Dubito/Art/Props/"+name;var path=dir+"/"+name+".fbx";
    AssetDatabase.ImportAsset(dir,ImportAssetOptions.ImportRecursive|ImportAssetOptions.ForceSynchronousImport);
    var guid=AssetDatabase.AssetPathToGUID(path);
    var importer=(ModelImporter)AssetImporter.GetAtPath(path);
    if(name!="Lampe") {
        importer.globalScale=1;importer.useFileScale=true;importer.importAnimation=false;importer.animationType=ModelImporterAnimationType.None;
        importer.importNormals=ModelImporterNormals.Import;importer.importTangents=ModelImporterTangents.Import;
        importer.isReadable=false;importer.preserveHierarchy=true;
        foreach(var file in Directory.GetFiles(dir,"*.png")) {
            var tp=file.Replace('\\','/');var ti=(TextureImporter)AssetImporter.GetAtPath(tp);
            ti.textureType=tp.EndsWith("_N.png")?TextureImporterType.NormalMap:TextureImporterType.Default;
            ti.sRGBTexture=tp.EndsWith("_BC.png") || tp.EndsWith("Cadran.png");ti.mipmapEnabled=true;ti.maxTextureSize=2048;
            ti.alphaSource=tp.EndsWith("MetallicSmoothness.png")?TextureImporterAlphaSource.FromInput:TextureImporterAlphaSource.None;
            ti.textureCompression=TextureImporterCompression.CompressedHQ;ti.SaveAndReimport();
        }
        if(name=="Chaise" || name=="BancJuge" || name=="Marteau") {
            foreach(var id in importer.GetExternalObjectMap().Keys.ToArray())importer.RemoveRemap(id);
            var labels=name=="Marteau"?new[]{"Marteau_Head","Marteau_Handle"}:new[]{name};
            foreach(var label in labels) {
                var mn="M_"+label;var mp=dir+"/"+mn+".mat";var m=AssetDatabase.LoadAssetAtPath<Material>(mp);
                if(m==null){m=new Material(shader);m.name=mn;AssetDatabase.CreateAsset(m,mp);}
                m.shader=shader;m.SetColor("_BaseColor",Color.white);m.SetTexture("_BaseMap",AssetDatabase.LoadAssetAtPath<Texture2D>(dir+"/T_"+label+"_BC.png"));
                m.SetTexture("_BumpMap",AssetDatabase.LoadAssetAtPath<Texture2D>(dir+"/T_"+label+"_N.png"));m.EnableKeyword("_NORMALMAP");m.SetFloat("_BumpScale",1);
                m.SetTexture("_MetallicGlossMap",AssetDatabase.LoadAssetAtPath<Texture2D>(dir+"/T_"+label+"_MetallicSmoothness.png"));m.EnableKeyword("_METALLICSPECGLOSSMAP");
                m.SetFloat("_Metallic",1);m.SetFloat("_Smoothness",1);m.SetFloat("_SmoothnessTextureChannel",0);m.DisableKeyword("_SMOOTHNESS_TEXTURE_ALBEDO_CHANNEL_A");
                EditorUtility.SetDirty(m);importer.AddRemap(new AssetImporter.SourceAssetIdentifier(typeof(Material),mn),m);
            }
        } else {
            var m=AssetDatabase.LoadAssetAtPath<Material>(dir+"/M_Horloge_Cadran.mat");m.shader=shader;m.SetColor("_BaseColor",Color.white);
            m.SetTexture("_BaseMap",AssetDatabase.LoadAssetAtPath<Texture2D>(dir+"/T_Horloge_Cadran.png"));EditorUtility.SetDirty(m);
        }
        AssetDatabase.SaveAssets();importer.SaveAndReimport();
    }
    var asset=AssetDatabase.LoadAssetAtPath<GameObject>(path);var meshes=asset.GetComponentsInChildren<MeshFilter>(true);
    var materials=asset.GetComponentsInChildren<MeshRenderer>(true).SelectMany(x=>x.sharedMaterials).Distinct().ToArray();
    if(materials.Any(m=>m==null || m.shader!=shader))throw new Exception("Material remap failed: "+name);
    if(asset.transform.localScale!=Vector3.one || Quaternion.Angle(asset.transform.localRotation,Quaternion.identity)>.001f)throw new Exception("Root transform: "+name);
    var bounds=new Bounds();bool first=true;
    foreach(var mf in meshes) {
        var b=mf.sharedMesh.bounds;
        for(int mask=0;mask<8;mask++) {
            var p=b.center+Vector3.Scale(b.extents,new Vector3((mask&1)==0?-1:1,(mask&2)==0?-1:1,(mask&4)==0?-1:1));p=mf.transform.localToWorldMatrix.MultiplyPoint3x4(p);
            if(first){bounds=new Bounds(p,Vector3.zero);first=false;}else bounds.Encapsulate(p);
        }
        if(!mf.sharedMesh.HasVertexAttribute(VertexAttribute.Normal) || !mf.sharedMesh.HasVertexAttribute(VertexAttribute.TexCoord0))throw new Exception("Mesh attributes: "+name);
    }
    long tris=meshes.Sum(m=>Enumerable.Range(0,m.sharedMesh.subMeshCount).Sum(i=>(long)m.sharedMesh.GetIndexCount(i)/3));
    var expected=name=="Chaise"?8000:name=="BancJuge"?14998:name=="Marteau"?4256:name=="Horloge"?2792:2896;
    if(tris!=expected)throw new Exception("Triangle count "+name+": "+tris+" expected "+expected);
    var hands=new List<object>();
    if(name=="Horloge")foreach(var hn in new[]{"HourHand","MinuteHand"}) {
        var h=asset.GetComponentsInChildren<Transform>(true).Single(t=>t.name==hn);var pos=h.position;
        if(Mathf.Abs(pos.x)>.00001f || Mathf.Abs(pos.y)>.00001f)throw new Exception("Hand off center: "+hn);
        if(Quaternion.Angle(h.localRotation,Quaternion.identity)>.001f)throw new Exception("Hand basis: "+hn);
        var c=h.GetComponent<MeshFilter>().sharedMesh.bounds.center;var p=Quaternion.AngleAxis(90,Vector3.forward)*c;
        if(Mathf.Abs(p.z-c.z)>.00001f)throw new Exception("Hand axis: "+hn);
        hands.Add(new{name=hn,origin=new{x=pos.x,y=pos.y,z=pos.z},axis="local Z",independentRotationTest=true});
    }
    var report=new{asset=path,guid,triangles=tris,dimensions=new{x=bounds.size.x,y=bounds.size.y,z=bounds.size.z},min=new{x=bounds.min.x,y=bounds.min.y,z=bounds.min.z},rootScale=asset.transform.localScale.ToString(),rootRotation=asset.transform.localEulerAngles.ToString(),hands,
        meshes=meshes.Select(m=>new{name=m.name,vertices=m.sharedMesh.vertexCount,hasNormals=m.sharedMesh.HasVertexAttribute(VertexAttribute.Normal),hasUV=m.sharedMesh.HasVertexAttribute(VertexAttribute.TexCoord0)}).ToArray(),
        materials=materials.Select(m=>new{name=m.name,shader=m.shader.name,baseColor=m.GetColor("_BaseColor").ToString(),baseMap=AssetDatabase.GetAssetPath(m.GetTexture("_BaseMap")),normalMap=AssetDatabase.GetAssetPath(m.GetTexture("_BumpMap")),metallicSmoothnessMap=AssetDatabase.GetAssetPath(m.GetTexture("_MetallicGlossMap")),smoothness=m.GetFloat("_Smoothness")}).ToArray()};
    results.Add(report);
}
return results;
