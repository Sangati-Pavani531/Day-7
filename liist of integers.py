nums = [1,2,4,5]
for i in range(len(nums)-1):
    if nums[i]+1 != nums[i+1]:
        print(nums[i]+1)
        break