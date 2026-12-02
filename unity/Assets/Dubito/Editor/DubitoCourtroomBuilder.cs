using System;
using UnityEditor;
using UnityEngine;

namespace Dubito.EditorTools
{
    // ROADMAP 3D.5: builds the courtroom (ASSETS §7) from the Blender layout exported by the decor kit
    // (Art/Decor/salle-layout.json, convention in art/decor/REPORT.md) and places the props on its anchors.
    // The kit's finished floor is at Y = 0.08: the whole room is lowered by that amount so the play floor is Y = 0.
    internal static class DubitoCourtroomBuilder
    {
        const string Art = DubitoArtPostprocessor.ArtRoot;
        const string LayoutPath = Art + "Decor/salle-layout.json";
        const string Props = Art + "Props/";

        [Serializable] class V3 { public float x, y, z; public Vector3 V => new Vector3(x, y, z); }
        [Serializable] class Placement { public string name, module, asset; public V3 position, rotationEuler, scale; }
        [Serializable] class Layout { public float floorTopY; public V3 roomInteriorMeters; public Placement[] placements; }

        internal static bool HasLayout => AssetDatabase.LoadAssetAtPath<TextAsset>(LayoutPath) != null;

        internal static Transform Build()
        {
            var layout = JsonUtility.FromJson<Layout>(AssetDatabase.LoadAssetAtPath<TextAsset>(LayoutPath).text);
            var room = new GameObject("Room").transform;
            room.position = new Vector3(0f, -layout.floorTopY, 0f);
            // The layout puts the judge on -Z; the local seat (seat 0, on -Z) looks towards +Z: turn the room so the
            // player faces the judge's bench, as in the target view (D-93).
            room.rotation = Quaternion.Euler(0f, 180f, 0f);
            var kit = new GameObject("Kit").transform;
            kit.SetParent(room, false);
            var props = new GameObject("Props").transform;
            props.SetParent(room, false);

            foreach (var p in layout.placements)
            {
                if (string.IsNullOrEmpty(p.asset))
                {
                    PlaceAnchor(p, props, layout);
                    continue;
                }
                var go = Instantiate(p.asset, p.name, kit);
                if (go == null) continue;
                go.transform.localPosition = p.position.V;
                go.transform.localRotation = Quaternion.Euler(p.rotationEuler.V);
                go.transform.localScale = p.scale.V;
                MarkStatic(go);
            }
            return room;
        }

        // Anchors are the "EMPTY_*" placements; see their "role" in the JSON.
        static void PlaceAnchor(Placement p, Transform parent, Layout layout)
        {
            var pos = p.position.V;
            var rot = Quaternion.Euler(p.rotationEuler.V);
            GameObject go = null;
            if (p.name == "EMPTY_BancJuge") go = Instantiate(Props + "BancJuge/BancJuge.fbx", "JudgeBench", parent);
            else if (p.name == "EMPTY_Horloge") go = Instantiate(Props + "Horloge/Horloge.fbx", "Clock", parent);
            else if (p.name.StartsWith("EMPTY_BancPublic", StringComparison.Ordinal))
                go = Instantiate(Props + "BancPublic/BancPublic.fbx", "PublicBench" + p.name.Substring(16), parent);
            else if (p.name.StartsWith("EMPTY_RideauJuge", StringComparison.Ordinal))
            {
                // A pair of curtains per rod of the judge's panel: narrowed to the 1.32 m rods (D-117).
                go = Instantiate(Props + "Rideaux/Rideaux.fbx", "JudgeCurtains" + p.name.Substring(16), parent);
                if (go != null) go.transform.localScale = new Vector3(0.6f, 1f, 1f);
            }
            else if (p.name.StartsWith("EMPTY_RideauFenetre", StringComparison.Ordinal))
            {
                go = Instantiate(Props + "Rideaux/Rideaux.fbx", "WindowCurtains" + p.name.Substring(19), parent);
                if (go != null) go.transform.localScale = new Vector3(0.9f, 1f, 1f);
            }
            else if (p.name == "EMPTY_Plafond") go = Ceiling(layout, parent);
            // EMPTY_Table and EMPTY_Lampe: the table and the lamp are scene prefabs placed by the Table scene builder.
            if (go == null) return;
            go.transform.localPosition = pos;
            go.transform.localRotation = rot * go.transform.localRotation;
            MarkStatic(go);
        }

        static GameObject Ceiling(Layout layout, Transform parent)
        {
            var go = GameObject.CreatePrimitive(PrimitiveType.Plane);
            go.name = "Ceiling";
            go.transform.SetParent(parent, false);
            UnityEngine.Object.DestroyImmediate(go.GetComponent<Collider>());
            // Plane is 10 x 10 m facing +Y: flip it to face the room.
            go.transform.localRotation = Quaternion.Euler(180f, 0f, 0f);
            go.transform.localScale = new Vector3(layout.roomInteriorMeters.x / 10f + 0.1f, 1f, layout.roomInteriorMeters.z / 10f + 0.1f);
            go.GetComponent<MeshRenderer>().sharedMaterial = AssetDatabase.LoadAssetAtPath<Material>(Art + "Decor/Shared/M_Decor_WoodShadow.mat");
            return go;
        }

        // The judge's gavel lies on the table, out of the play area in front of the judge's bench (ASSETS §7).
        internal static void PlaceGavel(Transform parent, float tableHeight)
        {
            var go = Instantiate(Props + "Marteau/Marteau.fbx", "Gavel", parent);
            if (go == null) return;
            // Model is upright (handle along +Y, 0.28 m, pivot at the handle centre): lay it down, handle towards the table centre.
            // D-142: moved right and back so the grouped own hand (0.6, -20 deg) is never covered.
            go.transform.SetPositionAndRotation(new Vector3(0.52f, tableHeight + 0.056f, -0.38f), Quaternion.Euler(90f, -70f, 0f));
        }

        static GameObject Instantiate(string assetPath, string name, Transform parent)
        {
            var model = AssetDatabase.LoadAssetAtPath<GameObject>(assetPath);
            if (model == null)
            {
                Debug.LogError("[Dubito] Courtroom asset missing: " + assetPath);
                return null;
            }
            var go = (GameObject)PrefabUtility.InstantiatePrefab(model);
            go.name = name;
            go.transform.SetParent(parent, false);
            return go;
        }

        static void MarkStatic(GameObject go)
        {
            foreach (var t in go.GetComponentsInChildren<Transform>(true)) t.gameObject.isStatic = true;
        }
    }
}
