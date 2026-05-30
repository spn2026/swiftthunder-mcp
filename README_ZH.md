# SwiftThunder-Next MCP Server

> 煤矿沉陷预测 & 环评辅助决策 MCP 服务  
> 基于概率积分法（Probability Integral Method, PIM）的核心算法引擎

[![PyPI version](https://img.shields.io/pypi/v/swiftthunder-mcp.svg)](https://pypi.org/project/swiftthunder-mcp/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Tencent Cloud MCP](https://img.shields.io/badge/MCP-%E8%85%BE%E8%AE%AF%E4%BA%91-0052D9.svg)](https://cloud.tencent.com/developer/mcp/server/swiftthunder-next)

---

## 📖 简介

**SwiftThunder-Next MCP Server** 将矿山沉陷预测专业能力通过 MCP（Model Context Protocol）协议开放给 AI 助手。

核心能力：
- 🧮 **概率积分法（PIM）地表沉陷预测**
- 🔁 **参数反演**（GA / PSO / LM 三种算法）
- 📊 **批量预测与地表变形分析**（倾斜、曲率、水平变形）
- 📋 **规范参数库**（中国主要矿区默认参数）

适用于：矿山环境治理、沉陷区土地复垦、环评报告编制、矿山规划设计。

---

## 🚀 快速开始

### 安装

```bash
pip install swiftthunder-mcp
```

或从源码安装：

```bash
git clone https://github.com/swiftthunder/swiftthunder-mcp.git
cd swiftthunder-mcp
pip install -e .
```

### 运行（Stdio 模式，推荐）

```bash
swiftthunder-mcp
```

### 运行（HTTP 模式，云托管）

```bash
export MCP_CLOUD_MODE=true
export PORT=8080
swiftthunder-mcp
```

---

## 🔧 与 AI IDE 集成

### CodeBuddy / Cursor / Windsurf

在 `~/.workbuddy/mcp.json` 或项目根目录的 `.mcp.json` 中添加：

```json
{
  "mcpServers": {
    "swiftthunder-next": {
      "command": "swiftthunder-mcp"
    }
  }
}
```

### 腾讯云 MCP 广场（云托管模式）

```json
{
  "mcpServers": {
    "swiftthunder-next": {
      "type": "http",
      "url": "https://your-host/swiftthunder-mcp",
      "headers": {}
    }
  }
}
```

---

## 🛠️ 工具列表（Tools）

| 工具名称 | 描述 |
|---------|------|
| `predict_subsidence` | 预测单个点的地表沉陷值（下沉、倾斜、曲率、水平移动） |
| `batch_predict` | 批量预测多个点的地表沉陷值 |
| `parameter_inversion` | 根据观测点数据反演最优 PIM 参数（支持 GA/PSO/LM） |
| `get_default_parameters` | 获取 PIM 各参数的默认值、取值范围和物理意义 |
| `calculate_surface_deformation` | 计算地表变形指标（倾斜、曲率、水平变形） |

---

## 📝 使用示例

### 示例 1：预测单个点沉陷

```json
{
  "tool": "predict_subsidence",
  "arguments": {
    "x": 1250.0,
    "y": 980.0,
    "mining_depth": 350.0,
    "extraction_thickness": 4.5,
    "subsidence_coefficient": 0.82,
    "influence_radius": 220.0
  }
}
```

**返回示例：**

```json
{
  "subsidence": 3.725,
  "tilt": 0.001234,
  "curvature": -0.00000215,
  "horizontal_movement": 1.118,
  "distance_to_mining_center": 420.3,
  "influence_radius_used": 220.0
}
```

### 示例 2：参数反演

```json
{
  "tool": "parameter_inversion",
  "arguments": {
    "observed_points": [
      {"x": 100.0, "y": 100.0, "observed_subsidence": 2.5},
      {"x": 200.0, "y": 150.0, "observed_subsidence": 3.1},
      {"x": 300.0, "y": 200.0, "observed_subsidence": 1.8}
    ],
    "initial_params": {
      "mining_depth": 300.0,
      "extraction_thickness": 3.5,
      "subsidence_coefficient": 0.85
    },
    "method": "ga"
  }
}
```

---

## ⚙️ 概率积分法（PIM）参数说明

| 参数名 | 符号 | 典型值 | 说明 |
|--------|------|---------|------|
| 下沉系数 | $q$ | 0.6~0.95 | 覆岩岩性越硬，值越小 |
| 水平移动系数 | $b$ | 0.2~0.4 | 一般取 0.3 |
| 影响半径 | $r$ | 100~500 m | 与开采深度和覆岩性质相关 |
| 点影响半径 | $r_p$ | 30~80 m | 控制预测曲率的形态 |
| 煤层倾角 | $\alpha$ | 0°~90° | 水平为 0°，急倾为 90° |

---

## 🏗️ 项目结构

```
swiftthunder-mcp/
├── pyproject.toml          # 打包配置
├── README.md               # 本文件
├── README_ZH.md           # 中文文档
├── LICENSE                 # MIT License
└── src/
    └── swiftthunder_mcp/
        ├── __init__.py
        └── server.py      # MCP Server 主程序
```

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建特性分支（`git checkout -b feature/xxx`）
3. 提交更改（`git commit -am 'Add xxx'`）
4. 推送到分支（`git push origin feature/xxx`）
5. 创建 Pull Request

---

## 📞 联系与发布

- **腾讯云 MCP 广场**：[https://cloud.tencent.com/developer/mcp](https://cloud.tencent.com/developer/mcp)
- **GitHub 仓库**：[https://github.com/swiftthunder/swiftthunder-mcp](https://github.com/swiftthunder/swiftthunder-mcp)
- **Issue 反馈**：[GitHub Issues](https://github.com/swiftthunder/swiftthunder-mcp/issues)
- **邮箱联系**：`cloudcommunity@tencent.com`

---

## 📄 License

MIT License. 详见 [LICENSE](LICENSE) 文件。

---

> 🔬 **科研引用**：若本研究对您的工作有帮助，请引用相关概率积分法文献。  
> 主要参考：国家煤炭工业局《建筑物、水体、铁路及主要井巷煤柱留设与压煤开采规程》（2000）
