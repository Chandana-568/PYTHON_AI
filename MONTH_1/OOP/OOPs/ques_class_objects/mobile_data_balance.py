class DataPack:
    def __init__(self, total_data , used_data):
        self.total_data=total_data
        self.used_data = used_data

    def data_remained(self):
        remaining = self.total_data - self.used_data
        return remaining
obj1 = DataPack(5, 2)

print(obj1.data_remained())
        