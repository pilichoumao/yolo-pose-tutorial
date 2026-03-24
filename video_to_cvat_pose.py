import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


KEYPOINTS = [
    "nose",
    "left_eye",
    "right_eye",
    "left_ear",
    "right_ear",
    "left_shoulder",
    "right_shoulder",
    "left_elbow",
    "right_elbow",
    "left_wrist",
    "right_wrist",
    "left_hip",
    "right_hip",
    "left_knee",
    "right_knee",
    "left_ankle",
    "right_ankle",
]

SKELETON = [
    [16, 14], [14, 12], [17, 15], [15, 13], [12, 13],
    [6, 12], [7, 13], [6, 7], [6, 8], [7, 9],
    [8, 10], [9, 11], [2, 3], [1, 2], [1, 3],
    [2, 4], [3, 5], [4, 6], [5, 7],
]


def parse_args():
    parser = argparse.ArgumentParser(
        description="Split a video into frames, run YOLO Pose, and export a CVAT-importable COCO Keypoints package."
    )
    parser.add_argument("video", help="Input video path")
    parser.add_argument(
        "--output-root",
        default="video-pose-cvat",
        help="Root output directory. A subdirectory named after the video will be created inside it.",
    )
    parser.add_argument(
        "--model",
        default="yolov8x-pose.pt",
        help="Pose model weights to use. Defaults to a higher-accuracy pretrained model.",
    )
    parser.add_argument("--imgsz", type=int, default=640, help="Inference image size")
    parser.add_argument("--conf", type=float, default=0.25, help="Confidence threshold")
    parser.add_argument("--device", default="0", help="Inference device, e.g. 0 or cpu")
    parser.add_argument(
        "--fps",
        type=float,
        default=2.0,
        help="Frame extraction FPS. Defaults to 2.0 for practical pre-annotation density.",
    )
    return parser.parse_args()


def ensure_ffmpeg():
    try:
        subprocess.run(
            ["ffmpeg", "-version"],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except Exception as exc:
        raise RuntimeError("ffmpeg is not available in PATH.") from exc


def split_video(video_path: Path, frames_dir: Path, fps: float | None):
    frames_dir.mkdir(parents=True, exist_ok=True)
    frame_pattern = str(frames_dir / "frame_%06d.jpg")
    command = ["ffmpeg", "-y", "-i", str(video_path)]
    if fps:
        command.extend(["-vf", f"fps={fps}"])
    command.append(frame_pattern)
    subprocess.run(command, check=True)


def coco_header():
    return {
        "licenses": [{"name": "", "id": 0, "url": ""}],
        "info": {
            "contributor": "",
            "date_created": "",
            "description": "Auto-generated pose annotations from video frames",
            "url": "",
            "version": "1.0",
            "year": "",
        },
        "categories": [
            {
                "id": 1,
                "name": "person",
                "supercategory": "",
                "keypoints": KEYPOINTS,
                "skeleton": SKELETON,
            }
        ],
        "images": [],
        "annotations": [],
    }


def visibility_value(point_xy, point_conf):
    if point_conf <= 0:
        return 0
    if point_xy[0] <= 0 and point_xy[1] <= 0:
        return 0
    return 2


def main():
    args = parse_args()
    root = Path(__file__).resolve().parent
    sys.path.insert(0, str(root / "ultralytics"))

    from PIL import Image
    from ultralytics import YOLO

    video_path = Path(args.video).resolve()
    output_root = (root / args.output_root).resolve()
    output_dir = output_root / video_path.stem
    frames_dir = output_dir / "images" / "default"
    annotations_dir = output_dir / "annotations"
    annotations_dir.mkdir(parents=True, exist_ok=True)

    ensure_ffmpeg()
    split_video(video_path, frames_dir, args.fps)

    frame_paths = sorted(frames_dir.glob("*.jpg"))
    if not frame_paths:
        raise RuntimeError("No frames were extracted from the input video.")

    model = YOLO(args.model)
    coco = coco_header()
    annotation_id = 1

    for image_id, frame_path in enumerate(frame_paths, start=1):
        with Image.open(frame_path) as image:
            width, height = image.size

        coco["images"].append(
            {
                "id": image_id,
                "width": width,
                "height": height,
                "file_name": frame_path.name,
                "license": 0,
                "flickr_url": "",
                "coco_url": "",
                "date_captured": 0,
            }
        )

        result = model.predict(
            source=str(frame_path),
            imgsz=args.imgsz,
            conf=args.conf,
            device=args.device,
            verbose=False,
        )[0]

        if result.boxes is None or result.keypoints is None:
            continue

        boxes = result.boxes.xywh.cpu().tolist()
        keypoints_xy = result.keypoints.xy.cpu().tolist()
        keypoints_conf = (
            result.keypoints.conf.cpu().tolist()
            if result.keypoints.conf is not None
            else [[1.0] * len(KEYPOINTS) for _ in keypoints_xy]
        )

        for box, xy_list, conf_list in zip(boxes, keypoints_xy, keypoints_conf):
            xc, yc, w, h = box
            bbox = [xc - w / 2, yc - h / 2, w, h]
            keypoints = []
            num_keypoints = 0

            for xy, conf in zip(xy_list, conf_list):
                v = visibility_value(xy, conf)
                if v > 0:
                    num_keypoints += 1
                keypoints.extend([round(xy[0], 2), round(xy[1], 2), v])

            coco["annotations"].append(
                {
                    "id": annotation_id,
                    "image_id": image_id,
                    "category_id": 1,
                    "segmentation": [],
                    "area": round(w * h, 4),
                    "bbox": [round(value, 2) for value in bbox],
                    "iscrowd": 0,
                    "attributes": {"occluded": False, "keyframe": True},
                    "keypoints": keypoints,
                    "num_keypoints": num_keypoints,
                }
            )
            annotation_id += 1

    json_path = annotations_dir / "person_keypoints_default.json"
    json_path.write_text(json.dumps(coco, ensure_ascii=False), encoding="utf-8")

    zip_path = output_root / f"{video_path.stem}.zip"
    with ZipFile(zip_path, "w", compression=ZIP_DEFLATED) as zip_file:
        for file_path in output_dir.rglob("*"):
            if file_path.is_file():
                zip_file.write(file_path, file_path.relative_to(output_dir))

    print(f"Frames directory: {frames_dir}")
    print(f"Annotations file: {json_path}")
    print(f"CVAT package: {zip_path}")
    print("Import into CVAT as: COCO Keypoints 1.0")


if __name__ == "__main__":
    main()
