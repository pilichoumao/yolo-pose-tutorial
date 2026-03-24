# YOLO Pose 教程项目

这是一个用于跑通人体关键点完整流程的教程项目，内容覆盖：

- 使用 CVAT 进行人体关键点标注
- 将 COCO Keypoints 数据转换为 YOLO Pose 训练格式
- 安装并训练 YOLO Pose 模型
- 对模型进行验证和单图推理

项目更强调“流程跑通”和“过程留痕”，因此保留了部分训练、转换和推理结果，方便读者参考。

## 先看这里

核心教程文档在：

- [TUTORIAL.md](/e:/yolo-pose/TUTORIAL.md)

如果你是第一次进入这个项目，建议优先阅读这个文件。

## 3 步跑通

1. 阅读 [TUTORIAL.md](/e:/yolo-pose/TUTORIAL.md)，按步骤完成环境准备、标注、数据转换和训练。
2. 在 `yolopose` 虚拟环境中训练模型，得到 `ultralytics/runs/pose/train/weights/best.pt`。
3. 运行 [main.py](/e:/yolo-pose/main.py) 进行单图骨架识别：

```bash
python main.py
```

结果会保存到 `ultralytics/runs/pose/predict` 或递增目录中。

## 示例结果

下面这张图是项目当前一次单图推理得到的结果示例：

![YOLO Pose 示例结果](ultralytics/example-result.jpg)

## 根目录内容说明

### 目录

- [img](/e:/yolo-pose/img)
  存放图片相关的辅助内容。

- [input-video](/e:/yolo-pose/input-video)
  用于存放待处理的视频输入文件，可作为 `video_to_cvat_pose.py` 的输入目录。

- [test-dataset](/e:/yolo-pose/test-dataset)
  CVAT 导出的原始示例数据集，包含图片和 `person_keypoints_default.json`。
  该目录数据量较小，主要用于跑通流程，不代表正式训练数据规模。

- [test-dataset-yolo](/e:/yolo-pose/test-dataset-yolo)
  转换后的 YOLO Pose 示例数据集，包含训练集、验证集标签和 `dataset.yaml`。
  同样主要用于流程演示，不代表正式项目推荐规模。

- [ultralytics](/e:/yolo-pose/ultralytics)
  YOLO Pose 源码目录，同时保留了训练、验证和推理输出结果，便于查看实验痕迹。

- [video-pose-cvat](/e:/yolo-pose/video-pose-cvat)
  视频自动预标注输出目录。脚本会在该目录下按视频名创建子目录，并生成可导入 CVAT 的图片与标注结果。

### 文件

- [README.md](/e:/yolo-pose/README.md)
  项目概览说明。

- [TUTORIAL.md](/e:/yolo-pose/TUTORIAL.md)
  完整教程文档，是项目最重要的入口。

- [VIDEO_TO_CVAT_TUTORIAL.md](/e:/yolo-pose/VIDEO_TO_CVAT_TUTORIAL.md)
  视频预标注专题教程，详细介绍如何将视频拆帧、自动生成人体关键点预标注，并导入 CVAT 继续修标。

- [convert_cvat_coco_to_yolo_pose.py](/e:/yolo-pose/convert_cvat_coco_to_yolo_pose.py)
  将 CVAT 导出的 COCO Keypoints 数据转换为 YOLO Pose 训练格式的脚本。

- [video_to_cvat_pose.py](/e:/yolo-pose/video_to_cvat_pose.py)
  视频预标注脚本。输入一个视频后，会调用 `ffmpeg` 拆帧，并使用高精度预训练模型自动生成可导入 CVAT 的 `COCO Keypoints` 标注包。

- [main.py](/e:/yolo-pose/main.py)
  简洁的单图推理入口，用于加载训练好的模型并对一张图片进行骨架识别。

- [cvat-label-raw.json](/e:/yolo-pose/cvat-label-raw.json)
  CVAT `Labels -> Raw` 导入用的骨架标签配置示例。

- [.gitignore](/e:/yolo-pose/.gitignore)
  Git 忽略规则文件。

- [yolov8x-pose.pt](/e:/yolo-pose/yolov8x-pose.pt)
  高精度 YOLO Pose 预训练权重，可供 `video_to_cvat_pose.py` 直接调用进行视频预标注。
