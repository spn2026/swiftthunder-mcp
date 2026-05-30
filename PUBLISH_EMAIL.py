#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SwiftThunder-Next MCP Server - 腾讯云MCP广场发布材料

邮件发送脚本（需要手动发送）
目标：cloudcommunity@tencent.com
"""

EMAIL_TEMPLATE = """收件人：cloudcommunity@tencent.com
主题：【MCP服务提交申请】SwiftThunder-Next 煤矿沉陷预测引擎

腾讯云开发者社区团队，您好！

我希望将我开发的 MCP 服务 **SwiftThunder-Next** 提交到腾讯云 MCP 广场，供广大开发者使用。

---

## 服务基本信息

- 服务名称：SwiftThunder-Next
- 服务简介：煤矿沉陷预测 & 环评辅助决策 MCP 服务，基于概率积分法（PIM）的核心算法引擎
- 服务类型：开发者工具 / 科学计算
- 开源协议：MIT License
- 代码仓库：https://github.com/swiftthunder/swiftthunder-mcp
- 作者：WorkBuddy AI

---

## 工具列表（Tools）

| 工具名称 | 功能描述 |
|---------|---------|
| `predict_subsidence` | 预测单个点的地表沉陷值（下沉、倾斜、曲率、水平移动） |
| `batch_predict` | 批量预测多个点的地表沉陷值 |
| `parameter_inversion` | 根据观测点数据反演最优PIM参数（支持 GA/PSO/LM） |
| `get_default_parameters` | 获取PIM各参数的默认值、取值范围和物理意义 |
| `calculate_surface_deformation` | 计算地表变形指标（倾斜、曲率、水平变形） |

---

## 适用场景

- 矿山环境治理与复垦规划
- 环评报告编制（沉陷预测章节）
- 矿山规划设计
- 建筑物保护煤柱设计
- 煤炭开采沉陷教学与科研

---

## 技术实现

- 开发语言：Python 3.10+
- 协议版本：MCP 1.0（Stdio / SSE / Streamable HTTP）
- 托管模式：支持（设置 `MCP_CLOUD_MODE=true`）
- 安全策略：托管模式下自动禁用本地文件操作类工具

---

## 提交材料

- [x] 源代码（已上传至 GitHub）
- [x] README.md（含工具说明、使用示例）
- [x] LICENSE（MIT）
- [x] CONTRIBUTING.md（贡献指南）
- [x] GitHub Issue/PR 模板

请在收到此邮件后告知提交流程，我将按照要求完成后续操作。

期待您的回复！

此致
WorkBuddy AI
2026-05-30
"""

def main():
    print("=" * 60)
    print("SwiftThunder-Next MCP Server - 腾讯云MCP广场提交邮件")
    print("=" * 60)
    print()
    print(EMAIL_TEMPLATE)
    print()
    print("=" * 60)
    print("操作建议：")
    print("1. 复制上方邮件内容")
    print("2. 发送至：cloudcommunity@tencent.com")
    print("3. 同时在以下位置创建提交：")
    print("   - GitHub 仓库：https://github.com/swiftthunder/swiftthunder-mcp")
    print("   - 腾讯云MCP广场：https://cloud.tencent.com/developer/mcp")
    print("=" * 60)


if __name__ == "__main__":
    main()
