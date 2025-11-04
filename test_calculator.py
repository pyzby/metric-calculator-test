import pytest
from calculator import MetricCalculator

def test_calculate_mean_basic():
    calculator = MetricCalculator()
    data = [1, 2, 3, 4, 5]
    result = calculator.calculate_mean(data)
    assert result == 3.0

def test_calculate_mean_empty_list():
    calculator = MetricCalculator()
    data = []
    # 应该抛出异常
    with pytest.raises(ValueError, match="数据列表不能为空"):
        calculator.calculate_mean(data)

def test_calculate_accuracy_basic():
    calculator = MetricCalculator()
    y_true = [1, 0, 1, 0]
    y_pred = [1, 0, 0, 0]
    result = calculator.calculate_accuracy(y_true, y_pred)
    assert result == 0.75

def test_calculate_accuracy_empty():
    calculator = MetricCalculator()
    y_true = []
    y_pred = []
    # 应该抛出异常
    with pytest.raises(ValueError, match="真实值和预测值列表不能为空"):
        calculator.calculate_accuracy(y_true, y_pred)

def test_calculate_accuracy_different_lengths():
    calculator = MetricCalculator()
    y_true = [1, 0, 1]
    y_pred = [1, 0]
    # 应该抛出异常
    with pytest.raises(ValueError, match="真实值和预测值列表长度必须相同"):
        calculator.calculate_accuracy(y_true, y_pred)

def test_add_metric():
    calculator = MetricCalculator()
    calculator.add_metric("test_metric", 0.85)
    results = calculator.get_results()
    assert ("test_metric", 0.85) in results

def test_calculate_mean_invalid_data():
    calculator = MetricCalculator()
    data = [1, 2, "invalid", 4]
    # 应该抛出异常
    with pytest.raises(TypeError, match="数据必须是数字类型"):
        calculator.calculate_mean(data)

def test_add_metric_invalid_name():
    calculator = MetricCalculator()
    # 应该抛出异常
    with pytest.raises(TypeError, match="指标名称必须是字符串"):
        calculator.add_metric(123, 0.85)

def test_add_metric_invalid_value():
    calculator = MetricCalculator()
    # 应该抛出异常
    with pytest.raises(TypeError, match="指标值必须是数字"):
        calculator.add_metric("test_metric", "invalid")
