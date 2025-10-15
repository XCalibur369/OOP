class Solution:
    def removeDuplicates(self, nums: list[int])->int:
        i = 1

        for j in range(1,len(nums)):
            if nums[j]!=nums[i-1]:
                nums[i]=nums[j]
                i+=1
        
        return i
    
array=[1,1,2,2,3,4,4]
length=Solution().removeDuplicates(array)

#Using two pointers to remove duplicates
    
#Time complexity (O(n))
#Space complexity (O(1))

