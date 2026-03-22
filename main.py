import sys
from pathlib import Path

def main():
    root = Path(__file__).resolve().parent
    sys.path.insert(0, str(root / "ultralytics"))

    from ultralytics import YOLO

    model_path = root / "ultralytics" / "runs" / "pose" / "train" / "weights" / "best.pt"
    image_path = root / "ultralytics" / "test.jpg"

    model = YOLO(str(model_path))
    model.predict(
        source=str(image_path),
        imgsz=640,
        conf=0.25,
        device=0,
        save=True,
        project=str(root / "ultralytics" / "runs" / "pose"),
        name="predict",
    )


if __name__ == "__main__":
    main()
