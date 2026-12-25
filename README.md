# ML Release

本仓库用于存放和发布个人机器学习/深度学习实验的权重、配置、推理脚本和实验说明，不包含原始大数据集和中间大体积产物。

## 目录说明
- `weights/`：按实验/任务存放训练权重
- `configs/`：按实验存放配置文件
- `scripts/`：通用工具与各实验训练/推理/评估脚本
- `docs/`：实验说明、指标表、图表
- `README.md`：总索引与使用说明

## 实验/任务索引

| 实验名称 | 任务类型 | 代码入口 | 配置 | 权重 | 关键指标 | 状态 |
|---|---|---|---|---|---|---|
| rf_emitter_supervised_cls | 辐射源个体识别-监督分类 | `scripts/rf_emitter_supervised_cls/...` | `configs/...` | `weights/...` | 待补充 | 已完成/进行中 |
| rf_emitter_supervised_contrastive | 辐射源个体识别-监督对比表征学习 | `scripts/...` | `configs/...` | `weights/...` | 待补充 | 已完成/进行中 |

## 运行环境
- Python 3.10（`ml_env`）
- PyTorch 2.7.0 + CUDA 12.8
- 其他依赖见 `requirements.txt`

## 使用方式
1. 克隆本仓库
2. 安装依赖
3. 按对应实验目录中的说明运行脚本

## 数据与上传规范
- 原始 IQ 数据、中间 `.npz` 切片、大型输出图片不提交到 Git。
- 单个权重文件建议小于 100MB；超过请用 GitHub Releases 或 Git LFS。
- 不提交 API Key、密码、私钥及含敏感路径的文件。