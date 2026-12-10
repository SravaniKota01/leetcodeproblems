class Solution:
    def isPalindrome(self, s: str) -> bool:
        s1=s.lower()
        s2=str()
        for i in s1:
            if i.isalnum():
                s2=s2+i

        s3=s2[::-1]
        if s2==s3:
            return True
        else:
            return False
                