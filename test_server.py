"""SwiftThunder-Next MCP Server 测试"""

import sys
import math
import json
from pathlib import Path

# 添加 src 到路径
sys.path.insert(0, str(Path(__file__).parent / "src"))

from swiftthunder_mcp.server import (
    predict_subsidence,
    batch_predict,
    parameter_inversion,
    calculate_surface_deformation,
    get_default_parameters,
)


def test_predict_subsidence():
    """测试单个点沉陷预测"""
    result = predict_subsidence(
        x=1250.0,
        y=980.0,
        mining_depth=350.0,
        extraction_thickness=4.5,
        subsidence_coefficient=0.82,
        influence_radius=220.0,
    )
    assert "subsidence" in result
    assert "tilt" in result
    assert "curvature" in result
    print(f"✅ test_predict_subsidence passed: subsidence={result['subsidence']}")
    return result


def test_batch_predict():
    """测试批量预测"""
    points = [
        {"id": "P1", "x": 100.0, "y": 100.0},
        {"id": "P2", "x": 200.0, "y": 200.0},
        {"id": "P3", "x": 300.0, "y": 300.0},
    ]
    results = batch_predict(
        points=points,
        mining_depth=300.0,
        extraction_thickness=3.5,
    )
    assert len(results) == 3
    print(f"✅ test_batch_predict passed: {len(results)} points")
    return results


def test_parameter_inversion():
    """测试参数反演"""
    observed = [
        {"x": 100.0, "y": 100.0, "observed_subsidence": 2.5},
        {"x": 200.0, "y": 150.0, "observed_subsidence": 3.1},
        {"x": 300.0, "y": 200.0, "observed_subsidence": 1.8},
    ]
    result = parameter_inversion(
        observed_points=observed,
        initial_params={"mining_depth": 300.0, "extraction_thickness": 3.5},
        method="ga",
    )
    assert "optimized_params" in result
    assert "rmse" in result
    print(f"✅ test_parameter_inversion passed: rmse={result['rmse']}")
    return result


def test_surface_deformation():
    """测试地表变形计算"""
    result = calculate_surface_deformation(
        x=1250.0,
        y=980.0,
        mining_depth=350.0,
        extraction_thickness=4.5,
        dx=10.0,
    )
    assert "tilt_x" in result
    assert "curvature_x" in result
    print(f"✅ test_surface_deformation passed: tilt_x={result['tilt_x']}")
    return result


def test_get_default_parameters():
    """测试获取默认参数"""
    result = get_default_parameters()
    assert "subsidence_coefficient" in result
    assert "influence_radius" in result
    print(f"✅ test_get_default_parameters passed: {len(result)} params")
    return result


if __name__ == "__main__":
    print("=" * 60)
    print("SwiftThunder-Next MCP Server - 单元测试")
    print("=" * 60)
    
    results = []
    
    try:
        r1 = test_predict_subsidence()
        results.append(("predict_subsidence", True, r1))
    except Exception as e:
        results.append(("predict_subsidence", False, str(e)))
        print(f"❌ test_predict_subsidence failed: {e}")
    
    try:
        r2 = test_batch_predict()
        results.append(("batch_predict", True, r2))
    except Exception as e:
        results.append(("batch_predict", False, str(e)))
        print(f"❌ test_batch_predict failed: {e}")
    
    try:
        r3 = test_parameter_inversion()
        results.append(("parameter_inversion", True, r3))
    except Exception as e:
        results.append(("parameter_inversion", False, str(e)))
        print(f"❌ test_parameter_inversion failed: {e}")
    
    try:
        r4 = test_surface_deformation()
        results.append(("surface_deformation", True, r4))
    except Exception as e:
        results.append(("surface_deformation", False, str(e)))
        print(f"❌ test_surface_deformation failed: {e}")
    
    try:
        r5 = test_get_default_parameters()
        results.append(("get_default_parameters", True, r5))
    except Exception as e:
        results.append(("get_default_parameters", False, str(e)))
        print(f"❌ test_get_default_parameters failed: {e}")
    
    print("\n" + "=" * 60)
    print("测试结果汇总")
    print("=" * 60)
    
    passed = sum(1 for _, ok, _ in results if ok)
    total = len(results)
    
    for name, ok, data in results:
        status = "✅" if ok else "❌"
        print(f"  {status} {name}")
    
    print(f"\n总计: {passed}/{total} 通过")
    
    if passed == total:
        print("\n🎉 所有测试通过！")
    else:
        print(f"\n⚠️  有 {total - passed} 个测试失败")
    
    sys.exit(0 if passed == total else 1)
