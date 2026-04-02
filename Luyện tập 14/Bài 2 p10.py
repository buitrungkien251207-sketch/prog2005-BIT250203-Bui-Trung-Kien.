n = int(input("Nhập n: "))
for i in range(n):
    print(" " * i, end="")
    for j in range(2 * (n - i) - 1):
        if j == 0 or j == 2 * (n - i) - 2 or i == 0:
            print("*", end="")
        else:
            print(" ", end="")
    print()