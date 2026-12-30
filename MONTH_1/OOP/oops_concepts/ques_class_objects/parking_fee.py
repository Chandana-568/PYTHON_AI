class Parking:

    @staticmethod
    def calculate_fee(hours):
        return hours * 20


print(Parking.calculate_fee(5))