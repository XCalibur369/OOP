class Solution:
    def rotate(self,nums:list[int],k:int)->None: #Swapping based on k value
        k=k%len(nums)
        if k != 0:
            nums[:k],nums[k:]=nums[-k:],nums[:-k]

array=[1,2,3,4,5,6]
Solution().rotate(array,2)
print(array)

#Shifting/Splicing by k positions

#Time complexity (O(n))
#Space complexity (O(n))