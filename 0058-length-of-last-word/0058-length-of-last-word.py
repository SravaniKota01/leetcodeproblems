class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        words=s.split()
        ans=list(words[-1])
        return len(ans)
        