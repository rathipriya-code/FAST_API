def twosums(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        balance = target - num
        if balance in seen:
            return [seen[balance], i]
        seen[num] = i
print(twosums([2, 7, 11, 1], 12))