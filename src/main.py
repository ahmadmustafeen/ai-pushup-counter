
import cv2
from pathlib import Path

from pose_detector import PoseDetector
from angle_calculator import calculate_angle, AngleSmoother
from pushup_counter import PushupCounter


def draw_success_animation(frame, reps, animation_frame):
    total_frames = 35

    if animation_frame >= total_frames:
        return frame

    progress = animation_frame / total_frames

    # Grow during the first 40% of the animation
    growth = min(progress / 0.4, 1.0)
    font_scale = 6 + (1.2 * growth)

    # Fade away during the remaining animation
    if progress < 0.35:
        alpha = 1.0
    else:
        alpha = 1.0 - ((progress - 0.35) / 0.65)

    alpha = max(0.0, min(alpha, 1.0))

    text = f"{reps}"

    font = cv2.FONT_HERSHEY_DUPLEX
    thickness = 2

    text_size = cv2.getTextSize(
        text, font, font_scale, thickness
    )[0]

    x = (frame.shape[1] - text_size[0]) // 2
    y = frame.shape[0] // 2

    overlay = frame.copy()

    cv2.putText(
        overlay,
        text,
        (x, y),
        font,
        font_scale,
        (19, 217, 203),
        thickness,
        cv2.LINE_AA
    )

    frame = cv2.addWeighted(
        overlay, alpha,
        frame, 1 - alpha,
        0
    )

    return frame


def draw_rep_hud(frame, reps):
    # Fixed top-left position
    x, y = 20, 20
    w, h = 145, 52

    # Create glass background
    overlay = frame.copy()

    cv2.rectangle(
        overlay,
        (x, y),
        (x + w, y + h),
        (20, 25, 32),
        -1
    )

    # Apply transparency
    cv2.addWeighted(
        overlay,
        0.72,
        frame,
        0.28,
        0,
        frame
    )

    # Green accent
    cv2.rectangle(
        frame,
        (x, y),
        (x + 3, y + h),
        (80, 220, 130),
        -1
    )

    # Rep count
    cv2.putText(
        frame,
        f"{reps} REPS",
        (x + 15, y + 34),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        1,
        cv2.LINE_AA
    )

    return frame


# --------------------------------------------------
# Initialize components
# --------------------------------------------------

smoother = AngleSmoother(window_size=5)
counter = PushupCounter()
detector = PoseDetector()

# Open input video
video = cv2.VideoCapture("videos/pushup5.mp4")

if not video.isOpened():
    raise RuntimeError("Could not open input video.")

# Get video properties
fps = video.get(cv2.CAP_PROP_FPS)
width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))

if fps <= 0:
    video.release()
    raise RuntimeError("Invalid input video FPS.")

# Create output directory
output_dir = Path("outputs")
output_dir.mkdir(parents=True, exist_ok=True)

output_path = output_dir / "pushup_result.mp4"

# Initialize output video writer
fourcc = cv2.VideoWriter_fourcc(*"mp4v")

out = cv2.VideoWriter(
    str(output_path),
    fourcc,
    fps,
    (width, height)
)

if not out.isOpened():
    video.release()
    raise RuntimeError("Could not create output video.")

# Animation tracking
previous_reps = 0
animation_frame = 35


# --------------------------------------------------
# Main video processing loop
# --------------------------------------------------

while video.isOpened():

    success, frame = video.read()

    if not success:
        break

    # Run YOLO pose detection
    results = detector.detect(frame)

    # Draw skeleton without bounding boxes or labels
    annotated_frame = results[0].plot(
        boxes=False,
        labels=False
    )

    # Initialize keypoints for every frame
    keypoints = []

    if results[0].keypoints is not None:
        keypoints = results[0].keypoints.xy.cpu().numpy()

    # --------------------------------------------------
    # Calculate elbow angle and count repetitions
    # --------------------------------------------------

    if len(keypoints) > 0:

        person = keypoints[0]

        # Right shoulder, elbow, wrist
        shoulder = person[6]
        elbow = person[8]
        wrist = person[10]

        angle = calculate_angle(
            shoulder,
            elbow,
            wrist
        )

        smoothed_angle = smoother.smooth(angle)

        reps = counter.update(smoothed_angle)

        # Detect newly completed repetition
        if reps > previous_reps:
            animation_frame = 0
            previous_reps = reps

        print(
            f"Angle: {smoothed_angle:.2f} | "
            f"Reps: {reps} | "
            f"State: {counter.state}"
        )

    # --------------------------------------------------
    # Temporary success animation
    # --------------------------------------------------

    if animation_frame < 35:

        annotated_frame = draw_success_animation(
            annotated_frame,
            counter.reps,
            animation_frame
        )

        animation_frame += 1

    # --------------------------------------------------
    # Permanent top-left rep counter HUD
    # --------------------------------------------------

    annotated_frame = draw_rep_hud(
        annotated_frame,
        counter.reps
    )

    out.write(annotated_frame)

    cv2.imshow(
        "AI Push-up Counter",
        annotated_frame
    )

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


# --------------------------------------------------
# Release resources
# --------------------------------------------------

video.release()
out.release()
cv2.destroyAllWindows()

print(f"\nProcessed video saved to: {output_path}")
