"""
try
catch
else
finally
"""
try:
    x = int(input("enter numbers: "))

    result=20/x

except ZeroDivisionError:
    print("something wrong happened")

except ValueError:
    print("enter the value rightly ")
except TypeError:
    print("provide correct value")

else:
    print("result: ", result)


finally:
    print("program execution done")