class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s=s.split()
        return len(s[len(s)-1])
    
string="Hello World"
print(Solution().lengthOfLastWord(string))

#Using built-in function to split the string into words and returning the length of the last word

#Time complexity (O(n))
#Space complexity (O(m))