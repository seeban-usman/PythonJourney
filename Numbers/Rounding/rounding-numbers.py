import math

price = 45.3453626
print("Round() Function : ", round(price)) # Doesn't require math lib
print("Round() Function[2 Decimal] : ",round(price, 2))
print("Round() Function[1 Decimal] : ",round(price, 1))
print("Floor() Function : ", math.floor(price))
print("Ceil() Function : ", math.ceil(price))
print("Trunc() Function : ", math.trunc(price)) # It just removes the decimal point and the next values.
print("Int() Function : ", int(price)) # Same Use as Trunc()