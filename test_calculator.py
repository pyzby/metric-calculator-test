import pytest
from calculator import MetricCalculator
from typing import Iterable

def test_calculate_mean_basic():
    calculator = MetricCalculator()
    data = [1, 2, 3, 4, 5]
    result = calculator.calculate_mean(data)
    assert result == 3.0

def test_calculate_mean_empty_list():
    """测试空列表输入时的均值计算（应抛出 ValueError）"""
    calculator = MetricCalculator()
    data = []
    with pytest.raises(ValueError) as excinfo:
        calculator.calculate_mean(data)
    assert "数据不能为空" in str(excinfo.value)  # 匹配具体错误信息

def test_calculate_mean_non_numeric():
    """测试非数值类型输入（应抛出 TypeError）"""
    calculator = MetricCalculator()
    data = [1, "2", 3]  # 包含字符串
    with pytest.raises(TypeError) as excinfo:
        calculator.calculate_mean(data)
    assert "可转换为数值的元素" in str(excinfo.value)

def test_calculate_accuracy_basic():
    calculator = MetricCalculator()
    y_true = [1, 0, 1, 0]
    y_pred = [1, 0, 0, 0]
    result = calculator.calculate_accuracy(y_true, y_pred)
    assert result == 0.75

def test_calculate_accuracy_empty():
    """测试空标签输入（应抛出 ValueError）"""
    calculator = MetricCalculator()
    y_true = []
    y_pred = []
    with pytest.raises(ValueError) as excinfo:
        calculator.calculate_accuracy(y_true, y_pred)
    assert "标签不能为空" in str(excinfo.value)

def test_calculate_accuracy_different_lengths():
    """测试标签长度不匹配（应抛出 ValueError）"""
    calculator = MetricCalculator()
    y_true = [1, 0, 1]
    y_pred = [1, 0]
    with pytest.raises(ValueError) as excinfo:
        calculator.calculate_accuracy(y_true, y_pred)
    assert "长度不匹配" in str(excinfo.value)

def test_calculate_accuracy_non_comparable():
    """测试不可比较的标签（如列表，应抛出 TypeError）"""
    calculator = MetricCalculator()
    y_true = [[1], [2]]
    y_pred = [1, 2]
    with pytest.raises(TypeError) as excinfo:
        calculator.calculate_accuracy(y_true, y_pred)
    assert "无法比较" in str(excinfo.value)

def test_calculate_accuracy_with_none():
    """测试包含 None 的标签（默认不允许，应抛出 ValueError）"""
    calculator = MetricCalculator()
    y_true = [1, None, 3]
    y_pred = [1, 2, 3]
    with pytest.raises(ValueError) as excinfo:
        calculator.calculate_accuracy(y_true, y_pred)
    assert "包含None" in str(excinfo.value)

def test_calculate_accuracy_allow_none():
    """测试允许 None 时的准确率计算（跳过 None 样本）"""
    calculator = MetricCalculator()
    y_true = [1, None, 3]
    y_pred = [1, 2, 3]
    result = calculator.calculate_accuracy(y_true, y_pred, allow_none=True)
    assert result == 2/3  # 有效样本为2个（第1和第3个）

def test_calculate_accuracy_float_eps():
    """测试浮点数标签的精度处理"""
    calculator = MetricCalculator()
    y_true = [0.1 + 0.2, 1.0]
    y_pred = [0.3, 1.0]
    # 不设置精度时，0.3000000004 与 0.3 不相等，准确率为 0.5
    assert calculator.calculate_accuracy(y_true, y_pred) == 0.5
    # 设置精度后，视为匹配，准确率为 1.0
    assert calculator.calculate_accuracy(y_true, y_pred, float_eps=0.001) == 1.0

def test_add_metric_valid():
    calculator = MetricCalculator()
    calculator.add_metric("test_metric", 0.85)
    results = calculator.get_results()
    assert ("test_metric", 0.85) in results

def test_add_metric_invalid_name():
    """测试无效指标名称（空字符串，应抛出 ValueError）"""
    calculator = MetricCalculator()
    with pytest.raises(ValueError) as excinfo:
        calculator.add_metric("", 0.85)
    assert "指标名称必须是非空字符串" in str(excinfo.value)

def test_add_metric_invalid_value():
    """测试无效指标值（非数值类型，应抛出 TypeError）"""
    calculator = MetricCalculator()
    with pytest.raises(TypeError) as excinfo:
        calculator.add_metric("test", "high")  # 字符串值
    assert "指标值必须是数值类型" in str(excinfo.value)