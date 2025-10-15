class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        start=0
        longstr=''
        for start in range (0, len(s)):
            tempstr=''
            for i in range (start,len(s)):
                if s[i] in tempstr:
                    break
                else:
                    tempstr=tempstr+s[i]
            if len(tempstr)>len(longstr):
                longstr=tempstr
        return len(longstr)
    
string="abcabcbb"
print(Solution().lengthOfLongestSubstring(string))

#Using Brute Force approach

#Time complexity (O(n^2))
#Space complexity (O(n))