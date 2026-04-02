n = int(input("Nhập n: "))

for i in range(n):
    for j in range(n - i):
        if j == 0 or i == 0 or j == n - i - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()