class InvalidAgeError(Exception):

    pass


def check_age(age):
    if age < 18:
        raise InvalidAgeError("age must be 10 and above")
    print("access granted")
try:
    check_age(0)
except InvalidAgeError as e:
    print("custom error found")