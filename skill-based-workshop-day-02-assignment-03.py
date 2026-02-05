nums = list(map(int, input("Enter the IDs separated by space: ").split()))

n = len(nums)

for i in range(n):
    while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
        correct_index = nums[i] - 1
        nums[i], nums[correct_index] = nums[correct_index], nums[i]

ans = n + 1
for i in range(n):
    if nums[i] != i + 1:
        ans = i + 1
        break

print(ans)
