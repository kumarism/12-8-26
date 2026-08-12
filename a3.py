print("enter marks of 5 subjects")
maths = int(input("maths: "))
science = int(input("science: "))
english = int(input("english: "))
history = int(input("history: "))
geography = int(input("geography: "))

totalmarks = maths + science + english + history + geography
print("total marks =", totalmarks)

average = int(totalmarks / 5)
print("average =", average)

validrange = range(0, 101)
if average not in validrange:
    print("average marks is not in valid range")
elif average in range(91, 101):
    print("grade = A")
elif average in range(81, 91):
    print("grade = B")
elif average in range(71, 81):
    print("grade = C")
elif average in range(61, 71):
    print("grade = D")
elif average in range(51, 61):
    print("grade = E")
else:
    print("you are failed")