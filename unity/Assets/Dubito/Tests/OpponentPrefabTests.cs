using Dubito.Presentation;
using NUnit.Framework;
using UnityEditor;
using UnityEditor.Animations;
using System.Linq;
using UnityEngine;

namespace Dubito.Tests
{
    public sealed class OpponentPrefabTests
    {
        const string PrefabPath = "Assets/Dubito/Prefabs/PF_Opponent.prefab";
        const string JudgeModelPath = "Assets/Dubito/Art/Characters/Juge/CHR_Juge.fbx";

        // D-110: the packet follows a card socket of the right hand; hand poses come from a masked layer.
        [Test]
        public void OpponentHoldsItsPacketWithAuthoredHandPoses()
        {
            var prefab = AssetDatabase.LoadAssetAtPath<GameObject>(PrefabPath);
            Assert.That(prefab, Is.Not.Null);
            var hands = prefab.GetComponentInChildren<SeatedOpponentHands>();
            Assert.That(hands, Is.Not.Null, "SeatedOpponentHands missing on the opponent body");
            Assert.That(hands.HoldingCards, Is.False, "hands must not hold before cards are dealt");
            var so = new SerializedObject(hands);
            Assert.That(so.FindProperty("fan").objectReferenceValue, Is.EqualTo(prefab.transform.Find("HandFan")));
            foreach (var (field, bone) in new[] { ("socketLow", "CardSocketBas"), ("socketRaised", "CardSocketLeve") })
            {
                var t = (Transform)so.FindProperty(field).objectReferenceValue;
                Assert.That(t, Is.Not.Null, field);
                Assert.That(t.name, Is.EqualTo(bone));
            }
            var animator = hands.GetComponent<Animator>();
            var controller = (AnimatorController)animator.runtimeAnimatorController;
            var layer = controller.layers.Single(l => l.name == SeatedOpponentHands.HandsLayer);
            Assert.That(layer.avatarMask, Is.Not.Null);
            Assert.That(layer.avatarMask.GetHumanoidBodyPartActive(AvatarMaskBodyPart.RightFingers), Is.True);
            Assert.That(layer.avatarMask.GetHumanoidBodyPartActive(AvatarMaskBodyPart.Body), Is.False);
            Assert.That(layer.stateMachine.states.Length, Is.EqualTo(6));
            Assert.That(layer.stateMachine.states.All(s => s.state.motion != null), Is.True, "every hand pose has its clip");
        }

        // 3D.1: the judge v2 is rigged by Meshy with finger bones (Unity names); all Humanoid fingers are mapped.
        [Test]
        public void JudgeAvatarMapsAllFingerBones()
        {
            var avatar = AssetDatabase.LoadAllAssetsAtPath(JudgeModelPath).OfType<Avatar>().FirstOrDefault();
            Assert.That(avatar, Is.Not.Null);
            Assert.That(avatar.isValid && avatar.isHuman, Is.True);
            var prefab = AssetDatabase.LoadAssetAtPath<GameObject>(PrefabPath);
            var animator = prefab.GetComponentInChildren<Animator>();
            for (var b = HumanBodyBones.LeftThumbProximal; b <= HumanBodyBones.RightLittleDistal; b++)
                Assert.That(animator.GetBoneTransform(b), Is.Not.Null, b + " missing on the opponent");
        }

        [Test]
        public void HandsHoldOnlyWhenThePacketHasCards()
        {
            var go = new GameObject("Hands", typeof(Animator));
            try
            {
                var hands = go.AddComponent<SeatedOpponentHands>();
                hands.SetFan(13, .14f, 16f, .008f);
                Assert.That(hands.HoldingCards, Is.True);
                hands.SetFan(0, .14f, 16f, .008f);
                Assert.That(hands.HoldingCards, Is.False);
            }
            finally
            {
                Object.DestroyImmediate(go);
            }
        }
    }
}
