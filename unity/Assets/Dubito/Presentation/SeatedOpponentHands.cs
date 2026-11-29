using UnityEngine;

namespace Dubito.Presentation
{
    // Hand poses of a seated opponent (D-110): authored one-frame clips on the masked "Hands" layer of the
    // Animator (arms and fingers), and the card packet anchor (HandFan) following the right-hand card socket.
    // Presentation only: driven by the card count and the base layer state, never by hidden game state.
    [RequireComponent(typeof(Animator))]
    public sealed class SeatedOpponentHands : MonoBehaviour
    {
        // Values of the "HandPose" parameter (one state per authored clip Pose_<name>).
        public enum HandPose { PacketLow = 0, PacketRaised = 1, Pinch = 2, Point = 3, Fist = 4, HandsFlat = 5 }
        public const string HandsLayer = "Hands";
        // Card frame in a socket's frame: the socket's up runs along the cards, its back is the card face.
        static readonly Quaternion CardFrame = Quaternion.Euler(-90f, 0f, 0f);
        static readonly int HandPoseId = Animator.StringToHash("HandPose");

        [SerializeField] Transform fan;
        [SerializeField] Transform socketLow;
        [SerializeField] Transform socketRaised;
        [SerializeField] float fadeSpeed = 5f;
        [SerializeField] float follow = 14f;
        // Occasional look at the cards while waiting: every lookEvery seconds (random), for lookFor seconds.
        [SerializeField] Vector2 lookEvery = new Vector2(7f, 16f);
        [SerializeField] float lookFor = 2.5f;

        Animator animator;
        int layer = -1;
        float weight, nextLook, lookUntil;
        bool snapped;

        public bool HoldingCards { get; set; }
        public HandPose Pose { get; private set; } = HandPose.HandsFlat;
        public float Weight => weight;

#if UNITY_EDITOR
        public void EditorSetup(Transform fanAnchor, Transform low, Transform raised)
        {
            fan = fanAnchor;
            socketLow = low;
            socketRaised = raised;
        }
#endif

        // Called with the opponent's card count whenever the packet is laid out.
        public void SetFan(int count, float radius, float maxAngle, float spacing) => HoldingCards = count > 0;

        // Pose for a game moment (Pinch when playing, Point or Fist when doubting); returns to waiting after.
        public void Gesture(HandPose pose, float seconds)
        {
            Pose = pose;
            lookUntil = Time.time + seconds;
        }

        void Awake()
        {
            animator = GetComponent<Animator>();
            layer = animator.GetLayerIndex(HandsLayer);
            nextLook = Time.time + Random.Range(lookEvery.x, lookEvery.y);
        }

        void Update()
        {
            if (animator == null || layer < 0) return;
            float now = Time.time;
            if (now >= lookUntil)
            {
                if (!HoldingCards) Pose = HandPose.HandsFlat;
                else if (now >= nextLook)
                {
                    Pose = HandPose.PacketRaised;
                    lookUntil = now + lookFor;
                    nextLook = lookUntil + Random.Range(lookEvery.x, lookEvery.y);
                }
                else Pose = HandPose.PacketLow;
            }
            animator.SetInteger(HandPoseId, (int)Pose);
            // Reactions (one-shot clips on the base layer) move the whole body: let them drive the arms.
            bool idle = !animator.IsInTransition(0) &&
                        animator.GetCurrentAnimatorStateInfo(0).IsName(SeatedOpponentAppearance.IdleState);
            weight = Mathf.MoveTowards(weight, idle ? 1f : 0f, fadeSpeed * Time.deltaTime);
            animator.SetLayerWeight(layer, weight);
        }

        // After the Animator: the packet anchor follows the socket of the current grip.
        void LateUpdate()
        {
            if (fan == null) return;
            Transform socket = Pose == HandPose.PacketRaised ? socketRaised : socketLow;
            if (socket == null) return;
            Vector3 p = socket.position;
            Quaternion r = socket.rotation * CardFrame;
            float t = snapped ? 1f - Mathf.Exp(-follow * Time.deltaTime) : 1f;
            fan.SetPositionAndRotation(Vector3.Lerp(fan.position, p, t), Quaternion.Slerp(fan.rotation, r, t));
            snapped = true;
        }
    }
}
