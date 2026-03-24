# 视频预标注并导入 CVAT 教程

## 目标

使用项目根目录下的 `video_to_cvat_pose.py` 脚本，将一个输入视频自动拆分为帧，并基于 YOLO Pose 预训练模型生成人体关键点预标注结果，最终导出为可直接导入 CVAT 的 `COCO Keypoints 1.0` 数据包。

该流程的目的不是替代人工标注，而是为 CVAT 提供一个可继续微调的预标注底稿，从而减少从零开始逐帧标注的工作量。

## 适用场景

- 需要对视频中的人体做关键点标注
- 希望先利用预训练模型自动生成初始结果
- 再在 CVAT 中进行人工修正和补标

## 前置条件

开始前请确认以下条件已满足：

- 已激活 `yolopose` 虚拟环境
- 已安装 `ffmpeg`
- 已安装 `ultralytics`
- 当前环境可正常使用 GPU
- 项目根目录下存在 `video_to_cvat_pose.py`

可先执行以下命令检查：

```bash
ffmpeg -version
python -c "import torch; print(torch.cuda.is_available())"
```

## 脚本位置

脚本位于：

```text
YOLO-POSE/video_to_cvat_pose.py
```

## 输出结构

脚本默认会将结果输出到：

```text
YOLO-POSE/video-pose-cvat/
```

并在该目录下按视频文件名创建子目录。

例如输入视频为：

```text
YOLO-POSE/input-video/demo.mp4
```

输出将类似：

```text
YOLO-POSE/video-pose-cvat/
├── demo/
│   ├── images/
│   │   └── default/
│   │       ├── frame_000001.jpg
│   │       ├── frame_000002.jpg
│   │       └── ...
│   └── annotations/
│       └── person_keypoints_default.json
└── demo.zip
```

其中：

- `demo/images/default/` 存放拆分出来的视频帧
- `demo/annotations/person_keypoints_default.json` 为自动生成的关键点标注
- `demo.zip` 为可直接导入 CVAT 的数据包

## 默认行为说明

该脚本默认使用以下设置：

- 模型：`yolov8x-pose.pt`
- 推理尺寸：`640`
- 置信度阈值：`0.25`
- 设备：`0`
- 抽帧频率：`2 FPS`

这组默认值更适合“先自动预标注，再进 CVAT 微调”的场景。

其中：

- `yolov8x-pose.pt` 精度较高，适合提高预标注质量
- `2 FPS` 可以减少连续重复帧数量，降低后续修标工作量

## 基础用法

### 1. 最常用命令

```bash
python video_to_cvat_pose.py YOLO-POSE/input-video/demo.mp4
```

这条命令会：

- 读取视频 `demo.mp4`
- 以 `2 FPS` 拆帧
- 使用 `yolov8x-pose.pt` 做逐帧骨架识别
- 生成 `COCO Keypoints` 标注文件
- 打包输出为 `YOLO-POSE/video-pose-cvat/demo.zip`

### 2. 指定抽帧频率

```bash
python video_to_cvat_pose.py YOLO-POSE/input-video/demo.mp4 --fps 1
```

适合：

- 视频较长
- 不需要太密集的标注帧
- 希望进一步减少人工修正成本

### 3. 指定模型权重

```bash
python video_to_cvat_pose.py YOLO-POSE/input-video/demo.mp4 --model YOLO-POSE/yolov8x-pose.pt
```

适合：

- 你希望显式指定本地模型路径
- 避免依赖自动下载逻辑

### 4. 指定推理设备

```bash
python video_to_cvat_pose.py YOLO-POSE/input-video/demo.mp4 --device 0
```

如果需要 CPU 推理，也可以：

```bash
python video_to_cvat_pose.py YOLO-POSE/input-video/demo.mp4 --device cpu
```

但不建议在较长视频上使用 CPU。

## 参数说明

### `video`

示例：

```text
YOLO-POSE/input-video/demo.mp4
```

作用：

- 指定输入视频路径

说明：

- 必填参数
- 支持常见视频格式，如 `mp4`、`avi`、`mov`

### `--output-root`

默认值：

```text
video-pose-cvat
```

作用：

- 指定输出根目录

脚本会在这个根目录下，自动创建一个与视频同名的子目录。

示例：

```bash
python video_to_cvat_pose.py YOLO-POSE/input-video/demo.mp4 --output-root my-output
```

则输出会在：

```text
YOLO-POSE/my-output/demo/
```

### `--model`

默认值：

```text
yolov8x-pose.pt
```

作用：

- 指定用于预标注的 YOLO Pose 模型权重

推荐说明：

- `yolov8x-pose.pt`：精度较高，适合预标注
- 如果机器资源有限，可改为更小模型，但预标注质量可能下降

### `--imgsz`

默认值：

```text
640
```

作用：

- 指定推理输入尺寸

建议：

- `640`：常用且较稳妥
- 若人物较小，可尝试更高分辨率，但速度会下降

### `--conf`

默认值：

```text
0.25
```

作用：

- 设置检测置信度阈值

建议：

- `0.25`：默认常用
- 若误检较多，可提高到 `0.3` 或 `0.4`
- 若漏检较多，可适当调低

### `--device`

默认值：

```text
0
```

作用：

- 指定推理设备

常见取值：

- `0`：第 1 张 GPU
- `cpu`：CPU

### `--fps`

默认值：

```text
2.0
```

作用：

- 指定视频拆帧频率

建议：

- `2`：适合大多数预标注场景
- `1`：视频较长时更省人工
- `5` 或更高：适合需要更密集关键帧的场景，但后续修标工作量会明显增加

## 生成结果如何理解

脚本生成的是：

- 图片帧
- 每帧对应的人体框与 17 点关键点
- COCO Keypoints 格式的 JSON 标注
- 最终打包好的 zip 文件

注意：

- 这些结果是“自动预标注”
- 不能直接视为最终人工标注结果
- 仍然需要导入 CVAT 后进行检查、修正、补标

## 如何导入 CVAT

### 方法概览

如果你已经在 CVAT 中创建好了任务并导入了图片，那么下一步是上传标注文件，而不是重新上传图片。

推荐使用脚本生成的 zip 文件：

```text
YOLO-POSE/video-pose-cvat/demo.zip
```

### 导入步骤

1. 打开 CVAT 的 `Tasks` 页面
2. 找到对应任务
3. 点击任务上的 `Actions`
4. 选择 `Upload annotations`
5. 在格式中选择：

```text
COCO Keypoints 1.0
```

6. 上传脚本生成的 zip 文件，例如：

```text
YOLO-POSE/video-pose-cvat/demo.zip
```

### 为什么用 zip

因为脚本打包后的 zip 内已经包含：

- `images/default/*.jpg`
- `annotations/person_keypoints_default.json`

这正是 CVAT 可识别的 `COCO Keypoints` 导入结构。

### 导入成功后可以做什么

导入成功后，你可以在 CVAT 中：

- 检查关键点位置是否准确
- 微调关节点位置
- 删除误检的人体
- 补充漏检的人体
- 修复被遮挡或识别不准的关键点

这比完全从零开始标注要高效得多。

## 常见问题

### 1. 导入时找不到 `Upload annotations`

通常是因为你当前处于 `Job` 的标注界面。  
需要先返回 `Tasks` 页面，才能看到任务级别的 `Actions -> Upload annotations`。

### 2. 导入后没有任何标注

可能原因：

- 上传格式选错了
- 任务中的图片和 zip 包中的图片文件名不匹配
- 脚本预标注结果本身为空

建议：

- 确认选择的是 `COCO Keypoints 1.0`
- 确认导入的任务就是对应那一批图片

### 3. 预标注效果不理想

这是正常情况，尤其在：

- 光照复杂
- 人体较小
- 遮挡严重
- 监控角度特殊

这种情况下，自动预标注只能作为初稿，仍需人工微调。

## 推荐使用顺序

建议按以下顺序使用：

1. 准备视频放入 `YOLO-POSE/input-video/`
2. 运行 `video_to_cvat_pose.py`
3. 得到 `YOLO-POSE/video-pose-cvat/视频名.zip`
4. 在 CVAT 中创建任务并导入图片
5. 在任务页执行 `Upload annotations`
6. 选择 `COCO Keypoints 1.0`
7. 导入 zip 包后继续修标

## 结果目标

完成后，你应该得到：

- 一套自动预标注的人体关键点数据
- 一个可继续在 CVAT 中微调的任务
- 明显减少的人工标注工作量
