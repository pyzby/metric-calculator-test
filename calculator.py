class MetricCalculator:
    def __init__(self):
        self.results = []

    def calculate_mean(self, data):
        if not data:  # 处理空列表，避免除零错误
            return 0.0
        return sum(data) / len(data)

    def calculate_accuracy(self, y_true, y_pred):
        if len(y_true) != len(y_pred):  # 检查列表长度是否匹配
            raise ValueError("y_true and y_pred must have the same length")
        if not y_true:  # 处理空列表情况
            return 0.0
        correct = sum(1 for t, p in zip(y_true, y_pred) if t == p)
        return correct / len(y_true)

    def add_metric(self, name, value):
        self.results.append((name, value))

    def get_results(self):
        return self.results
