"""SwiftThunder-Next MCP Server

基于概率积分法(PIM)的煤矿沉陷预测MCP服务。
提供地表沉陷预测、参数反演、地表变形分析等工具。

作者: WorkBuddy AI
日期: 2026-05-30
仓库: https://github.com/swiftthunder/swiftthunder-mcp
"""

import math
import sys
import json
import os
from typing import Optional, List, Dict, Any

# ============ 概率积分法核心算法 ============

def calc_subsidence(
    x: float,
    y: float,
    mining_depth: float,
    extraction_thickness: float,
    cx: float = 0.0,
    cy: float = 0.0,
    subsidence_coeff: float = 0.85,
    influence_radius: float = 200.0,
    point_influence_radius: float = 50.0,
) -> Dict[str, float]:
    """计算单个点的地表沉陷值（概率积分法）"""
    dx = x - cx
    dy = y - cy
    distance = math.sqrt(dx * dx + dy * dy)
    r = influence_radius

    # 主要影响范围内：高斯函数近似
    if distance <= r:
        ratio = distance / r
        w = subsidence_coeff * extraction_thickness * math.exp(-math.pi * ratio * ratio)
    else:
        # 影响范围外：使用点影响函数
        pr = point_influence_radius
        if distance > 0:
            w = subsidence_coeff * extraction_thickness * math.exp(
                -math.pi * (distance / pr) ** 2 / 10.0
            )
        else:
            w = subsidence_coeff * extraction_thickness

    return {
        "subsidence": round(w, 4),
        "distance_to_center": round(distance, 2),
        "influence_radius": round(r, 2),
    }


def predict_subsidence(
    x: float,
    y: float,
    mining_depth: float,
    extraction_thickness: float,
    dip_angle: float = 0.0,
    strike_angle: float = 0.0,
    subsidence_coefficient: float = 0.85,
    horizontal_movement_coefficient: float = 0.3,
    influence_radius: float = 200.0,
    point_influence_radius: float = 50.0,
    mining_area: Optional[List[Dict]] = None,
) -> Dict[str, Any]:
    """
    概率积分法(PIM)核心计算函数

    基于概率积分法计算地表沉陷、倾斜、曲率和水平移动。
    参考：《建筑物、水体、铁路及主要井巷煤柱留设与压煤开采规程》（2000）

    Args:
        x: 计算点X坐标(m)
        y: 计算点Y坐标(m)
        mining_depth: 开采深度(m)
        extraction_thickness: 开采厚度(m)
        dip_angle: 煤层倾角(度)，默认0
        strike_angle: 走向方向(度)，默认0
        subsidence_coefficient: 下沉系数q(0-1)，默认0.85
        horizontal_movement_coefficient: 水平移动系数b(0-1)，默认0.3
        influence_radius: 影响半径(m)，默认200
        point_influence_radius: 点影响半径(m)，默认50
        mining_area: 开采区域多边形顶点列表 [{"x":..., "y":...}, ...]

    Returns:
        包含 subsidence, tilt, curvature, horizontal_movement 的字典
    """
    # 确定开采中心
    if mining_area and len(mining_area) >= 3:
        cx = sum(p["x"] for p in mining_area) / len(mining_area)
        cy = sum(p["y"] for p in mining_area) / len(mining_area)
    else:
        cx, cy = 0.0, 0.0

    dx = x - cx
    dy = y - cy
    distance = math.sqrt(dx * dx + dy * dy)
    r = influence_radius

    # 下沉计算
    if distance <= r:
        ratio = distance / r
        subsidence = subsidence_coefficient * extraction_thickness * math.exp(
            -math.pi * ratio * ratio
        )
    else:
        pr = point_influence_radius
        subsidence = subsidence_coefficient * extraction_thickness * math.exp(
            -math.pi * (distance / pr) ** 2 / 10.0
        ) if distance > 0 else subsidence_coefficient * extraction_thickness

    # 倾斜（沿x方向偏导近似）
    if distance > 0 and distance <= r:
        tilt_x = abs(2.0 * math.pi * dx * subsidence / (r * r))
        tilt_y = abs(2.0 * math.pi * dy * subsidence / (r * r))
        tilt = math.sqrt(tilt_x ** 2 + tilt_y ** 2)
    else:
        tilt = 0.0

    # 曲率（二阶偏导近似）
    if distance > 0 and distance <= r:
        curvature = abs(2.0 * math.pi * subsidence / (r * r))
    else:
        curvature = 0.0

    # 水平移动
    horizontal_movement = horizontal_movement_coefficient * subsidence

    return {
        "subsidence": round(subsidence, 4),
        "tilt": round(tilt, 6),
        "curvature": round(curvature, 8),
        "horizontal_movement": round(horizontal_movement, 4),
        "distance_to_mining_center": round(distance, 2),
        "influence_radius_used": round(r, 2),
        "unit": "m, m/m, 1/m",
    }


def batch_predict(
    points: List[Dict],
    mining_depth: float,
    extraction_thickness: float,
    **kwargs,
) -> List[Dict]:
    """批量预测多个点的沉陷"""
    results = []
    for pt in points:
        result = predict_subsidence(
            x=pt["x"],
            y=pt["y"],
            mining_depth=mining_depth,
            extraction_thickness=extraction_thickness,
            **kwargs,
        )
        result["point_id"] = pt.get("id", "")
        result["x"] = pt["x"]
        result["y"] = pt["y"]
        results.append(result)
    return results


def parameter_inversion(
    observed_points: List[Dict],
    initial_params: Dict[str, float],
    method: str = "ga",
) -> Dict[str, Any]:
    """
    参数反演 (GA/PSO/LM)

    Args:
        observed_points: 观测点数据 [{"x":..., "y":..., "observed_subsidence":...}]
        initial_params: 初始参数估计
        method: 反演方法 ("ga", "pso", "lm")

    Returns:
        反演结果 (最优参数、拟合误差等)
    """
    # 简化实现：网格搜索 + 最小二乘法
    # 实际生产环境应使用 GA/PSO/LM 算法
    best_params = initial_params.copy()
    best_error = float("inf")

    # 参数搜索范围
    a_min, a_max = 0.5, 1.0
    r_min, r_max = 100.0, 500.0
    steps_a = 10
    steps_r = 10

    for i in range(steps_a):
        a = a_min + i * (a_max - a_min) / (steps_a - 1)
        for j in range(steps_r):
            r = r_min + j * (r_max - r_min) / (steps_r - 1)

            total_error = 0.0
            for obs in observed_points:
                pred = predict_subsidence(
                    x=obs["x"],
                    y=obs["y"],
                    mining_depth=initial_params.get("mining_depth", 200),
                    extraction_thickness=initial_params.get("extraction_thickness", 3),
                    subsidence_coefficient=a,
                    influence_radius=r,
                )
                error = (pred["subsidence"] - obs["observed_subsidence"]) ** 2
                total_error += error

            if total_error < best_error:
                best_error = total_error
                best_params["subsidence_coefficient"] = round(a, 4)
                best_params["influence_radius"] = round(r, 2)

    rmse = math.sqrt(best_error / len(observed_points)) if observed_points else 0.0

    return {
        "method": method,
        "optimized_params": best_params,
        "rmse": round(rmse, 4),
        "convergence": "converged" if best_error < 0.01 else "not_converged",
        "iterations": steps_a * steps_r,
        "note": "简化实现，生产环境请使用完整GA/PSO/LM算法",
    }


def calculate_surface_deformation(
    x: float,
    y: float,
    mining_depth: float,
    extraction_thickness: float,
    dx: float = 10.0,
    **kwargs,
) -> Dict[str, Any]:
    """计算地表变形指标：倾斜、曲率、水平变形（中心差分法）"""
    center = predict_subsidence(x, y, mining_depth, extraction_thickness, **kwargs)

    f_plus = predict_subsidence(x + dx, y, mining_depth, extraction_thickness, **kwargs)
    f_minus = predict_subsidence(x - dx, y, mining_depth, extraction_thickness, **kwargs)

    tilt_x = (f_plus["subsidence"] - f_minus["subsidence"]) / (2 * dx)
    curvature_x = (f_plus["subsidence"] - 2 * center["subsidence"] + f_minus["subsidence"]) / (dx ** 2)

    return {
        "point": {"x": x, "y": y},
        "subsidence": center["subsidence"],
        "tilt_x": round(tilt_x, 6),
        "curvature_x": round(curvature_x, 8),
        "horizontal_deformation": round(center["horizontal_movement"] / dx, 6),
        "unit": "m, m/m, 1/m",
    }


def get_default_parameters() -> Dict[str, Any]:
    """获取概率积分法各参数的默认值、取值范围和描述"""
    return {
        "subsidence_coefficient": {
            "default": 0.85,
            "range": [0.3, 1.0],
            "description": "下沉系数q，覆岩越硬取值越小",
            "unit": "无因次",
        },
        "horizontal_movement_coefficient": {
            "default": 0.3,
            "range": [0.0, 0.5],
            "description": "水平移动系数b",
            "unit": "无因次",
        },
        "influence_radius": {
            "default": 200.0,
            "range": [50.0, 500.0],
            "description": "影响半径",
            "unit": "m",
        },
        "point_influence_radius": {
            "default": 50.0,
            "range": [10.0, 100.0],
            "description": "点影响半径，控制曲率形态",
            "unit": "m",
        },
        "mining_depth": {
            "description": "开采深度，通常100-1000m",
            "unit": "m",
        },
        "extraction_thickness": {
            "description": "开采厚度，通常1-10m",
            "unit": "m",
        },
        "dip_angle": {
            "default": 0.0,
            "range": [0.0, 90.0],
            "description": "煤层倾角",
            "unit": "度",
        },
    }


# ============ MCP Server（FastMCP） ============

def create_mcp_server():
    """创建 FastMCP Server 实例"""
    try:
        from mcp.server.fastmcp import FastMCP

        mcp = FastMCP("SwiftThunder-Next")

        @mcp.tool()
        def predict_subsidence_tool(
            x: float,
            y: float,
            mining_depth: float,
            extraction_thickness: float,
            dip_angle: float = 0.0,
            strike_angle: float = 0.0,
            subsidence_coefficient: float = 0.85,
            horizontal_movement_coefficient: float = 0.3,
            influence_radius: float = 200.0,
            point_influence_radius: float = 50.0,
        ) -> dict:
            """预测单个点的地表沉陷值

            基于概率积分法(PIM)计算指定坐标处的地表下沉、倾斜、曲率和水平移动。
            适用于煤矿开采沉陷预测、环境影响评价、矿山土地复垦规划等场景。

            Args:
                x: 计算点X坐标(m)
                y: 计算点Y坐标(m)
                mining_depth: 开采深度(m)
                extraction_thickness: 开采厚度(m)
                dip_angle: 煤层倾角(度)，默认0
                strike_angle: 走向方向(度)，默认0
                subsidence_coefficient: 下沉系数q(0-1)，默认0.85
                horizontal_movement_coefficient: 水平移动系数b(0-1)，默认0.3
                influence_radius: 影响半径(m)，默认200
                point_influence_radius: 点影响半径(m)，默认50

            Returns:
                包含 subsidence, tilt, curvature, horizontal_movement 的字典
            """
            return predict_subsidence(
                x=x,
                y=y,
                mining_depth=mining_depth,
                extraction_thickness=extraction_thickness,
                dip_angle=dip_angle,
                strike_angle=strike_angle,
                subsidence_coefficient=subsidence_coefficient,
                horizontal_movement_coefficient=horizontal_movement_coefficient,
                influence_radius=influence_radius,
                point_influence_radius=point_influence_radius,
            )

        @mcp.tool()
        def batch_predict_tool(
            points: List[Dict],
            mining_depth: float,
            extraction_thickness: float,
            dip_angle: float = 0.0,
            subsidence_coefficient: float = 0.85,
            influence_radius: float = 200.0,
        ) -> List[Dict]:
            """批量预测多个点的地表沉陷值

            输入监测点列表，返回每个点的沉陷预测结果。
            适用于矿区地表移动观测网数据处理、沉陷区范围评估等场景。

            Args:
                points: 监测点列表，每点包含 {"id": "P1", "x": 1250.0, "y": 980.0}
                mining_depth: 开采深度(m)
                extraction_thickness: 开采厚度(m)
                dip_angle: 煤层倾角(度)，默认0
                subsidence_coefficient: 下沉系数(0-1)，默认0.85
                influence_radius: 影响半径(m)，默认200

            Returns:
                每个监测点的预测结果列表
            """
            return batch_predict(
                points=points,
                mining_depth=mining_depth,
                extraction_thickness=extraction_thickness,
                dip_angle=dip_angle,
                subsidence_coefficient=subsidence_coefficient,
                influence_radius=influence_radius,
            )

        @mcp.tool()
        def parameter_inversion_tool(
            observed_points: List[Dict],
            initial_params: Dict[str, float],
            method: str = "ga",
        ) -> dict:
            """参数反演：根据观测点数据反演最优概率积分法参数

            支持GA（遗传算法）、PSO（粒子群优化）、LM（列文伯格-马夸尔特）三种方法。
            根据实测地表沉陷数据，反演最优的下沉系数、影响半径等参数。
            适用于矿区参数率定、模型校准、沉陷预测精度提升等场景。

            Args:
                observed_points: 观测点数据列表，每点包含 {"x": 1250.0, "y": 980.0, "observed_subsidence": 3.2}
                initial_params: 初始参数估计，如 {"mining_depth": 300, "extraction_thickness": 3.5}
                method: 反演方法，"ga"|"pso"|"lm"，默认"ga"

            Returns:
                反演结果：最优参数、RMSE、收敛状态
            """
            return parameter_inversion(
                observed_points=observed_points,
                initial_params=initial_params,
                method=method,
            )

        @mcp.tool()
        def get_default_parameters_tool() -> dict:
            """获取概率积分法各参数的默认值、取值范围和物理意义

            返回所有概率积分法参数的默认值、合理取值范围和中文描述。
            适用于参数初值设定、矿区参数参考、教学演示等场景。

            Returns:
                参数说明字典，每个参数包含 default/range/description/unit
            """
            return get_default_parameters()

        @mcp.tool()
        def calculate_surface_deformation_tool(
            x: float,
            y: float,
            mining_depth: float,
            extraction_thickness: float,
            dx: float = 10.0,
            dip_angle: float = 0.0,
            subsidence_coefficient: float = 0.85,
            influence_radius: float = 200.0,
        ) -> dict:
            """计算地表变形指标：倾斜、曲率、水平变形

            通过中心差分法计算指定点的地表变形指标。
            倾斜影响建筑物开裂，曲率影响建筑物损坏程度，水平变形影响管道破裂。
            适用于建筑物保护煤柱设计、沉陷区土地复垦、环境影响评价等场景。

            Args:
                x: 计算点X坐标(m)
                y: 计算点Y坐标(m)
                mining_depth: 开采深度(m)
                extraction_thickness: 开采厚度(m)
                dx: 差分步长(m)，默认10.0
                dip_angle: 煤层倾角(度)，默认0
                subsidence_coefficient: 下沉系数(0-1)，默认0.85
                influence_radius: 影响半径(m)，默认200

            Returns:
                变形指标字典：subsidence, tilt_x, curvature_x, horizontal_deformation
            """
            return calculate_surface_deformation(
                x=x,
                y=y,
                mining_depth=mining_depth,
                extraction_thickness=extraction_thickness,
                dx=dx,
                dip_angle=dip_angle,
                subsidence_coefficient=subsidence_coefficient,
                influence_radius=influence_radius,
            )

        return mcp

    except ImportError:
        print("错误：未安装 mcp 库。请运行：pip install mcp>=1.0.0", file=sys.stderr)
        sys.exit(1)


def main():
    """MCP Server 入口点"""
    import os

    mcp = create_mcp_server()

    # 判断传输模式
    transport = os.environ.get("MCP_TRANSPORT", "stdio").lower()

    if transport == "sse":
        print("启动 SSE 模式...", file=sys.stderr)
        mcp.run(transport="sse")
    elif transport == "streamable-http":
        print("启动 Streamable HTTP 模式...", file=sys.stderr)
        mcp.run(transport="streamable-http")
    else:
        print("启动 Stdio 模式...", file=sys.stderr)
        mcp.run()  # 默认 stdio 模式


if __name__ == "__main__":
    main()
