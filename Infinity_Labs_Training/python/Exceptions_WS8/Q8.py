try:
    a = 1 / 0
except Exception:
    print("Some exception happend.")
except ZeroDivisionError:
    print("Caught division by 0.")
except:
    print("This is default, and has to be last.")