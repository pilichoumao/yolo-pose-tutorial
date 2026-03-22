import argparse
import json
import random
import shutil
from pathlib import Path


def parse_args():
    parser = argparse.ArgumentParser(
        description="Convert CVAT COCO Keypoints export to YOLO Pose dataset format."
    )
    parser.add_argument("--json", required=True, help="Path to person_keypoints_default.json")
    parser.add_argument("--images", required=True, help="Directory containing source images")
    parser.add_argument("--output", required=True, help="Output dataset directory")
    parser.add_argument("--train-ratio", type=float, default=0.8, help="Train split ratio")
    parser.add_argument("--seed", type=int, default=42, help="Random seed for split")
    return parser.parse_args()


def ensure_dirs(root: Path):
    for rel in ("images/train", "images/val", "labels/train", "labels/val"):
        (root / rel).mkdir(parents=True, exist_ok=True)


def normalize_bbox(bbox, width, height):
    x, y, w, h = bbox
    xc = (x + w / 2.0) / width
    yc = (y + h / 2.0) / height
    return xc, yc, w / width, h / height


def normalize_keypoints(keypoints, width, height):
    parts = []
    for i in range(0, len(keypoints), 3):
        x, y, v = keypoints[i : i + 3]
        parts.extend([x / width, y / height, v])
    return parts


def build_label_line(annotation, image_info):
    width = image_info["width"]
    height = image_info["height"]
    bbox = normalize_bbox(annotation["bbox"], width, height)
    kpts = normalize_keypoints(annotation["keypoints"], width, height)
    values = [0, *bbox, *kpts]
    return " ".join(
        str(int(v)) if isinstance(v, int) or (isinstance(v, float) and v.is_integer()) else f"{v:.6f}"
        for v in values
    )


def main():
    args = parse_args()
    json_path = Path(args.json)
    images_dir = Path(args.images)
    output_dir = Path(args.output)

    with json_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    images = {item["id"]: item for item in data["images"]}
    grouped = {}
    for ann in data["annotations"]:
        grouped.setdefault(ann["image_id"], []).append(ann)

    image_ids = sorted(grouped.keys())
    rng = random.Random(args.seed)
    rng.shuffle(image_ids)
    train_count = max(1, int(len(image_ids) * args.train_ratio))
    train_ids = set(image_ids[:train_count])

    ensure_dirs(output_dir)

    for image_id, anns in grouped.items():
        image_info = images[image_id]
        split = "train" if image_id in train_ids else "val"
        src_img = images_dir / image_info["file_name"]
        dst_img = output_dir / "images" / split / image_info["file_name"]
        dst_label = output_dir / "labels" / split / f"{Path(image_info['file_name']).stem}.txt"

        if not src_img.exists():
            raise FileNotFoundError(f"Missing image: {src_img}")

        shutil.copy2(src_img, dst_img)
        lines = [build_label_line(ann, image_info) for ann in anns if ann.get("num_keypoints", 0) > 0]
        dst_label.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")

    yaml_text = "\n".join(
        [
            f"path: {output_dir.resolve().as_posix()}",
            "train: images/train",
            "val: images/val",
            "",
            "kpt_shape: [17, 3]",
            "flip_idx: [0, 2, 1, 4, 3, 6, 5, 8, 7, 10, 9, 12, 11, 14, 13, 16, 15]",
            "",
            "names:",
            "  0: person",
            "",
        ]
    )
    (output_dir / "dataset.yaml").write_text(yaml_text, encoding="utf-8")

    print(f"Converted {len(image_ids)} images to: {output_dir}")
    print(f"Train: {len(train_ids)} | Val: {len(image_ids) - len(train_ids)}")


if __name__ == "__main__":
    main()
