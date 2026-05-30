# 贡献指南

感谢您对 SwiftThunder-Next MCP Server 的关注！

## 开发流程

1. Fork 本仓库
2. 创建特性分支：`git checkout -b feature/your-feature`
3. 提交更改：`git commit -am 'Add some feature'`
4. 推送到分支：`git push origin feature/your-feature`
5. 创建 Pull Request

## 代码规范

- 使用 Python 3.10+ 语法
- 遵循 PEP 8 代码风格
- 添加类型注解（typing 模块）
- 为所有 public 函数添加 docstring（中文）

## MCP 工具开发规范

每个 MCP 工具对应 `server.py` 中的一个 `@mcp.tool()` 函数：

```python
@mcp.tool()
def your_tool(
    param1: str,
    param2: int,
) -> dict:
    """工具功能描述（中文）
    
    Args:
        param1: 参数1描述
        param2: 参数2描述
    
    Returns:
        返回值描述
    """
    # 实现
    return {"result": ...}
```

## 参数反演算法改进

当前 `parameter_inversion()` 使用简化网格搜索。  
欢迎提交以下算法的完整实现：

- **GA**（遗传算法）：全局优化，适合多参数反演
- **PSO**（粒子群优化）：收敛快，适合连续参数空间  
- **LM**（列文伯格-马夸尔特）：局部收敛快，适合精调

## Issue 报告

- **Bug Report**：使用 GitHub Issue 模板，提供复现步骤
- **Feature Request**：描述使用场景和预期行为
- **算法讨论**：欢迎概率积分法相关学术讨论

## 联系方式

- GitHub Issues：https://github.com/swiftthunder/swiftthunder-mcp/issues
- 腾讯云社区邮箱：cloudcommunity@tencent.com（MCP 提交通道）
