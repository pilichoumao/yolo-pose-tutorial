# YOLO Pose Tutorial

## 1. 环境准备（Docker）

### 目标

完成运行 CVAT 所需的基础环境准备：

- 安装 Docker Desktop
- 启用 WSL2
- 配置 Docker 资源
- 确认环境可正常运行容器

---

### 一、安装 Docker Desktop

下载地址：  
https://www.docker.com/products/docker-desktop/

#### 安装步骤

1. 下载 Docker Desktop 安装包
2. 双击运行安装程序
3. 勾选：

```text
Use WSL 2 instead of Hyper-V（推荐）
```

4. 完成安装

---

### 二、启用 WSL2

如果系统未启用 WSL2，执行以下步骤。

打开 PowerShell（管理员）：

```bash
wsl --install
```

执行完成后重启电脑。

---

### 三、验证 Docker 是否正常运行

启动 Docker Desktop，确认状态：

```text
Docker is running
```

#### 检查 Docker 是否可用

打开 PowerShell：

```bash
docker --version
docker compose version
```

正常情况下会输出版本信息。

---

### 四、配置 Docker 资源（重要）

打开 Docker Desktop：

```text
Settings -> Resources
```

建议配置：

```text
Memory: >= 6GB
CPU: >= 2
Disk: >= 20GB
```

---

### 五、检查虚拟化支持

如果 Docker 无法启动，检查：

1. BIOS 是否开启 Virtualization
2. Windows 功能中是否启用：

```text
Windows Subsystem for Linux
Virtual Machine Platform
```

---

### 六、测试容器运行（建议）

运行测试容器：

```bash
docker run hello-world
```

如果输出成功信息，说明环境正常。

---

### 参考资料

Docker Desktop 安装参考：  
https://blog.csdn.net/ZHUO__zhuo/article/details/125068660

Docker 官方文档：  
https://docs.docker.com/get-docker/

WSL 官方文档：  
https://learn.microsoft.com/en-us/windows/wsl/install

---

### 完成标志

满足以下条件：

- Docker Desktop 正常运行
- `docker --version` 可用
- `docker compose version` 可用
- 能成功运行 `hello-world` 容器

## 2. 安装并运行 CVAT

### 目标

通过 Docker 在本地成功部署并运行 CVAT，并能够通过浏览器访问。

---

### 一、获取 CVAT 源码

打开 PowerShell：

```bash
git clone https://github.com/opencv/cvat.git
cd cvat
```

---

### 二、启动 CVAT

在 `cvat` 目录下执行：

```bash
docker compose up -d
```

#### 说明

- 首次运行会自动下载镜像（约几 GB）
- 需要 5 到 15 分钟（取决于网络）
- 启动完成后容器会在后台运行

---

### 三、检查服务状态

```bash
docker ps
```

正常情况下应看到：

```text
cvat_server
cvat_ui
postgres
redis
```

---

### 四、访问 CVAT

浏览器打开：

```text
http://localhost:8080
```

---

### 五、创建管理员账号

执行：

```bash
docker exec -it cvat_server bash -ic "python3 ~/manage.py createsuperuser"
```

按照提示输入：

```text
Username: admin
Email: your_email@example.com
Password: ********
```

---

### 六、验证是否运行成功

满足以下条件：

- 能访问 http://localhost:8080
- 能登录账号
- 能进入主界面

---

### 七、常用命令

#### 启动

```bash
docker compose up -d
```

#### 停止

```bash
docker compose down
```

#### 查看日志

```bash
docker compose logs -f
```

---

### 八、常见问题

#### 无法访问 localhost:8080

检查：

```bash
docker ps
```

确认容器是否运行。

#### 镜像拉取失败

检查网络或更换镜像源后重新执行：

```bash
docker compose up -d
```

#### 端口被占用

修改 `docker-compose.yml` 中端口映射后重新启动。

---

### 参考资料

Docker Desktop 安装参考：  
https://blog.csdn.net/ZHUO__zhuo/article/details/125068660

CVAT 官方文档：  
https://docs.cvat.ai/docs/administration/basics/installation/

GitHub 仓库：  
https://github.com/opencv/cvat

---

### 完成标志

- Docker 容器全部正常运行
- 浏览器可访问 CVAT
- 成功创建并登录管理员账号

## 3. 使用 CVAT 标注并导出数据

### 目标

使用 CVAT 完成人体关键点（17 点）标注，并导出 COCO Keypoints 格式数据。

---

### 一、创建 Task 并导入图片

#### 1. 创建 Task

进入 CVAT 首页，点击右上角：

```text
+ -> Create new task
```

填写：

```text
Name: pose-dataset
```

#### 2. 配置 Labels（关键点骨架）

方法一（推荐）：使用 Raw 导入。

切换到：

```text
Labels -> Raw
```

粘贴以下内容：

```json
[
  {
    "name": "person",
    "color": "#e21277",
    "type": "skeleton",
    "sublabels": [
      {
        "name": "nose",
        "type": "points",
        "attributes": []
      },
      {
        "name": "left_eye",
        "type": "points",
        "attributes": []
      },
      {
        "name": "right_eye",
        "type": "points",
        "attributes": []
      },
      {
        "name": "left_ear",
        "type": "points",
        "attributes": []
      },
      {
        "name": "right_ear",
        "type": "points",
        "attributes": []
      },
      {
        "name": "left_shoulder",
        "type": "points",
        "attributes": []
      },
      {
        "name": "right_shoulder",
        "type": "points",
        "attributes": []
      },
      {
        "name": "left_elbow",
        "type": "points",
        "attributes": []
      },
      {
        "name": "right_elbow",
        "type": "points",
        "attributes": []
      },
      {
        "name": "left_wrist",
        "type": "points",
        "attributes": []
      },
      {
        "name": "right_wrist",
        "type": "points",
        "attributes": []
      },
      {
        "name": "left_hip",
        "type": "points",
        "attributes": []
      },
      {
        "name": "right_hip",
        "type": "points",
        "attributes": []
      },
      {
        "name": "left_knee",
        "type": "points",
        "attributes": []
      },
      {
        "name": "right_knee",
        "type": "points",
        "attributes": []
      },
      {
        "name": "left_ankle",
        "type": "points",
        "attributes": []
      },
      {
        "name": "right_ankle",
        "type": "points",
        "attributes": []
      }
    ],
    "svg": "<circle r=&quot;0.75&quot; cx=&quot;44.51365280151367&quot; cy=&quot;26.769760131835938&quot; data-type=&quot;element node&quot; data-element-id=&quot;1&quot; data-node-id=&quot;1&quot; data-label-name=&quot;nose&quot;></circle>\n<circle r=&quot;0.75&quot; cx=&quot;42.005279541015625&quot; cy=&quot;24.930286407470703&quot; data-type=&quot;element node&quot; data-element-id=&quot;2&quot; data-node-id=&quot;2&quot; data-label-name=&quot;left_eye&quot;></circle>\n<circle r=&quot;0.75&quot; cx=&quot;45.01532745361328&quot; cy=&quot;23.75971221923828&quot; data-type=&quot;element node&quot; data-element-id=&quot;3&quot; data-node-id=&quot;3&quot; data-label-name=&quot;right_eye&quot;></circle>\n<circle r=&quot;0.75&quot; cx=&quot;41.33638000488281&quot; cy=&quot;26.268085479736328&quot; data-type=&quot;element node&quot; data-element-id=&quot;4&quot; data-node-id=&quot;4&quot; data-label-name=&quot;left_ear&quot;></circle>\n<circle r=&quot;0.75&quot; cx=&quot;47.356475830078125&quot; cy=&quot;24.7630615234375&quot; data-type=&quot;element node&quot; data-element-id=&quot;5&quot; data-node-id=&quot;5&quot; data-label-name=&quot;right_ear&quot;></circle>\n<circle r=&quot;0.75&quot; cx=&quot;42.005279541015625&quot; cy=&quot;30.61593246459961&quot; data-type=&quot;element node&quot; data-element-id=&quot;6&quot; data-node-id=&quot;6&quot; data-label-name=&quot;left_shoulder&quot;></circle>\n<circle r=&quot;0.75&quot; cx=&quot;52.707672119140625&quot; cy=&quot;28.44200897216797&quot; data-type=&quot;element node&quot; data-element-id=&quot;7&quot; data-node-id=&quot;7&quot; data-label-name=&quot;right_shoulder&quot;></circle>\n<circle r=&quot;0.75&quot; cx=&quot;41.67082977294922&quot; cy=&quot;40.14775085449219&quot; data-type=&quot;element node&quot; data-element-id=&quot;8&quot; data-node-id=&quot;8&quot; data-label-name=&quot;left_elbow&quot;></circle>\n<circle r=&quot;0.75&quot; cx=&quot;58.72776794433594&quot; cy=&quot;35.96712875366211&quot; data-type=&quot;element node&quot; data-element-id=&quot;9&quot; data-node-id=&quot;9&quot; data-label-name=&quot;right_elbow&quot;></circle>\n<circle r=&quot;0.75&quot; cx=&quot;35.81795883178711&quot; cy=&quot;45.16449737548828&quot; data-type=&quot;element node&quot; data-element-id=&quot;10&quot; data-node-id=&quot;10&quot; data-label-name=&quot;left_wrist&quot;></circle>\n<circle r=&quot;0.75&quot; cx=&quot;60.90169143676758&quot; cy=&quot;42.154449462890625&quot; data-type=&quot;element node&quot; data-element-id=&quot;11&quot; data-node-id=&quot;11&quot; data-label-name=&quot;right_wrist&quot;></circle>\n<circle r=&quot;0.75&quot; cx=&quot;44.51365280151367&quot; cy=&quot;47.003971099853516&quot; data-type=&quot;element node&quot; data-element-id=&quot;12&quot; data-node-id=&quot;12&quot; data-label-name=&quot;left_hip&quot;></circle>\n<circle r=&quot;0.75&quot; cx=&quot;55.21604537963867&quot; cy=&quot;45.66617202758789&quot; data-type=&quot;element node&quot; data-element-id=&quot;13&quot; data-node-id=&quot;13&quot; data-label-name=&quot;right_hip&quot;></circle>\n<circle r=&quot;0.75&quot; cx=&quot;39.99858093261719&quot; cy=&quot;55.19799041748047&quot; data-type=&quot;element node&quot; data-element-id=&quot;14&quot; data-node-id=&quot;14&quot; data-label-name=&quot;left_knee&quot;></circle>\n<circle r=&quot;0.75&quot; cx=&quot;50.533748626708984&quot; cy=&quot;55.19799041748047&quot; data-type=&quot;element node&quot; data-element-id=&quot;15&quot; data-node-id=&quot;15&quot; data-label-name=&quot;right_knee&quot;></circle>\n<circle r=&quot;0.75&quot; cx=&quot;43.17585372924805&quot; cy=&quot;68.24153137207031&quot; data-type=&quot;element node&quot; data-element-id=&quot;16&quot; data-node-id=&quot;16&quot; data-label-name=&quot;left_ankle&quot;></circle>\n<circle r=&quot;0.75&quot; cx=&quot;52.707672119140625&quot; cy=&quot;72.42215728759766&quot; data-type=&quot;element node&quot; data-element-id=&quot;17&quot; data-node-id=&quot;17&quot; data-label-name=&quot;right_ankle&quot;></circle>",
    "attributes": []
  }
]
```

点击：

```text
Done
```

#### 3. 导入图片

在：

```text
Select files -> My computer
```

操作：

```text
Ctrl + A 全选图片 -> 拖入区域
```

或：

```text
上传 img.zip
```

#### 4. 创建任务

点击：

```text
Submit & Open
```

---

### 二、开始标注

#### 1. 进入标注界面

路径：

```text
Task -> Job -> Open
```

#### 2. 创建关键点标注

按键：

```text
N
```

选择：

```text
Skeleton
```

#### 3. 标注关键点（按顺序）

必须按以下顺序点击：

```text
nose
left_eye
right_eye
left_ear
right_ear
left_shoulder
right_shoulder
left_elbow
right_elbow
left_wrist
right_wrist
left_hip
right_hip
left_knee
right_knee
left_ankle
right_ankle
```

#### 4. 完成一个人

```text
Enter
```

#### 5. 标注多人

重复：

```text
N -> 标注 -> Enter
```

---

### 三、标注规范（重要）

#### 1. 一个目标一套关键点

```text
1 个人 = 17 个点
2 个人 = 两套 17 点
```

#### 2. 顺序必须一致

```text
必须严格按照 COCO 顺序
```

#### 3. left / right 以人物为准

```text
人物的左 / 右，不是画面左右
```

#### 4. 遮挡处理

```text
可判断位置 -> 标注
完全不可见 -> 可不标或标不可见
```

#### 5. 不标情况

```text
太小 / 模糊 / 不完整目标
```

---

### 四、保存

CVAT 自动保存，建议手动保存：

```text
Ctrl + S
```

---

### 五、导出数据

#### 1. 返回 Task 页面

```text
Tasks
```

#### 2. 导出数据

点击：

```text
Actions -> Export task dataset
```

#### 3. 选择格式（关键）

```text
COCO Keypoints 1.0
```

#### 4. 下载数据

得到：

```text
taskname.zip
```

---

### 六、导出结果结构

```text
dataset/
 ├── annotations/
 │    └── person_keypoints_default.json
 └── images/
      ├── xxx.jpg
      ├── xxx.jpg
```

---

### 七、数据验证

打开 JSON，确认存在：

```json
"keypoints": [...]
"num_keypoints": 17
```

---

### 参考资料

CVAT 人体关键点标注参考：  
https://blog.csdn.net/zhanzhengrecheng/article/details/141287558

CVAT 导出格式说明：  
https://docs.cvat.ai/docs/manual/advanced/formats/

COCO Keypoints 标准：  
https://cocodataset.org/#keypoints-2018


---

### 完成标志

```text
成功创建 Task
成功标注关键点
成功导出 COCO Keypoints 数据
```

## 4. 数据格式转换与数据集配置

### 目标

将 CVAT 导出的 COCO Keypoints 标注文件转换为 YOLO Pose 训练所需的数据集格式，并生成可直接用于训练的 `dataset.yaml` 配置文件。

说明：

- 本教程中的路径均以 `YOLO-POSE/` 目录为基准编写
- 使用时请根据你自己的项目目录结构修改实际路径
- 以下示例中的 `YOLO-POSE/` 表示项目根目录
- `test-dataset` 和 `test-dataset-yolo` 为示例数据，仅用于帮助读者跑通流程，数据量较小，不代表正式训练时推荐的数据规模

---

### 一、确认输入数据

本步骤需要准备以下内容：

- CVAT 导出的标注文件：`person_keypoints_default.json`
- 对应图片目录：`images/`

例如当前项目中的数据位置：

```text
YOLO-POSE/test-dataset/
├── annotations/
│   └── person_keypoints_default.json
└── images/
    ├── 000000000962.jpg
    ├── 000000001006.jpg
    └── ...
```

---

### 二、YOLO Pose 需要的数据格式

YOLO Pose 训练通常需要如下目录结构：

```text
dataset/
├── images/
│   ├── train/
│   └── val/
├── labels/
│   ├── train/
│   └── val/
└── dataset.yaml
```

其中：

- `images/train` 和 `images/val` 存放训练集、验证集图片
- `labels/train` 和 `labels/val` 存放与图片同名的 `.txt` 标签文件
- `dataset.yaml` 用于训练时指定数据路径、类别和关键点配置

---

### 三、标签格式说明

YOLO Pose 的每个标签文件对应一张图片，每一行表示一个目标，格式如下：

```text
class x_center y_center width height x1 y1 v1 x2 y2 v2 ... x17 y17 v17
```

说明：

- `class`：类别编号，本项目中人体为 `0`
- `x_center y_center width height`：归一化后的检测框
- `x y`：归一化后的关键点坐标
- `v`：关键点可见性，一般取值为 `0 / 1 / 2`

---

### 四、使用转换脚本

项目中已经提供转换脚本：

```text
YOLO-POSE/convert_cvat_coco_to_yolo_pose.py
```

如果你希望在 CVAT 中直接复用本项目的人体骨架配置，也可以参考：

```text
YOLO-POSE/cvat-label-raw.json
```

在项目根目录打开 PowerShell，执行：

```bash
python convert_cvat_coco_to_yolo_pose.py --json test-dataset/annotations/person_keypoints_default.json --images test-dataset/images --output test-dataset-yolo
```

该命令会完成以下操作：

- 读取 CVAT 导出的 COCO Keypoints JSON
- 将每张图片的标注转换为 YOLO Pose 标签
- 自动划分训练集和验证集
- 复制图片到目标目录
- 自动生成 `dataset.yaml`

---

### 五、转换后的输出结果

执行完成后，会生成如下目录：

```text
YOLO-POSE/test-dataset-yolo/
├── images/
│   ├── train/
│   └── val/
├── labels/
│   ├── train/
│   └── val/
└── dataset.yaml
```

本次实际转换结果为：

- 共 10 张图片
- 训练集 8 张
- 验证集 2 张

---

### 六、查看标签示例

转换后的标签文件示例：

```text
0 0.445386 0.601250 0.660796 0.618000 0.326838 0.318312 2 ...
```

含义为：

- `0` 表示类别 `person`
- 后面 4 个数表示归一化后的边界框
- 再后面是 17 个关键点的 `x y v`

---

### 七、dataset.yaml 配置示例

生成的 `dataset.yaml` 内容如下：

```yaml
path: YOLO-POSE/test-dataset-yolo
train: images/train
val: images/val

kpt_shape: [17, 3]
flip_idx: [0, 2, 1, 4, 3, 6, 5, 8, 7, 10, 9, 12, 11, 14, 13, 16, 15]

names:
  0: person
```

说明：

- `kpt_shape: [17, 3]` 表示 17 个关键点，每个关键点包含 `x y v`
- `flip_idx` 用于左右翻转时关键点映射
- `names` 中定义类别名称

---

### 八、检查是否转换成功

满足以下条件即可认为转换成功：

- 已生成 `images/train`、`images/val`
- 已生成 `labels/train`、`labels/val`
- 每张图片都有对应同名 `.txt` 标签
- 已生成 `dataset.yaml`
- 标签中包含 17 组关键点坐标

---

### 参考资料

YOLO Pose 数据集格式转换脚本：  
`YOLO-POSE/convert_cvat_coco_to_yolo_pose.py`

当前生成的数据集目录：  
`YOLO-POSE/test-dataset-yolo`

COCO Keypoints 标准：  
https://cocodataset.org/#keypoints-2018

---

### 完成标志

- 成功将 `person_keypoints_default.json` 转换为 YOLO Pose 标签
- 成功生成训练集和验证集目录
- 成功生成 `dataset.yaml`
- 数据可直接用于后续 YOLO Pose 训练

## 5. 获取 YOLO Pose 代码（拉取/安装）

### 目标

准备可用于 YOLO Pose 训练的 Python 环境，安装支持 GPU 的 PyTorch，并获取本地源码，确保后续训练与调试都可以正常进行。

---

### 一、创建虚拟环境

建议使用 Conda 创建独立环境：

```bash
conda create -n yolopose python=3.10 -y
```

该命令会创建名为 `yolopose` 的虚拟环境，并安装 `Python 3.10`。

---

### 二、激活虚拟环境

本教程中使用的虚拟环境名称为：

```text
yolopose
```

在 PowerShell 中执行：

```bash
conda activate yolopose
```

检查 Python 版本：

```bash
python --version
```

本次实际环境版本为：

```text
Python 3.10.20
```

---

### 三、检查 GPU 是否已被系统识别

在安装 PyTorch 之前，先检查系统层面是否能识别 NVIDIA GPU：

```bash
nvidia-smi
```

如果输出中能看到显卡型号、驱动版本和 CUDA Version，说明系统已正常识别 GPU。

例如：

```text
NVIDIA GeForce RTX 4060 Ti
Driver Version: 560.94
CUDA Version: 12.6
```

---

### 四、安装 GPU 版本的 PyTorch

这一部分非常重要。若直接安装部分默认依赖，可能会装成 CPU 版 `torch`，导致训练时无法使用显卡。

建议先在激活的虚拟环境中执行：

```bash
pip uninstall -y torch torchvision torchaudio
```

然后安装 CUDA 版本的 PyTorch：

```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu124
```

说明：

- `cu124` 表示安装带 CUDA 12.4 运行时的 PyTorch
- 即使系统中显示 `CUDA Version: 12.6`，通常也可以正常兼容 `cu124`
- 这一步的目标是确保 `torch.cuda.is_available()` 为 `True`

---

### 五、验证 PyTorch 是否成功识别 GPU

执行：

```bash
python -c "import torch; print(torch.__version__); print(torch.version.cuda); print(torch.cuda.is_available())"
```

理想输出应满足：

- 版本号后缀不是 `+cpu`
- `torch.version.cuda` 有值，例如 `12.4`
- `torch.cuda.is_available()` 返回 `True`

如果输出类似下面这样：

```text
2.x.x+cpu
None
False
```

说明当前安装的仍然是 CPU 版 PyTorch，需要重新安装 GPU 版。

---

### 六、安装 Ultralytics

在激活的虚拟环境中执行：

```bash
pip install ultralytics
```

该命令会安装 YOLO Pose 所需的基础运行包。

---

### 七、验证 Ultralytics 是否安装成功

执行：

```bash
yolo version
python -c "from ultralytics import YOLO; print('ok')"
```

如果输出类似如下内容，说明安装成功：

```text
8.4.24
ok
```

说明：

- `yolo version` 用于检查命令行工具是否可用
- `from ultralytics import YOLO` 用于检查 Python 接口是否可正常导入

---

### 八、获取 Ultralytics 源码

如果网络允许，可以直接通过 Git 拉取源码：

```bash
git clone https://github.com/ultralytics/ultralytics.git
```

如果终端拉取较慢或连接不稳定，也可以：

- 通过浏览器下载源码 ZIP
- 解压到项目目录中

本教程中的源码目录为：

```text
YOLO-POSE/ultralytics
```

---

### 九、本地可编辑安装源码

进入源码目录：

```bash
cd YOLO-POSE/ultralytics
```

执行本地可编辑安装：

```bash
pip install -e .
```

这样安装后：

- 当前环境会优先使用本地源码
- 后续如果修改源码，无需重复安装
- 更适合调试、阅读和二次开发

---

### 十、验证当前使用的是本地源码

执行：

```bash
python -c "import ultralytics; print(ultralytics.__file__)"
```

如果输出路径指向本地项目目录，例如：

```text
YOLO-POSE/ultralytics/ultralytics/__init__.py
```

说明当前环境已成功使用本地源码。

---

### 十一、为什么建议保留源码

仅执行 `pip install ultralytics` 就已经可以训练模型，但保留本地源码仍然有明显好处：

- 可以阅读训练、推理和数据处理实现
- 可以根据项目需要修改源码
- 便于排查报错和调整训练逻辑
- 后续做部署或功能扩展更方便

---

### 十二、检查是否准备完成

满足以下条件即可认为第 5 步完成：

- 已成功激活 `yolopose` 虚拟环境
- Python 版本正确
- 系统已正常识别 NVIDIA GPU
- 已安装 GPU 版本的 PyTorch
- `torch.cuda.is_available()` 返回 `True`
- `ultralytics` 已成功安装
- `yolo version` 可正常执行
- 已获取本地源码目录
- 执行 `pip install -e .` 后环境指向本地源码

---

### 参考资料

Ultralytics GitHub 仓库：  
https://github.com/ultralytics/ultralytics

当前本地源码目录：  
`YOLO-POSE/ultralytics`

当前虚拟环境：  
`yolopose`

PyTorch CUDA 安装索引：  
https://download.pytorch.org/whl/cu124

---

### 完成标志

- 已完成 `yolopose` 虚拟环境准备
- 已成功安装 GPU 版本 PyTorch
- 已成功安装 Ultralytics
- 已获取 YOLO Pose 本地源码
- 当前环境已可使用 GPU 进入训练阶段

## 6. YOLO Pose 训练

### 目标

基于官方提供的 YOLO Pose 预训练权重，对自定义人体关键点数据集进行微调训练，并产出可用于验证与推理的模型权重。

---

### 一、训练前确认

开始训练前，建议确认以下条件已经满足：

- 已激活 `yolopose` 虚拟环境
- 已成功安装 GPU 版本的 PyTorch
- `torch.cuda.is_available()` 返回 `True`
- 已完成数据格式转换
- 已准备好 `dataset.yaml`
- 已安装 `ultralytics`

例如本教程中的数据配置文件为：

```text
YOLO-POSE/test-dataset-yolo/dataset.yaml
```

---

### 二、YOLO Pose 是在什么基础上训练的

本教程采用的训练方式不是从零开始训练，而是基于官方预训练模型进行微调。

常用的预训练模型如下：

- `yolov8n-pose.pt`
- `yolov8s-pose.pt`
- `yolov8m-pose.pt`
- `yolov8l-pose.pt`
- `yolov8x-pose.pt`

其中：

- `n` 表示 Nano，模型最小，速度最快，适合快速验证流程
- `s` 表示 Small，适合中小规模训练
- `m / l / x` 模型更大，精度通常更高，但显存和训练时间要求更高

例如：

```bash
model=yolov8n-pose.pt
```

表示：

- 使用官方提供的 `YOLOv8 Nano Pose` 预训练权重作为初始化参数
- 在此基础上继续训练你的自定义关键点数据集
- 训练完成后生成新的 `best.pt` 和 `last.pt`

因此，实际部署和推理时应使用训练后生成的权重，而不是原始的 `yolov8n-pose.pt`。

---

### 三、推荐训练命令

通用训练命令如下：

```bash
yolo pose train data=YOLO-POSE/test-dataset-yolo/dataset.yaml model=yolov8n-pose.pt imgsz=640 epochs=100 batch=16 device=0 workers=4
```

如果是 Windows 环境，且曾经遇到 DataLoader 或页面文件相关报错，建议先使用：

```bash
yolo pose train data=YOLO-POSE/test-dataset-yolo/dataset.yaml model=yolov8n-pose.pt imgsz=640 epochs=100 batch=8 device=0 workers=0
```

---

### 四、训练命令参数说明

#### `yolo pose train`

表示使用 Ultralytics 的姿态估计训练模式。

#### `data`

示例：

```text
data=YOLO-POSE/test-dataset-yolo/dataset.yaml
```

作用：

- 指定数据集配置文件
- 其中包含训练集、验证集路径、类别和关键点信息

通常要求：

- 必须填写
- 路径要正确

#### `model`

示例：

```text
model=yolov8n-pose.pt
```

作用：

- 指定训练所使用的预训练模型

推荐取值：

- `yolov8n-pose.pt`：优先用于快速跑通流程、显存较小的设备
- `yolov8s-pose.pt`：更通用，常作为正式训练起点
- `yolov8m-pose.pt`：适合显存更充足、希望进一步提高精度的场景

经验建议：

- 8GB 显存可先从 `n` 或 `s` 开始
- 数据量较小时不建议直接使用过大的模型

#### `imgsz`

示例：

```text
imgsz=640
```

作用：

- 指定训练输入分辨率

推荐取值：

- `640`：最常用，速度与效果较平衡
- `768`：关键点较小、希望提升细节时可尝试
- `512`：显存压力较大时可降低

经验建议：

- 大多数项目先从 `640` 开始
- 图片本身分辨率较高且目标较小，可以逐步增加

#### `epochs`

示例：

```text
epochs=100
```

作用：

- 指定训练轮数

推荐取值：

- `100`：常见起点
- `200` 到 `300`：数据量较大时更常见

经验建议：

- 小数据集通常容易过拟合，需要结合验证结果观察
- 正式训练时可先用 `100` 轮观察趋势，再决定是否增加

#### `batch`

示例：

```text
batch=16
```

作用：

- 指定每次训练的批大小

推荐取值：

- `16`：8GB 到 12GB 显存常见起点
- `8`：更稳妥，适合显存较紧张的环境
- `4` 或更小：显存不足时使用

经验建议：

- 优先选择不会爆显存的最大值
- `batch` 过小可能使训练波动更明显

#### `device`

示例：

```text
device=0
```

作用：

- 指定使用哪张 GPU

常见取值：

- `0`：使用第 1 张 GPU
- `cpu`：仅 CPU 训练，不推荐用于正式训练

#### `workers`

示例：

```text
workers=4
```

作用：

- 设置数据加载进程数

推荐取值：

- `4` 到 `8`：Linux 下常见
- `0` 到 `2`：Windows 下更稳妥

经验建议：

- Windows 如果出现 `DataLoader worker exited unexpectedly`
- 或 `WinError 1455`
- 建议直接设为 `workers=0`

---

### 五、不同场景下的推荐配置

#### 1. 快速验证训练流程

```bash
yolo pose train data=YOLO-POSE/test-dataset-yolo/dataset.yaml model=yolov8n-pose.pt imgsz=640 epochs=50 batch=8 device=0 workers=0
```

特点：

- 速度快
- 占用资源少
- 适合先确认数据和环境没有问题

#### 2. 常规正式训练

```bash
yolo pose train data=YOLO-POSE/test-dataset-yolo/dataset.yaml model=yolov8s-pose.pt imgsz=640 epochs=100 batch=16 device=0 workers=4
```

特点：

- 更适合作为正式训练起点
- 速度与精度较平衡

#### 3. 显存较紧张的设备

```bash
yolo pose train data=YOLO-POSE/test-dataset-yolo/dataset.yaml model=yolov8n-pose.pt imgsz=640 epochs=100 batch=4 device=0 workers=0
```

特点：

- 更稳妥
- 更适合 Windows 或 8GB 左右显存设备

---

### 六、训练输出结果在哪里

训练完成后，结果通常保存在：

```text
runs/pose/train
```

如果重复训练，Ultralytics 会自动创建：

```text
runs/pose/train
runs/pose/train3
...
```

常见输出文件包括：

- `weights/best.pt`：验证效果最好的模型
- `weights/last.pt`：最后一个 epoch 的模型
- `results.png`：训练过程曲线图
- `results.csv`：每轮训练指标
- `args.yaml`：本次训练参数记录

通常推荐优先使用：

```text
weights/best.pt
```

---

### 七、如何判断训练是否正常

训练过程中可以重点关注：

- `box_loss` 是否整体下降
- `pose_loss` 是否整体下降
- 验证集 `mAP50`、`mAP50-95` 是否逐步提升

需要注意：

- 小数据集上的指标波动通常会比较大
- 验证集过小时，数值容易虚高，不一定代表真实泛化能力
- 如果训练集和验证集都太少，优先补充数据而不是只调整参数

---

### 八、Windows 常见问题

#### 1. `torch.cuda.is_available()` 为 `False`

通常说明安装的是 CPU 版 PyTorch，需要重新安装 CUDA 版 `torch`。

#### 2. `WinError 1455`

通常表示 Windows 页面文件过小。

处理建议：

- 调大系统虚拟内存
- 训练时设置 `workers=0`

#### 3. `DataLoader worker exited unexpectedly`

在 Windows 下较常见，通常与多进程数据加载有关。

处理建议：

```bash
workers=0
```

---

### 参考资料

Ultralytics Train 文档：  
https://docs.ultralytics.com/modes/train/

当前数据集配置文件：  
`YOLO-POSE/test-dataset-yolo/dataset.yaml`

推荐预训练模型：  
`yolov8n-pose.pt`

---

### 完成标志

- 已成功执行 YOLO Pose 训练命令
- 训练过程正常完成
- 已生成 `best.pt` 和 `last.pt`
- 模型可用于后续验证与推理

## 7. 验证与推理

### 目标

使用训练完成后的模型进行效果评估与实际预测，确认模型在验证集上的指标表现，并查看在新图片或视频上的关键点检测结果。

---

### 一、验证和推理有什么区别

虽然验证和推理都会加载训练后的模型，但用途不同：

- 验证：用于评估模型在验证集上的整体指标
- 推理：用于查看模型对新图片、视频或文件夹的实际预测效果

简单理解：

- `val` 更关注指标
- `predict` 更关注可视化结果

---

### 二、验证使用什么模型

验证和推理都应该优先使用训练后生成的最佳权重，而不是初始的预训练模型。

通常推荐使用：

```text
YOLO-POSE/ultralytics/runs/pose/train/weights/best.pt
```

说明：

- `yolov8n-pose.pt` 是训练起点
- `best.pt` 是在你的数据集上微调后效果最好的模型
- `last.pt` 是训练最后一轮保存的模型

通常：

- 优先使用 `best.pt`
- 只有在特殊调试场景下才考虑 `last.pt`

---

### 三、如何进行验证

#### 1. 基础验证命令

```bash
yolo pose val model=YOLO-POSE/ultralytics/runs/pose/train/weights/best.pt data=YOLO-POSE/test-dataset-yolo/dataset.yaml device=0
```

该命令会：

- 加载训练后的最佳模型
- 读取 `dataset.yaml`
- 自动使用其中的 `val` 验证集
- 输出检测框和关键点的各类指标

#### 2. 验证命令参数说明

##### `yolo pose val`

表示使用 Ultralytics 的姿态估计验证模式。

##### `model`

示例：

```text
model=YOLO-POSE/ultralytics/runs/pose/train/weights/best.pt
```

作用：

- 指定要评估的模型权重

推荐取值：

- 优先选择训练输出的 `best.pt`

##### `data`

示例：

```text
data=YOLO-POSE/test-dataset-yolo/dataset.yaml
```

作用：

- 指定验证所需的数据集配置文件

通常要求：

- 必须包含 `val` 路径
- `kpt_shape` 和类别信息要正确

##### `device`

示例：

```text
device=0
```

作用：

- 指定使用的计算设备

常见取值：

- `0`：第 1 张 GPU
- `cpu`：CPU 模式

##### 常用补充参数

```text
imgsz=640
batch=8
```

作用：

- `imgsz`：验证时使用的输入尺寸
- `batch`：验证时批大小

推荐取值：

- `imgsz=640`：最常见
- `batch=8` 或 `batch=16`：根据显存调整

#### 3. 验证时重点看哪些指标

日志中常见指标包括：

- `Box(P)`：检测框精度
- `Box(R)`：检测框召回率
- `mAP50`
- `mAP50-95`
- `Pose(P)`：关键点精度
- `Pose(R)`：关键点召回率
- `Pose mAP50`
- `Pose mAP50-95`

通常理解：

- `mAP50` 较容易达到较高数值
- `mAP50-95` 更严格，更能反映真实表现
- `Pose mAP50-95` 往往是关键点任务里更值得关注的指标

#### 4. 验证结果保存位置

验证结果通常会保存到：

```text
runs/pose/val
```

如果重复执行，则可能为：

```text
runs/pose/val2
runs/pose/val3
```

---

### 四、如何进行推理

#### 1. 推荐方式：通过 `main.py` 进行单张图片推理

如果项目根目录下已经提供了简洁入口脚本：

```text
YOLO-POSE/main.py
```

那么激活虚拟环境后，直接执行：

```bash
python main.py
```

该脚本会默认完成以下操作：

- 加载训练好的模型 `YOLO-POSE/ultralytics/runs/pose/train/weights/best.pt`
- 对测试图片 `YOLO-POSE/ultralytics/test.jpg` 进行骨架识别
- 将结果保存到 `YOLO-POSE/ultralytics/runs/pose/predict` 或递增目录中

这种方式更适合教程读者直接上手，因为：

- 命令更短
- 不需要手动拼接完整参数
- 更适合作为项目中的示例入口

#### 2. 补充方式：使用命令行进行单张图片推理

如果要测试单张图片，例如：

```text
YOLO-POSE/ultralytics/test.jpg
```

可执行：

```bash
yolo pose predict model=YOLO-POSE/ultralytics/runs/pose/train/weights/best.pt source=YOLO-POSE/ultralytics/test.jpg device=0
```

#### 3. 文件夹推理

如果要对整个图片目录进行预测：

```bash
yolo pose predict model=YOLO-POSE/ultralytics/runs/pose/train/weights/best.pt source=YOLO-POSE/test-dataset/images device=0
```

#### 4. 视频推理

如果要对视频进行预测：

```bash
yolo pose predict model=YOLO-POSE/ultralytics/runs/pose/train/weights/best.pt source=YOLO-POSE/demo.mp4 device=0
```

---

### 五、推理命令参数说明

在使用 `main.py` 时，相关参数已经预先写在脚本中，读者通常只需要直接运行即可。  
如果你希望更灵活地指定模型、图片、阈值和输出方式，则可以使用下面的命令行方式。

#### `yolo pose predict`

表示使用 Ultralytics 的姿态估计推理模式。

#### `model`

示例：

```text
model=YOLO-POSE/ultralytics/runs/pose/train/weights/best.pt
```

作用：

- 指定用于推理的模型权重

推荐取值：

- 优先使用 `best.pt`

#### `source`

示例：

```text
source=YOLO-POSE/ultralytics/test.jpg
```

作用：

- 指定要预测的输入源

支持的类型通常包括：

- 单张图片
- 图片文件夹
- 视频文件
- 摄像头

#### `device`

示例：

```text
device=0
```

作用：

- 指定推理设备

常见取值：

- `0`：GPU
- `cpu`：CPU

#### `imgsz`

示例：

```text
imgsz=640
```

作用：

- 指定推理分辨率

推荐取值：

- `640`：最常见
- 如果目标较小，可尝试 `768`

#### `conf`

示例：

```text
conf=0.25
```

作用：

- 设置预测置信度阈值

常见理解：

- 值越低，保留的目标越多，但误检也可能增加
- 值越高，输出更严格，但可能漏检

推荐取值：

- `0.25`：默认常用
- `0.3` 到 `0.5`：希望减少误检时可提高

#### `save`

示例：

```text
save=True
```

作用：

- 是否保存可视化结果

通常建议：

- 默认开启保存，方便查看输出结果

#### `show`

示例：

```text
show=True
```

作用：

- 是否直接弹出窗口显示预测结果

注意：

- 在远程终端或无图形界面环境中不一定适合使用

#### `save_txt`

示例：

```text
save_txt=True
```

作用：

- 保存预测结果的文本输出

适合场景：

- 需要后处理
- 需要导出预测坐标

---

### 六、推荐推理命令

#### 1. 最推荐的单张图片推理入口

```bash
python main.py
```

适合：

- 教程读者快速跑通流程
- 用项目默认测试图快速检查模型效果

#### 2. 命令行单张图片推理

```bash
yolo pose predict model=YOLO-POSE/ultralytics/runs/pose/train/weights/best.pt source=YOLO-POSE/ultralytics/test.jpg imgsz=640 conf=0.25 device=0 save=True
```

适合：

- 查看模型在单张图片上的预测效果

#### 3. 对整个图片目录推理

```bash
yolo pose predict model=YOLO-POSE/ultralytics/runs/pose/train/weights/best.pt source=YOLO-POSE/test-dataset/images imgsz=640 conf=0.25 device=0 save=True
```

适合：

- 批量检查模型输出效果

#### 4. 需要保存文本结果时

```bash
yolo pose predict model=YOLO-POSE/ultralytics/runs/pose/train/weights/best.pt source=YOLO-POSE/ultralytics/test.jpg imgsz=640 conf=0.25 device=0 save=True save_txt=True
```

---

### 七、推理结果保存在哪里

推理结果通常保存在：

```text
runs/pose/predict
```

如果重复执行，会自动生成：

```text
runs/pose/predict2
runs/pose/predict3
```

输出内容通常包括：

- 绘制了人体框和关键点的图片
- 可选的预测文本文件

如何查看输出图：

- 打开 `YOLO-POSE/ultralytics/runs/pose/predict*` 目录
- 查看其中生成的预测图片
- 如果多次运行，最新结果通常在编号最大的 `predict` 目录中

---

### 八、如何判断推理结果是否合理

可以从以下几个方面观察：

- 人体检测框是否准确包住目标
- 关键点位置是否大致落在对应关节处
- 左右关键点是否没有明显混乱
- 遮挡情况下关键点是否仍有合理输出

若发现问题较多，优先检查：

- 训练数据是否足够
- 标注顺序是否严格一致
- 训练集和验证集是否分布合理
- 推理图片与训练图片差异是否过大

---

### 九、常见问题

#### 1. 推理结果里没有框或关键点

可能原因：

- `conf` 设置过高
- 模型训练不足
- 输入图片与训练数据差异较大

建议：

- 适当调低 `conf`
- 检查训练是否完成
- 检查标注质量

#### 2. 框有了，但关键点效果差

通常说明：

- 检测分支学到了，但关键点分支还不够稳定

建议：

- 增加训练数据
- 增加训练轮数
- 检查关键点标注是否稳定一致

#### 3. 指标很好，但真实图片效果一般

通常说明：

- 验证集过小
- 验证集与训练集分布太接近

建议：

- 扩大验证集
- 使用更多真实场景图片进行推理测试

---

### 参考资料

Ultralytics Predict 文档：  
https://docs.ultralytics.com/modes/predict/

Ultralytics Val 文档：  
https://docs.ultralytics.com/modes/val/

当前单图测试示例：  
`YOLO-POSE/ultralytics/test.jpg`

当前训练输出目录：  
`YOLO-POSE/ultralytics/runs/pose/train`

---

### 完成标志

- 已能使用 `best.pt` 完成验证
- 已能对单张图片或文件夹进行推理
- 已成功保存可视化结果
- 能根据输出结果判断模型效果
