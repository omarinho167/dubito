// Evaluated in-memory by Unity CLI. Never compiled into the game.
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;

var results = new List<object>();
var shader = Shader.Find("Universal Render Pipeline/Lit");
if (shader == null) throw new System.Exception("URP/Lit shader missing");
foreach (var name in new[] { "Chaise", "Lampe" })
{
    var dir = "Assets/Dubito/Art/Props/" + name;
    AssetDatabase.ImportAsset(dir, ImportAssetOptions.ImportRecursive | ImportAssetOptions.ForceSynchronousImport);
    var texturePath = dir + "/T_" + name + "_BaseColor.png";
    var ti = (TextureImporter)AssetImporter.GetAtPath(texturePath);
    ti.textureType = TextureImporterType.Default;
    ti.sRGBTexture = true;
    ti.alphaSource = TextureImporterAlphaSource.None;
    ti.mipmapEnabled = true;
    ti.maxTextureSize = 2048;
    ti.textureCompression = TextureImporterCompression.Compressed;
    ti.SaveAndReimport();
    var texture = AssetDatabase.LoadAssetAtPath<Texture2D>(texturePath);
    var matNames = name == "Chaise" ? new[] { "M_Chaise_BoisVerni", "M_Chaise_VeloursRouge" } : new[] { "M_Lampe_Laiton", "M_Lampe_Ampoule" };
    var modelPath = dir + "/" + name + ".fbx";
    AssetDatabase.ImportAsset(modelPath, ImportAssetOptions.ForceSynchronousImport);
    var importer = (ModelImporter)AssetImporter.GetAtPath(modelPath);
    importer.globalScale = 1;
    importer.useFileScale = true;
    importer.importAnimation = false;
    importer.animationType = ModelImporterAnimationType.None;
    importer.importNormals = ModelImporterNormals.Import;
    importer.importTangents = ModelImporterTangents.Import;
    importer.isReadable = false;
    foreach (var mn in matNames)
    {
        var path = dir + "/" + mn + ".mat";
        var m = AssetDatabase.LoadAssetAtPath<Material>(path);
        if (m == null) { m = new Material(shader); m.name = mn; AssetDatabase.CreateAsset(m, path); }
        m.shader = shader;
        m.SetColor("_BaseColor", Color.white);
        m.SetTexture("_BaseMap", texture);
        m.SetFloat("_Metallic", mn.Contains("Laiton") ? 1 : 0);
        m.SetFloat("_Smoothness", mn.Contains("Velours") ? .17f : mn.Contains("Laiton") ? .62f : mn.Contains("Ampoule") ? .7f : .6f);
        if (mn.Contains("Ampoule"))
        {
            m.SetTexture("_BaseMap", null);
            m.SetColor("_BaseColor", new Color(1,.72f,.32f,1));
            m.SetColor("_EmissionColor", new Color(1,.57f,.17f,1)*1.5f);
            m.EnableKeyword("_EMISSION");
        }
        EditorUtility.SetDirty(m);
        AssetDatabase.SaveAssetIfDirty(m);
        importer.AddRemap(new AssetImporter.SourceAssetIdentifier(typeof(Material), mn), m);
    }
    importer.SaveAndReimport();
    var asset = AssetDatabase.LoadAssetAtPath<GameObject>(modelPath);
    var meshes = asset.GetComponentsInChildren<MeshFilter>(true);
    var materials = asset.GetComponentsInChildren<MeshRenderer>(true).SelectMany(x=>x.sharedMaterials).ToArray();
    if(materials.Any(m=>m == null || m.shader != shader)) throw new System.Exception("Material remap failed: "+name);
    var bounds = new Bounds(); bool first = true;
    foreach(var mf in meshes)
    {
        var b = mf.sharedMesh.bounds;
        for(int mask=0;mask<8;mask++)
        {
            var p = b.center + Vector3.Scale(b.extents,new Vector3((mask&1)==0?-1:1,(mask&2)==0?-1:1,(mask&4)==0?-1:1));
            p = mf.transform.localToWorldMatrix.MultiplyPoint3x4(p);
            if(first){bounds=new Bounds(p,Vector3.zero);first=false;}else bounds.Encapsulate(p);
        }
    }
    results.Add(new {asset=modelPath,dimensions=new {x=bounds.size.x,y=bounds.size.y,z=bounds.size.z},min=new {x=bounds.min.x,y=bounds.min.y,z=bounds.min.z},triangles=meshes.Sum(x=>x.sharedMesh.subMeshCount==0?0:Enumerable.Range(0,x.sharedMesh.subMeshCount).Sum(i=>(long)x.sharedMesh.GetIndexCount(i)/3)),materials=materials.Select(m=>new {name=m.name,shader=m.shader.name,baseMap=AssetDatabase.GetAssetPath(m.GetTexture("_BaseMap")),metallic=m.GetFloat("_Metallic"),smoothness=m.GetFloat("_Smoothness")}).ToArray(),rootScale=asset.transform.localScale.ToString(),rootRotation=asset.transform.localEulerAngles.ToString()});
}
return results;
