class TimeConverter:

    @staticmethod
    def convert_minutes(minutes):
        return minutes * 60
print(TimeConverter.convert_minutes(5))