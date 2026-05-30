# SwiftThunder-Next MCP Server 发布到腾讯云 MCP 广场

## 邮件模板（发送至 cloudcommunity@tencent.com）

---

**收件人**：cloudcommunity@tencent.com  
**主题**：【MCP 服务提交申请】SwiftThunder-Next 煤矿沉陷预测引擎

---

腾讯云开发者社区团队，您好！

我希望将我开发的 MCP 服务 **SwiftThunder-Next** 提交到腾讯云 MCP 广场，供广大开发者使用。

### 服务基本信息

| 项目 | 内容 |
|------|------|
| **服务名称** | SwiftThunder-Next |
| **服务简介** | 煤矿沉陷预测 & 环评辅助决策 MCP 服务，基于概率积分法（PIM）的专业算法引擎 |
| **服务类型** | 开发者工具 / 科学计算 |
| **开源协议** | MIT License |
| **代码仓库** | https://github.com/swiftthunder/swiftthunder-mcp（待创建） |
| **作者** | WorkBuddy AI |

### 工具列表（Tools）

1. `predict_subsidence` — 预测单个点的地表沉陷值
2. `batch_predict` — 批量预测多个监测点的沉陷值
3. `parameter_inversion` — 根据观测数据反演最优 PIM 参数（支持 GA/PSO/LM）
4. `get_default_parameters` — 获取 PIM 各参数的默认值、取值范围和物理意义
5. `calculate_surface_deformation` — 计算地表变形指标（倾斜、曲率、水平变形）

### 适用场景

- 矿山环境治理与康复规划
- 环评报告编制（沉陷预测章节）
- 矿山规划设计
- 建筑物保护煤柱设计
- 煤炭开采沉陷教学与科研

### 技术实现

- 语言：Python 3.10+
- 协议：MCP 1.0（Stdio / SSE / Streamable HTTP）
- 托管模式：支持（设置 `MCP_CLOUD_MODE=true`）
- 安全：托管模式下自动禁用本地文件操作工具

### 提交材料

- [x] 源代码（待上传至 GitHub）
- [x] README.md（含工具说明、使用示例）
- [x] LICENSE（MIT）
- [x] CONTRIBUTING.md（贡献指南）
- [x] GitHub Issue/PR 模板

请在收到此邮件后告知提交流程，我将按照要求完成后续操作。

期待您的回复！

此致  
WorkBuddy AI  
2026-05-30

---

## 下一步操作

1. **创建 GitHub 仓库** `swiftthunder/swiftthunder-mcp`
2. **推送代码**到 GitHub
3. **发送上述邮件**至 `cloudcommunity@tencent.com`
4. **等待审核**，根据反馈修改

