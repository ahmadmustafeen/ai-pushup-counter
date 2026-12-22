# AI Push-up Counter

An AI-powered push-up counter built with Python, YOLO Pose, and OpenCV.

This project uses computer vision to detect human body landmarks, calculate elbow angles, and count push-up repetitions based on body movement.

<img width="1363" height="719" alt="project" src="https://github.com/user-attachments/assets/99d99bdf-b658-437e-a65b-701bc44201f9" />


The goal is to explore how pose estimation can be used to recognize exercise movements without requiring wearable devices or additional sensors.

## Demo

Add a GIF or video demonstration here.

## Features

- **Human Pose Detection:** Uses YOLO Pose to detect body landmarks.
- **Elbow Angle Calculation:** Calculates elbow angles using shoulder, elbow, and wrist positions.
- **Automatic Rep Counting:** Tracks movement between the up and down positions to count completed push-ups.
- **Live Rep Counter:** Displays the current repetition count on the video.
- **Completion Animation:** Shows a visual animation whenever a repetition is completed.
- **Video Processing:** Supports processing input videos and exporting annotated output videos.

## Technologies Used

- Python
- Ultralytics YOLO Pose
- OpenCV
- NumPy

## Project Structure

```text
ai-pushup-counter/
│
├── models/
├
├── outputs/
│
├── src/
│   ├── pose_detector.py
│   ├── angle_calculator.py
│   ├── pushup_counter.py
│   |── main.py
|   └── videos/
│
├── requirements.txt
├── README.md
├── LICENSE
└── CONTRIBUTING.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-pushup-counter.git

cd ai-pushup-counter
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**macOS / Linux**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add an input video

Place your exercise video inside the `videos/` directory.

Update the video path in `src/main.py` if necessary:

```python
video = cv2.VideoCapture("videos/pushup5.mp4")
```

### 5. Run the project

```bash
python src/main.py
```

The processed video will be saved in the `outputs/` directory.

The first run may automatically download the YOLO Pose model weights if they are not already available.

## How It Works

The project follows a simple computer vision pipeline:

1. **Pose Estimation:** YOLO Pose detects human body keypoints in each video frame.
2. **Keypoint Extraction:** The system extracts shoulder, elbow, and wrist coordinates.
3. **Angle Calculation:** OpenCV-independent NumPy calculations determine the angle at the elbow.
4. **Movement Tracking:** The system tracks changes in the elbow angle to identify the up and down positions.
5. **Repetition Counting:** A state-based counter recognizes completed repetitions.
6. **Visualization:** The processed frames display the pose estimation, repetition count, and completion animation.

## Current Limitations

This is an experimental project, and there are several areas that can be improved:

- Accuracy can vary depending on camera angle and body visibility.
- Incorrect or missing keypoint detections can affect repetition counting.
- Current movement thresholds may need adjustment for different users.
- The current implementation focuses on push-ups rather than multiple exercise types.

## Future Improvements

- Improve keypoint confidence filtering.
- Make repetition counting more robust.
- Support different camera angles.
- Add support for additional exercises.
- Explore real-time webcam-based exercise tracking.
- Introduce exercise form analysis.

## Contributing

Contributions, suggestions, and improvements are welcome!

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting changes.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
