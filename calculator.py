class MetricCalculator:
    def __init__(self):
        self.results = []
    
    def calculate_mean(self, data):
        # 添加输入验证
        if not data:  # 处理空列表
            raise ValueError("数据列表不能为空")
        if not all(isinstance(x, (int, float)) for x in data):
            raise TypeError("数据必须是数字类型")
        return sum(data) / len(data)
    
    def calculate_accuracy(self, y_true, y_pred):
        # 添加输入验证
        if not y_true or not y_pred:  # 处理空列表
            raise ValueError("真实值和预测值列表不能为空")
        if len(y_true) != len(y_pred):  # 检查长度是否相同
            raise ValueError("真实值和预测值列表长度必须相同")
        
        correct = sum(1 for t, p in zip(y_true, y_pred) if t == p)
        return correct / len(y_true)
    
    def add_metric(self, name, value):
        # 添加输入验证
        if not isinstance(name, str):
            raise TypeError("指标名称必须是字符串")
        if not isinstance(value, (int, float)):
            raise TypeError("指标值必须是数字")
        self.results.append((name, value))
    
    def get_results(self):
        return self.results
