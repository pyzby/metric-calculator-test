class MetricCalculator:
    def __init__(self):
        self.results = []
    
    def calculate_mean(self, data):
        if not data:
            return 0
        return sum(data) / len(data)
    
    def calculate_accuracy(self, y_true, y_pred):
        if not y_true:
            return 0
        if len(y_true) != len(y_pred):
            raise ValueError("y_true and y_pred must have the same length")
        correct = sum(1 for t, p in zip(y_true, y_pred) if t == p)
        return correct / len(y_true)
    
    def add_metric(self, name, value):
        if not isinstance(name, str):
            raise TypeError("Metric name must be a string")
        self.results.append((name, value))
    
    def get_results(self):
        return self.results
