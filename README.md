# Gesture Based Game Control

Control your computer mouse using hand gestures captured by your webcam. This project uses `mediapipe` for hand tracking and `pynput`/`pyautogui` for mouse control.

## Features

- **Real-time Hand Tracking**: Uses MediaPipe to detect hand landmarks with high accuracy.
- **Cursor Control**: Move the cursor using your index finger.
- **Clicking**: Simulate left-click by pinching your index and middle fingers together.
- **Smooth Movement**: Includes a smoothing factor to reduce jitter in cursor movement.

## Prerequisites

- Python 3.x
- Webcam

## Installation

1.  **Clone the repository** (or download usage files):
    ```bash
    git clone <repository-url>
    cd gesture-based-game-control
    ```

2.  **Install dependencies**:
    It is recommended to use a virtual environment.
    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  **Run the application**:
    ```bash
    python src/GUI.py
    ```

2.  **Controls**:
    - **Move Cursor**: Point with your **Index Finger**.
    - **Click**: Bring your **Index Finger** and **Middle Finger** close together (pinch).
    - **Exit**: Press `p` key to quit the application.

## Configuration

You can adjust sensitivity and settings in `src/GUI.py`:
- `smooth_factor`: Adjusts the cursor smoothing (default: 5).
- `pinch_threshold`: Distance between fingers to trigger a click (default: 20).
- `click_finger_1` & `click_finger_2`: IDs of fingers used for clicking.

## Notes

- Ensure you have good lighting for better hand detection.
- `scrcpy` is included in `.gitignore` as it is a large external tool. If you need it for screen mirroring android games, please download it separately from the [official repo](https://github.com/Genymobile/scrcpy).
