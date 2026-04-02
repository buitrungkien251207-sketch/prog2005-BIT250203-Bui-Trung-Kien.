n = int(input("Nhập n: "))
for i in range(n):
    print("  " * (n - i - 1), end="")
    for j in range(i + 1):
        if j == 0 or i == n - 1 or j == i:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()