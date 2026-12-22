
a = list(map(int, input("Enter the list of integers: ").split()))

for i in range(len(a) - 1):
    if a[i] * a[i + 1] > 0:
        print(a[i], a[i + 1])
