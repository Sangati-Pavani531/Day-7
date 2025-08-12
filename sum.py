nums = [1,6,4,5,3]
target = 11
res = "-1"
flag = False
for i in range(len(nums)-1):
    for j in range(i+1,len(nums)):
        if nums[i]+nums[j] == target:
            print(nums[i],nums[j])
            break
print(res)