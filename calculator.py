class MetricCalculator:
    def __init__(self):
        self.results = []
    
    def calculate_mean(self, data):
        # 检查数据是否为列表或元组
        if not isinstance(data, (list)):
            raise ValueError("Data must be a list")
        # 输入为空
        if len(data) == 0:
            raise ValueError("Data cannot be empty")
        return sum(data) / len(data)
    
    def calculate_accuracy(self, y_true, y_pred):
        # 输入验证
        if not isinstance(y_true, (list)) or not isinstance(y_pred, (list)):
            raise ValueError("Inputs must be lists")
        if len(y_true)==0 or len(y_pred)==0:
            raise ValueError("Inputs cannot be empty")
        if len(y_true) != len(y_pred):
            raise ValueError("Inputs must have the same length")
        correct = sum(1 for t, p in zip(y_true, y_pred) if t == p)
        return correct / len(y_true)
    
    def add_metric(self, name, value):
        if not isinstance(name, str):
            raise ValueError("Name must be a string")
        if not isinstance(value, (int, float)):
            raise ValueError("Value must be a number")
        self.results.append((name, value))
    
    def get_results(self):
        return self.results
