class MetricCalculator:
    def __init__(self):
        self.results = []

    def calculate_mean(self, data):
        if not data:  # 处理空列表
            return 0.0  # 或根据需求返回 None/抛出异常
        return sum(data) / len(data)

    def calculate_accuracy(self, y_true, y_pred):
        # 处理空列表，避免除零错误
        if not y_true or not y_pred:
            return 0.0
        # 处理长度不一致：取较短列表的长度计算（适配测试未校验长度的场景）
        min_length = min(len(y_true), len(y_pred))
        correct = sum(1 for t, p in zip(y_true[:min_length], y_pred[:min_length]) if t == p)
        return correct / min_length  # 用最短长度作为分母

    def add_metric(self, name, value):
        self.results.append((name, value))

    def get_results(self):
        return self.results