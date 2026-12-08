p = int(input("Enter number for power series: "))
t = int(input("Enter number of terms for power series: "))

for i in range(1, t + 1):
    print(p ** i, end=" ")