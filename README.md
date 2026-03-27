# 👍 Thumbs Up Camera

A gesture-controlled camera app that takes a photo when you give a thumbs up to your webcam. Built with Python, OpenCV, and MediaPipe.

---

## Demo

Hold a thumbs up in front of your webcam for 1 second — the app detects your gesture, counts down, and saves the photo automatically.

---

## Features

- 👋 Real-time hand landmark detection via MediaPipe
- ⏱️ Hold-to-trigger (1 second) to prevent accidental shots
- ⏳ Visual progress bar shown on the live feed
- 📁 Auto-saves photos with timestamps to your Pictures folder
- 🔁 2-second cooldown between shots

---

## Requirements

- Python 3.7+
- A webcam

### Dependencies

```bash
pip install opencv-python mediapipe==0.10.14
```

---

## Usage

1. Clone the repository:

```bash
git clone https://github.com/your-username/thumbs-up-camera.git
cd thumbs-up-camera
```

2. Install dependencies:

```bash
pip install opencv-python mediapipe==0.10.14
```

3. Run the app:

```bash
python main.py
```

4. Point your webcam at your hand, give a thumbs up, and hold it for 1 second. The photo will be saved automatically.

Press `Q` to quit.

---

## How It Works

The app uses **MediaPipe Hands** to detect 21 keypoints on your hand in real time. A thumbs up is classified when:

- The **thumb tip** is positioned above its lower joints (pointing upward)
- All **other fingers** are curled (fingertips below their knuckle joints)

Once the gesture is detected, a progress bar appears on screen. Hold the pose for the full duration to trigger the shot.

```
Webcam frame
    │
    ▼
MediaPipe hand landmark detection (21 keypoints)
    │
    ▼
Gesture classification — thumb up + fingers curled?
    │
   yes ──▶ Hold timer (1 sec) ──▶ Save photo to ~/Pictures
    │
    no ──▶ Loop back
```

---

## Configuration

You can tweak these constants at the top of `main.py`:

| Variable | Default | Description |
|---|---|---|
| `HOLD_DURATION` | `1.0` | Seconds to hold gesture before capture |
| `cooldown_until` offset | `2.0` | Seconds between allowed captures |
| `save_dir` | `~/Pictures` | Where photos are saved |
| `min_detection_confidence` | `0.7` | MediaPipe hand detection threshold |

---

## Saving Photos

Photos are saved as `.jpg` files with a timestamp filename:

```
thumbs_up_20240327_143512.jpg
```

**Default save locations:**

- macOS / Linux: `~/Pictures/`
- Windows: `C:\Users\YourName\Pictures\` *(update `save_dir` in `main.py`)*

---

## Project Structure

```
thumbs-up-camera/
├── main.py        # Main application
└── README.md
```

---

## Roadmap

- [ ] Countdown flash effect on capture
- [ ] Sound feedback (shutter click)
- [ ] Support for additional gestures (peace sign, open palm, etc.)
- [ ] GUI settings panel for configuration
- [ ] Cross-platform photo library integration

---

## License

MIT License — feel free to use, modify, and distribute.
