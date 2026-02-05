nums = list(map(int, input("Enter 3 positive integers: ").split()))

a = bin(nums[0])[2:]
b = bin(nums[1])[2:]
c = bin(nums[2])[2:]

max_value = 0

orders = [
    a + b + c,
    a + c + b,
    b + a + c,
    b + c + a,
    c + a + b,
    c + b + a
]

for binary in orders:
    max_value = max(max_value, int(binary, 2))

print(max_value)
