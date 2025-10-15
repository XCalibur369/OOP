class Solution:
    def canJump(self, nums: list[int]) -> bool:
        jump=0
        for i in range(len(nums)):
            if i>jump:
                return False
            jump=max(jump,i+nums[i])
            if jump>=len(nums)-1:
                return True
        return False
    
array=[2,3,1,1,4]
print(Solution().canJump(array))

#Uses greedy approach

#Time complexity (O(n))
#Space complexity (O(1))