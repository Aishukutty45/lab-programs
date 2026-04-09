def int_sqrt(n):
    low = 0
    high = n

    while low <= high:
        mid = (low + high) // 2

        if mid * mid == n:
            return mid
        elif mid * mid < n:
            low = mid + 1
        else:
            high = mid - 1

    return high

# Input
num = int(input("Enter a number: "))

# Output
print("Integer square root =", int_sqrt(num))