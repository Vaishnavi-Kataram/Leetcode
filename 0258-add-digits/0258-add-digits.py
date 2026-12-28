class Solution:
    def addDigits(self, num: int) -> int:
        def helper(num):
            if num==0:
                return 0

            return num%10 + helper(num//10)
        if(num<10):
            return num

        return self.addDigits(helper(num))
        