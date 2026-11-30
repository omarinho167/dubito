using UnityEngine;
using UnityEditor;
using System.Linq;
using Dubito.EditorTools;
AssetDatabase.Refresh();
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
var mi = (ModelImporter)AssetImporter.GetAtPath(folder+"CHR_Juge.fbx");
mi.AddRemap(new AssetImporter.SourceAssetIdentifier(typeof(Material), "M_Juge"), mat);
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
