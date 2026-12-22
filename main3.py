total = 0
sum_squares = 0

while total != 0 or sum_squares == 0:
    n = int(input("Enter an integer: "))
    total += n
    sum_squares += n ** 2

print(sum_squares)
