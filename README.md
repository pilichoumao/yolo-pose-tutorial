# YOLO Pose 教程项目

本项目的目标是完整跑通一套人体关键点训练流程，包括：

- 使用 CVAT 进行人体关键点标注
- 将 CVAT 导出的 COCO Keypoints 数据转换为 YOLO Pose 训练格式
- 配置并训练 YOLO Pose 模型
- 进行验证与推理测试

本项目更强调“流程跑通”和“过程留痕”，因此保留了部分训练、转换和验证产生的结果，便于读者参考和复现。

项目同时提供了一个简洁的单图推理入口：

- [main.py](/e:/yolo-pose/main.py)

激活 `yolopose` 虚拟环境后可直接运行：

```bash
python main.py
```

该脚本会加载训练得到的 `best.pt`，并对 `ultralytics/test.jpg` 进行骨架识别，结果保存到 `ultralytics/runs/pose/` 下。

## 重点说明

项目的核心教程文档在：

- [TUTORIAL.md](/e:/yolo-pose/TUTORIAL.md)

如果你是第一次阅读本项目，建议优先从这个文件开始。该文档已经按步骤整理了环境准备、CVAT 标注、数据转换、代码安装、模型训练、验证与推理等完整流程。

## 根目录内容说明

### 目录

- [img](/e:/yolo-pose/img)
  用于存放图片相关内容，可作为补充素材或过程中的辅助文件目录。

- [test-dataset](/e:/yolo-pose/test-dataset)
  CVAT 导出的原始数据集目录，包含原始图片和 `person_keypoints_default.json` 标注文件。

- [test-dataset-yolo](/e:/yolo-pose/test-dataset-yolo)
  由 COCO Keypoints 转换得到的 YOLO Pose 训练数据集，包含 `images/train`、`images/val`、`labels/train`、`labels/val` 以及 `dataset.yaml`。

- [ultralytics](/e:/yolo-pose/ultralytics)
  YOLO Pose 源码目录，用于模型训练、验证与推理。目录下同时保留了本项目训练产生的 `runs/` 结果，方便读者查看实验痕迹。

### 文件

- [README.md](/e:/yolo-pose/README.md)
  项目说明文件，用于快速了解项目结构和用途。

- [TUTORIAL.md](/e:/yolo-pose/TUTORIAL.md)
  项目的核心教程文档，记录完整操作流程，是最重要的阅读入口。

- [convert_cvat_coco_to_yolo_pose.py](/e:/yolo-pose/convert_cvat_coco_to_yolo_pose.py)
  数据转换脚本，用于将 CVAT 导出的 COCO Keypoints 标注转换为 YOLO Pose 可训练的数据格式。

- [main.py](/e:/yolo-pose/main.py)
  简洁的单图推理入口脚本，用于加载训练好的模型并对一张图片进行骨架识别。

- [raw](/e:/yolo-pose/raw)
  与标注配置相关的原始内容文件，可作为数据标注或配置过程中的参考材料。

- [.gitignore](/e:/yolo-pose/.gitignore)
  Git 忽略规则文件。当前仅忽略常规缓存、构建产物以及自动下载的基础权重文件，同时保留训练与验证痕迹。

## 使用建议

建议按照 [TUTORIAL.md](/e:/yolo-pose/TUTORIAL.md) 的顺序阅读和操作。  
如果你只想快速了解项目结构，可以先阅读本文件；如果你想真正复现整个流程，应直接进入教程文档。
