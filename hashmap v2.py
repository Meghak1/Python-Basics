nums = [12,3,45,4,3,2,2,2,2,3,4,1]
freq = dict()
for i in range(1, len(nums)):
  freq[nums[i]]=freq.get(nums[i],0)+1

print(freq)
