a, b, c = map(int, input("Enter the dimensions of the 3D array (a b c): ").split())

arr = [[[0 for k in range(c)] for j in range(b)] for i in range(a)]

print(arr)