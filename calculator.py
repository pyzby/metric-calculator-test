import warnings
from typing import Iterable


class MetricCalculator:
    def __init__(self):
        self.results = []

    def calculate_mean(self, data):
        """计算均值（含输入验证）"""
        # 验证数据是否为空
        if not data:
            raise ValueError("计算均值时，输入数据不能为空列表")
        # 验证数据是否为数值类型（或可转换为数值）
        try:
            # 尝试将所有元素转换为浮点数（排除非数值类型）
            numeric_data = [float(x) for x in data]
        except (TypeError, ValueError):
            raise TypeError("计算均值时，输入数据必须包含可转换为数值的元素（如int/float）")
        return sum(numeric_data) / len(numeric_data)

    def calculate_accuracy(self, y_true: Iterable, y_pred: Iterable,
                           allow_none: bool = False,
                           float_eps: float = None):
        # 1. 转换为列表（固定长度，避免生成器等动态迭代问题）
        try:
            y_true = list(y_true)
            y_pred = list(y_pred)
        except TypeError as e:
            raise TypeError("y_true和y_pred必须是可迭代对象（如列表、元组）") from e

        # 2. 基础验证（长度、非空）
        if not y_true or not y_pred:
            raise ValueError("真实标签和预测标签不能为空")
        if len(y_true) != len(y_pred):
            raise ValueError(f"标签长度不匹配：y_true({len(y_true)}) vs y_pred({len(y_pred)})")

        # 3. 处理None值
        if not allow_none:
            has_none = any(t is None for t in y_true) or any(p is None for p in y_pred)
            if has_none:
                raise ValueError("标签中包含None，请设置allow_none=True允许，或清理数据")

        # 4. 单样本警告
        if len(y_true) == 1:
            warnings.warn("仅包含1个样本，准确率结果可能不具代表性", UserWarning)

        # 5. 计算正确样本数（处理浮点数精度）
        correct = 0
        for t, p in zip(y_true, y_pred):
            # 处理None（若允许）
            if t is None or p is None:
                continue  # 视为错误（或根据需求改为其他逻辑）

            # 处理浮点数比较
            if float_eps is not None and isinstance(t, (int, float)) and isinstance(p, (int, float)):
                if abs(t - p) < float_eps:
                    correct += 1
            else:
                # 非浮点数或严格相等
                if t == p:
                    correct += 1

        return correct / len(y_true)

    def add_metric(self, name, value):
        """存储指标（含输入验证）"""
        # 验证指标名称是否合法
        if not isinstance(name, str) or not name.strip():
            raise ValueError("指标名称必须是非空字符串")
        # 验证指标值是否为数值类型
        if not isinstance(value, (int, float)):
            raise TypeError("指标值必须是数值类型（int或float）")
        self.results.append((name.strip(), value))

    def get_results(self):
        return self.results
