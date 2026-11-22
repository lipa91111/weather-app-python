import shutil
import tempfile
import time
from pathlib import Path
from urllib.request import urlopen

import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision


MODEL_URL = (
    "https://storage.googleapis.com/mediapipe-models/gesture_recognizer/"
    "gesture_recognizer/float16/1/gesture_recognizer.task"
)
MODEL_PATH = (
    Path.home() / ".cache" / "hand-gesture-recognizer" / "gesture_recognizer.task"
)
GESTURE_NAMES = {
    "Open_Palm": "Otwarta dłoń",
    "Closed_Fist": "Pięść",
    "Thumb_Up": "Kciuk w górę",
}


def get_model_path() -> Path:
    if MODEL_PATH.exists():
        return MODEL_PATH

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        dir=MODEL_PATH.parent, suffix=".task", delete=False
    ) as temporary_file:
        temporary_path = Path(temporary_file.name)
        try:
            with urlopen(MODEL_URL, timeout=60) as response:
                shutil.copyfileobj(response, temporary_file)
            temporary_path.replace(MODEL_PATH)
        finally:
            temporary_path.unlink(missing_ok=True)

    return MODEL_PATH


def main() -> None:
    try:
        from picamera2 import Picamera2
    except ImportError as error:
        raise SystemExit(
            "Picamera2 nie jest dostępne. Użyj Raspberry Pi OS z pakietem "
            "python3-picamera2 i uruchom program w venv utworzonym z "
            "--system-site-packages."
        ) from error

    options = vision.GestureRecognizerOptions(
        base_options=python.BaseOptions(model_asset_path=str(get_model_path())),
        running_mode=vision.RunningMode.VIDEO,
        num_hands=1,
    )
    recognizer = vision.GestureRecognizer.create_from_options(options)

    camera = Picamera2()
    camera.configure(
        camera.create_video_configuration(
            main={"size": (640, 480), "format": "RGB888"}
        )
    )
    camera_started = False
    last_gesture = None

    try:
        camera.start()
        camera_started = True
        time.sleep(2)
        print("Rozpoznawanie gestów uruchomione. Zakończ Ctrl+C.")

        while True:
            frame = camera.capture_array()
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
            timestamp_ms = time.monotonic_ns() // 1_000_000
            result = recognizer.recognize_for_video(image, timestamp_ms)

            if not result.gestures:
                gesture = "Nie wykryto dłoni"
            else:
                category = result.gestures[0][0]
                if category.category_name == "None" or category.score < 0.6:
                    gesture = "Gest nierozpoznany"
                else:
                    gesture = GESTURE_NAMES.get(
                        category.category_name, "Gest nierozpoznany"
                    )

            if gesture != last_gesture:
                print("Gest:", gesture)
                last_gesture = gesture

            preview = frame.copy()
            display_gesture = {
                "Otwarta dłoń": "Open palm",
                "Pięść": "Fist",
                "Kciuk w górę": "Thumbs up",
                "Nie wykryto dłoni": "No hand",
                "Gest nierozpoznany": "Unknown gesture",
            }[gesture]
            cv2.putText(
                preview,
                f"Gesture: {display_gesture}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (0, 255, 0),
                2,
            )
            cv2.imshow("Hand gestures", preview)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    except KeyboardInterrupt:
        print("\nZakończono.")
    finally:
        if camera_started:
            camera.stop()
        cv2.destroyAllWindows()
        recognizer.close()


if __name__ == "__main__":
    main()
