using UnityEngine;
using UnityEditor;
using System.Linq;
using Dubito.EditorTools;
AssetDatabase.Refresh(ImportAssetOptions.ForceSynchronousImport);
const string folder = "Assets/Dubito/Art/Characters/Juge/";
foreach (string name in new[] { "T_Juge_BaseColor", "T_Juge_Normal", "T_Juge_MetallicSmoothness" }) {
    var ti = (TextureImporter)AssetImporter.GetAtPath(folder + name + ".png");
    ti.maxTextureSize = 4096; ti.sRGBTexture = name == "T_Juge_BaseColor";
    ti.textureType = name == "T_Juge_Normal" ? TextureImporterType.NormalMap : TextureImporterType.Default;
    ti.alphaSource = name.Contains("Metallic") ? TextureImporterAlphaSource.FromInput : TextureImporterAlphaSource.None;
    ti.SaveAndReimport();
}
var mat = AssetDatabase.LoadAssetAtPath<Material>(folder + "M_Juge.mat");
if (mat == null) { mat = new Material(Shader.Find("Universal Render Pipeline/Lit")); AssetDatabase.CreateAsset(mat, folder + "M_Juge.mat"); }
mat.shader = Shader.Find("Universal Render Pipeline/Lit"); mat.SetColor("_BaseColor", Color.white);
mat.SetTexture("_BaseMap", AssetDatabase.LoadAssetAtPath<Texture2D>(folder+"T_Juge_BaseColor.png"));
mat.SetTexture("_BumpMap", AssetDatabase.LoadAssetAtPath<Texture2D>(folder+"T_Juge_Normal.png"));
mat.SetTexture("_MetallicGlossMap", AssetDatabase.LoadAssetAtPath<Texture2D>(folder+"T_Juge_MetallicSmoothness.png"));
mat.EnableKeyword("_NORMALMAP"); mat.EnableKeyword("_METALLICSPECGLOSSMAP"); mat.SetFloat("_Smoothness", 1f);
EditorUtility.SetDirty(mat);
// Snow's grafted hands (CC BY 4.0, Blender Studio): one URP/Lit material per hand, baked judge-toned base colour.
var mi = (ModelImporter)AssetImporter.GetAtPath(folder+"CHR_Juge.fbx");
mi.AddRemap(new AssetImporter.SourceAssetIdentifier(typeof(Material), "M_Juge"), mat);
foreach (string side in new[] { "R", "L" }) {
    var tp = folder + "T_MainSnow_" + side + "_BC.png";
    var tti = (TextureImporter)AssetImporter.GetAtPath(tp); tti.sRGBTexture = true; tti.maxTextureSize = 2048; tti.SaveAndReimport();
    var hp = folder + "M_MainSnow_" + side + ".mat";
    var hm = AssetDatabase.LoadAssetAtPath<Material>(hp);
    if (hm == null) { hm = new Material(Shader.Find("Universal Render Pipeline/Lit")); AssetDatabase.CreateAsset(hm, hp); }
    hm.shader = Shader.Find("Universal Render Pipeline/Lit"); hm.SetColor("_BaseColor", new Color(0.8f, 0.77f, 0.76f));
    hm.SetTexture("_BaseMap", AssetDatabase.LoadAssetAtPath<Texture2D>(tp)); hm.SetFloat("_Smoothness", 0.25f);
    EditorUtility.SetDirty(hm);
    mi.AddRemap(new AssetImporter.SourceAssetIdentifier(typeof(Material), "M_MainSnow_" + side), hm);
}
mi.skinWeights = ModelImporterSkinWeights.Standard;
mi.animationType = ModelImporterAnimationType.Human; mi.avatarSetup = ModelImporterAvatarSetup.CreateFromThisModel;
// Rebuild the avatar rest skeleton for v3 while preserving the existing asset GUID.
mi.humanDescription = new HumanDescription();
mi.importAnimation = false; mi.SaveAndReimport();
var avatar = AssetDatabase.LoadAllAssetsAtPath(folder+"CHR_Juge.fbx").OfType<Avatar>().Single();
if (!avatar.isValid || !avatar.isHuman) throw new System.Exception("Invalid Humanoid avatar");
var fingerMap = avatar.humanDescription.human.Where(b=>b.humanName.Contains("Thumb") || b.humanName.Contains("Index") || b.humanName.Contains("Middle") || b.humanName.Contains("Ring") || b.humanName.Contains("Little")).Select(b=>b.humanName+"="+b.boneName).ToArray();
if(fingerMap.Length != 30) throw new System.Exception("Expected 30 finger bones, got "+fingerMap.Length);
AssetDatabase.SaveAssets();
return new { avatar.isValid, avatar.isHuman, fingerMap };
