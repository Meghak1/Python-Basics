nums = [12,3,45,4,3,2,2,2,2,3,4,1]
freq = dict()
for i in range(1, len(nums)):
  if nums[i] in freq:
    freq[nums[i]] +=1
  else:
    freq[nums[i]]=1
print(freq)
