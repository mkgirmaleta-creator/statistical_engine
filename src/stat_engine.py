class StatEngine:
    def mean(self, data):
        if not data:
            return None
        return sum(data) / len(data)

    def median(self, data):
        if not data:
            return None
        data = sorted(data)
        n = len(data)
        mid = n // 2

        if n % 2 == 0:
            return (data[mid - 1] + data[mid]) / 2
        else:
            return data[mid]

    def variance(self, data, sample=True):
        if not data:
            return None
        mean = self.mean(data)
        n = len(data)

        denom = (n - 1) if sample and n > 1 else n
        return sum((x - mean) ** 2 for x in data) / denom