class MetricCalculator:
    def __init__(self):
        self.results = []
    
    def calculate_mean(self, data):
        if len(data) == 0:
            return 0
        return sum(data) / len(data)
    
    def calculate_accuracy(self, y_true, y_pred):
        if y_true or y_pred:
            correct = sum(1 for t, p in zip(y_true, y_pred) if t == p)
            return correct / len(y_true)
        return 0
    
    def add_metric(self, name, value):
        self.results.append((name, value))
    
    def get_results(self):
        return self.results
