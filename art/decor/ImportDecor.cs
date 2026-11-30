// Ephemeral Unity Pipeline builder source. Outside Assets: never game/runtime code.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using System.Globalization;
using UnityEngine;
using UnityEditor;
using UnityEngine.Rendering;

public static class ImportDecor
{
    const string Root = "Assets/Dubito/Art/Decor/";
    [Serializable] public class Check { public string module; public int triangles; public Vector3 dimensions; public Vector3 min; public Vector3 max; public string[] materials; public Vector3 rootScale; public Vector3 rootRotation; public bool ok; }
    [Serializable] public class Evidence { public string date; public string unityVersion; public bool pass; public Check[] modules; public string[] issues; }
    static Material Mat(string name, string kind, Color tint, float metallic=0, float smoothness=.5f, bool glass=false)
    {
        string path=Root+"Shared/"+name+".mat";
        var mat=AssetDatabase.LoadAssetAtPath<Material>(path);
        if(mat==null) { mat=new Material(Shader.Find("Universal Render Pipeline/Lit")); AssetDatabase.CreateAsset(mat,path); }
        mat.shader=Shader.Find("Universal Render Pipeline/Lit"); mat.name=name;
        mat.SetColor("_BaseColor",tint); mat.SetFloat("_Metallic",metallic); mat.SetFloat("_Smoothness",smoothness);
        if(kind!=null)
        {
            mat.SetTexture("_BaseMap",AssetDatabase.LoadAssetAtPath<Texture2D>(Root+"Shared/T_"+kind+"_BaseMap.png"));
            mat.SetTexture("_MetallicGlossMap",AssetDatabase.LoadAssetAtPath<Texture2D>(Root+"Shared/T_"+kind+"_MetallicSmoothness.png"));
            mat.EnableKeyword("_METALLICSPECGLOSSMAP"); mat.SetFloat("_Smoothness",1);
        }
        mat.enableInstancing=true;
        if(glass)
        {
            mat.SetFloat("_Surface",1);mat.SetFloat("_Blend",0);mat.SetFloat("_SrcBlend",(float)BlendMode.SrcAlpha);mat.SetFloat("_DstBlend",(float)BlendMode.OneMinusSrcAlpha);
            mat.SetFloat("_SrcBlendAlpha",1);mat.SetFloat("_DstBlendAlpha",(float)BlendMode.OneMinusSrcAlpha);
            mat.SetFloat("_ZWrite",0);mat.SetFloat("_ReceiveShadows",0);mat.SetFloat("_QueueOffset",0);mat.SetOverrideTag("RenderType","Transparent");
            mat.EnableKeyword("_SURFACE_TYPE_TRANSPARENT");mat.DisableKeyword("_ALPHATEST_ON");mat.DisableKeyword("_ALPHAPREMULTIPLY_ON");
            mat.SetShaderPassEnabled("ShadowCaster",false);mat.renderQueue=(int)RenderQueue.Transparent;
            mat.SetColor("_EmissionColor",new Color(.034f,.066f,.10f,1));mat.EnableKeyword("_EMISSION");
        }
        EditorUtility.SetDirty(mat);return mat;
    }
    static Color Hex(string hex) { Color c;ColorUtility.TryParseHtmlString("#"+hex,out c);return c; }
    static void CheckAxes()
    {
        string folder=Path.GetFullPath(Path.Combine(Application.dataPath,"../../art/decor/review"));
        var lines=File.ReadAllLines(Path.Combine(folder,"source-vertices.csv"));
        var vertices=new Dictionary<string,Vector3[]>();
        foreach(var name in new[]{"Sol","Mur"})
        {
            var go=AssetDatabase.LoadAssetAtPath<GameObject>(Root+name+"/"+name+".fbx");
            vertices[name]=go.GetComponentsInChildren<MeshFilter>().SelectMany(mf=>mf.sharedMesh.vertices.Select(v=>(go.transform.worldToLocalMatrix*mf.transform.localToWorldMatrix).MultiplyPoint3x4(v))).ToArray();
        }
        var rows=new List<string>();bool expectedPass=false;
        foreach(int xs in new[]{1,-1})foreach(int zs in new[]{1,-1})
        {
            int missing=0;
            foreach(string line in lines)
            {
                var parts=line.Split(',');var v=new Vector3(xs*float.Parse(parts[1],CultureInfo.InvariantCulture),float.Parse(parts[3],CultureInfo.InvariantCulture),zs*float.Parse(parts[2],CultureInfo.InvariantCulture));
                if(!vertices[parts[0]].Any(p=>(p-v).sqrMagnitude<.00000001f))missing++;
            }
            rows.Add("{\"xSign\":"+xs+",\"zSign\":"+zs+",\"missingVertices\":"+missing+"}");
            if(xs==-1&&zs==-1)expectedPass=missing==0;
        }
        File.WriteAllText(Path.Combine(folder,"unity-axes.json"),"{\"pass\":"+expectedPass.ToString().ToLowerInvariant()+",\"sourceVertexCount\":"+lines.Length+",\"expected\":\"(-x,z,-y), yaw opposite sign\",\"candidates\":["+string.Join(",",rows)+"]}");
        if(!expectedPass)throw new Exception("Blender to Unity axis bridge did not match source vertices");
    }
    public static string Run()
    {
        AssetDatabase.Refresh(ImportAssetOptions.ForceSynchronousImport);
        foreach(var path in Directory.GetFiles(Root+"Shared","*.png"))
        {
            string p=path.Replace('\\','/');var ti=(TextureImporter)AssetImporter.GetAtPath(p);
            ti.textureType=TextureImporterType.Default;ti.sRGBTexture=p.Contains("BaseMap");ti.maxTextureSize=1024;ti.wrapMode=TextureWrapMode.Repeat;
            ti.mipmapEnabled=true;ti.alphaSource=p.Contains("MetallicSmoothness")?TextureImporterAlphaSource.FromInput:TextureImporterAlphaSource.None;
            ti.alphaIsTransparency=false;ti.textureCompression=TextureImporterCompression.CompressedHQ;ti.SaveAndReimport();
        }
        var mats=new Dictionary<string,Material> {
            {"M_Decor_Wood",Mat("M_Decor_Wood","Wood",Color.white)},
            {"M_Decor_WoodShadow",Mat("M_Decor_WoodShadow","Wood",Hex("796A69"))},
            {"M_Decor_Plaster",Mat("M_Decor_Plaster","Plaster",Color.white)},
            {"M_Decor_Brass",Mat("M_Decor_Brass",null,Hex("C9A24A"),1,.66f)},
            {"M_Decor_Glass",Mat("M_Decor_Glass",null,new Color(.57f,.77f,.92f,.20f),0,.84f,true)}
        };
        var names=new[]{"Sol","Mur","MurAngle","MurFenetre","Fenetre","Pilastre","Balustrade","BalustradePoteau","BalustradeOuverture","PanneauJuge"};
        var checks=new List<Check>();var issues=new List<string>();
        foreach(var name in names)
        {
            string p=Root+name+"/"+name+".fbx";
            var importer=(ModelImporter)AssetImporter.GetAtPath(p);
            importer.globalScale=1;importer.useFileScale=true;importer.importAnimation=false;importer.animationType=ModelImporterAnimationType.None;
            importer.importCameras=false;importer.importLights=false;importer.isReadable=false;importer.importNormals=ModelImporterNormals.Import;
            importer.importTangents=ModelImporterTangents.CalculateMikk;importer.generateSecondaryUV=true;importer.addCollider=false;
            importer.materialImportMode=ModelImporterMaterialImportMode.ImportStandard;
            importer.SaveAndReimport();
            var go=AssetDatabase.LoadAssetAtPath<GameObject>(p);
            foreach(var mat in go.GetComponentsInChildren<Renderer>(true).SelectMany(r=>r.sharedMaterials).Distinct())
            {
                if(mat==null)throw new Exception(name+": missing FBX material");
                if(!mats.ContainsKey(mat.name))throw new Exception(name+": unknown material "+mat.name);
                importer.AddRemap(new AssetImporter.SourceAssetIdentifier(typeof(Material),mat.name),mats[mat.name]);
            }
            importer.SaveAndReimport();go=AssetDatabase.LoadAssetAtPath<GameObject>(p);
            var filters=go.GetComponentsInChildren<MeshFilter>(true);var pts=new List<Vector3>();int tris=0;
            foreach(var mf in filters)
            {
                var mesh=mf.sharedMesh;tris+=(int)mesh.GetIndexCount(0)/3;
                for(int sub=1;sub<mesh.subMeshCount;sub++)tris+=(int)mesh.GetIndexCount(sub)/3;
                var b=mesh.bounds;var matrix=go.transform.worldToLocalMatrix*mf.transform.localToWorldMatrix;
                for(int i=0;i<8;i++)pts.Add(matrix.MultiplyPoint3x4(b.center+Vector3.Scale(b.extents,new Vector3((i&1)==0?-1:1,(i&2)==0?-1:1,(i&4)==0?-1:1))));
            }
            var bounds=new Bounds(pts[0],Vector3.zero);foreach(var point in pts)bounds.Encapsulate(point);
            var materialNames=go.GetComponentsInChildren<Renderer>(true).SelectMany(r=>r.sharedMaterials).Select(m=>m.name).Distinct().ToArray();
            bool ok=go.GetComponentsInChildren<Renderer>(true).SelectMany(r=>r.sharedMaterials).All(m=>m!=null&&m.shader.name=="Universal Render Pipeline/Lit");
            if(name=="Balustrade")ok&=tris<3000&&Mathf.Abs(bounds.size.x-2)<.001f&&Mathf.Abs(bounds.size.y-.95f)<.001f;
            if(name=="Fenetre")ok&=tris<2500&&Mathf.Abs(bounds.size.y-3.955f)<.002f;
            if(name=="PanneauJuge")ok&=tris<6000;
            if(name=="Mur"||name=="MurFenetre")ok&=Mathf.Abs(bounds.size.x-2)<.001f&&Mathf.Abs(bounds.size.y-6)<.001f;
            if(name=="Sol")ok&=Mathf.Abs(bounds.size.x-2)<.001f&&Mathf.Abs(bounds.size.z-2)<.001f&&Mathf.Abs(bounds.min.y)<.001f;
            ok&=Vector3.Distance(go.transform.localScale,Vector3.one)<.001f&&Quaternion.Angle(go.transform.localRotation,Quaternion.identity)<.001f;
            if(!ok)issues.Add(name+": invalid dimension, budget, root transform or material");
            checks.Add(new Check{module=name,triangles=tris,dimensions=bounds.size,min=bounds.min,max=bounds.max,materials=materialNames,rootScale=go.transform.localScale,rootRotation=go.transform.localEulerAngles,ok=ok});
        }
        AssetDatabase.SaveAssets();CheckAxes();
        var evidence=new Evidence{date=DateTime.UtcNow.ToString("o"),unityVersion=Application.unityVersion,pass=issues.Count==0,modules=checks.ToArray(),issues=issues.ToArray()};
        string output=Path.GetFullPath(Path.Combine(Application.dataPath,"../../art/decor/review/unity-import.json"));
        Func<float,string> f=v=>v.ToString("0.######",CultureInfo.InvariantCulture);
        Func<Vector3,string> vec=v=>"["+f(v.x)+","+f(v.y)+","+f(v.z)+"]";
        var rows=checks.Select(c=>"{\"module\":\""+c.module+"\",\"triangles\":"+c.triangles+",\"dimensionsUnityXYZ\":"+vec(c.dimensions)+",\"min\":"+vec(c.min)+",\"max\":"+vec(c.max)+",\"rootScale\":"+vec(c.rootScale)+",\"rootRotationEuler\":"+vec(c.rootRotation)+",\"materials\":["+string.Join(",",c.materials.Select(m=>"\""+m+"\""))+"],\"pass\":"+c.ok.ToString().ToLowerInvariant()+"}");
        File.WriteAllText(output,"{\"date\":\""+evidence.date+"\",\"unityVersion\":\""+evidence.unityVersion+"\",\"pass\":"+evidence.pass.ToString().ToLowerInvariant()+",\"modules\":["+string.Join(",",rows)+"],\"issues\":["+string.Join(",",issues.Select(s=>"\""+s+"\""))+"]}");
        if(issues.Count>0)throw new Exception(string.Join("; ",issues));
        return "10 FBX imported; dimensions, budgets, identity root transforms and URP/Lit remaps verified. No scene created or modified.";
    }
}
