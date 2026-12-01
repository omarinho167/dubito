using Dubito.Presentation;
using TMPro;
using UnityEditor;
using UnityEngine;
using UnityEngine.TextCore.LowLevel;

namespace Dubito.EditorTools
{
    // Fiche 5.1 (D-130): Spectral TMP font assets (dynamic SDF, OFL fonts in Assets/Dubito/UI/Fonts) and the UiTheme asset.
    public static class DubitoUiBuilder
    {
        public const string Folder = "Assets/Dubito/UI";
        public const string ThemePath = Folder + "/UiTheme.asset";

        [MenuItem("Dubito/Build UI theme")]
        public static UiTheme Build()
        {
            var theme = AssetDatabase.LoadAssetAtPath<UiTheme>(ThemePath);
            if (theme == null) { theme = ScriptableObject.CreateInstance<UiTheme>(); AssetDatabase.CreateAsset(theme, ThemePath); }
            theme.Body = FontAsset("Spectral-SemiBold");
            theme.Bold = FontAsset("Spectral-Bold");
            theme.Italic = FontAsset("Spectral-Italic");
            theme.Display = FontAsset("SpectralSC-Bold");
            // Bold text inside a SemiBold label uses the real Bold face.
            theme.Body.fontWeightTable[7].regularTypeface = theme.Bold;
            EditorUtility.SetDirty(theme.Body);

            const string sealPath = Folder + "/T_SceauCire.png";
            var importer = (TextureImporter)AssetImporter.GetAtPath(sealPath);
            if (importer != null && (importer.textureType != TextureImporterType.Sprite || !importer.alphaIsTransparency))
            {
                importer.textureType = TextureImporterType.Sprite; importer.spriteImportMode = SpriteImportMode.Single;
                importer.alphaIsTransparency = true; importer.mipmapEnabled = false; importer.maxTextureSize = 512;
                importer.SaveAndReimport();
            }
            theme.WaxSeal = AssetDatabase.LoadAssetAtPath<Sprite>(sealPath);
            // D-131 pieces: 9-slice borders in source pixels (left, bottom, right, top), measured on the cut-outs.
            theme.Banner = Sliced("T_Banniere", new Vector4(110, 40, 110, 40));
            theme.Panel = Sliced("T_Panneau", new Vector4(90, 90, 90, 90));
            theme.ButtonPlay = Sliced("T_BoutonJouer", new Vector4(100, 90, 100, 90));
            theme.ButtonDoubt = Sliced("T_BoutonDouter", new Vector4(190, 150, 190, 150));
            theme.ButtonDiscard = Sliced("T_BoutonDefausser", new Vector4(110, 100, 110, 100));
            theme.NamePlate = Sliced("T_PlaqueNom", new Vector4(214, 70, 214, 70));
            theme.Bubble = Sliced("T_Bulle", new Vector4(150, 150, 90, 70));
            EditorUtility.SetDirty(theme);
            AssetDatabase.SaveAssets();
            Debug.Log($"[Dubito] UI theme built: {theme.Body.name}, {theme.Display.name}, seal {(theme.WaxSeal != null)}");
            return theme;
        }

        static Sprite Sliced(string file, Vector4 border)
        {
            string path = $"{Folder}/{file}.png";
            var importer = (TextureImporter)AssetImporter.GetAtPath(path);
            if (importer == null) { Debug.LogError($"[Dubito] Missing UI picture {path}"); return null; }
            if (importer.textureType != TextureImporterType.Sprite || importer.spriteBorder != border || importer.mipmapEnabled)
            {
                importer.textureType = TextureImporterType.Sprite; importer.spriteImportMode = SpriteImportMode.Single;
                importer.alphaIsTransparency = true; importer.mipmapEnabled = false; importer.maxTextureSize = 2048;
                importer.spriteBorder = border; importer.SaveAndReimport();
            }
            return AssetDatabase.LoadAssetAtPath<Sprite>(path);
        }

        static TMP_FontAsset FontAsset(string file)
        {
            string path = $"{Folder}/Fonts/{file} SDF.asset";
            var existing = AssetDatabase.LoadAssetAtPath<TMP_FontAsset>(path);
            if (existing != null) return existing;
            var font = AssetDatabase.LoadAssetAtPath<Font>($"{Folder}/Fonts/{file}.ttf");
            if (font == null) throw new System.InvalidOperationException($"Missing font {file}.ttf");
            // Dynamic SDF: glyphs (French accents included) are added when first used.
            var asset = TMP_FontAsset.CreateFontAsset(font, 90, 9, GlyphRenderMode.SDFAA, 1024, 1024, AtlasPopulationMode.Dynamic, true);
            asset.name = file + " SDF";
            AssetDatabase.CreateAsset(asset, path);
            asset.atlasTextures[0].name = file + " Atlas";
            AssetDatabase.AddObjectToAsset(asset.atlasTextures[0], asset);
            asset.material.name = file + " Material";
            AssetDatabase.AddObjectToAsset(asset.material, asset);
            // Pre-fill the common characters so the first frame has them.
            asset.TryAddCharacters("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 ×·…!?:;,.'’«»()-–/àâäçéèêëîïôöùûüÀÂÇÉÈÊÎÔÙÛœŒ");
            EditorUtility.SetDirty(asset);
            return asset;
        }
    }
}
