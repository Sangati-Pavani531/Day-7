nums = [1,6,4,5,3]
target = 11
unique = set()
for i in nums:
    required = target-i
    if required in unique:
        print(i,required)
        break
    unique.add(i)