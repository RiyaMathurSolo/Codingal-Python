print("Enter Marks Obtained in 5 Subjects:")

Maths = int(input("Maths: "))
Physics = int(input("Physics: "))
Chemistry = int(input("Chemistry: "))
Biology = int(input("Biology: "))
ComputerScience = int(input("Computer Science: "))

tot = Maths + Physics + Chemistry + Biology + ComputerScience
avg = int(tot / 5)

validRange = range(0, 101)

if avg not in validRange:
    print("Invalid Input!")

elif avg in range(91, 101):
    print("Your Grade is A+")

elif avg in range(81, 91):
    print("Your Grade is A")

elif avg in range(71, 81):
    print("Your Grade is B+")

elif avg in range(61, 71):
    print("Your Grade is B")

elif avg in range(51, 61):
    print("Your Grade is C+")

elif avg in range(41, 51):
    print("Your Grade is C")

elif avg in range(33, 41):
    print("Your Grade is D")

elif avg in range(0, 33):
    print("Your Grade is F")
