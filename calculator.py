class MetricCalculator:
    def __init__(self):
        self.results: List[Tuple[str, Union[float, int]]] = []
    
    def calculate_mean(self, data: Iterable) -> float:
        # 验证输入类型
        if not isinstance(data, (list, tuple)):
            raise TypeError("data must be a list or tuple")
        # 验证非空
        if len(data) == 0:
            raise ValueError("data cannot be an empty list/tuple")
        # 验证所有元素为数值类型
        for idx, elem in enumerate(data):
            if not isinstance(elem, numbers.Number):
                raise TypeError(f"Element at index {idx} ({elem}) is not a numeric type")
        # 计算均值
        return sum(data) / len(data)
    
    def calculate_accuracy(self, y_true: Iterable, y_pred: Iterable) -> float:
        # 验证输入类型
        if not isinstance(y_true, (list, tuple)) or not isinstance(y_pred, (list, tuple)):
            raise TypeError("y_true and y_pred must be lists or tuples")
        # 验证非空
        if len(y_true) == 0 or len(y_pred) == 0:
            raise ValueError("y_true and y_pred cannot be empty lists/tuples")
        # 验证长度一致
        if len(y_true) != len(y_pred):
            raise ValueError(
                f"y_true length ({len(y_true)}) does not match y_pred length ({len(y_pred)})"
            )
        # 计算准确率
        correct = sum(1 for t, p in zip(y_true, y_pred) if t == p)
        return correct / len(y_true)
    
    def add_metric(self, name: str, value: Union[float, int]) -> None:
        # 验证名称类型和非空
        if not isinstance(name, str):
            raise TypeError("Metric name must be a string")
        if name.strip() == "":
            raise ValueError("Metric name cannot be an empty string")
        # 验证值类型（排除布尔值，因bool是int子类）
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError("Metric value must be an int or float (not boolean)")
        # 添加结果
        self.results.append((name.strip(), value))
    
    def get_results(self) -> List[Tuple[str, Union[float, int]]]:
        """返回所有指标结果（深拷贝避免外部修改）"""
        return [tuple(item) for item in self.results]
