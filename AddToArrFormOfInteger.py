class Solution(object):
    def addToArrayForm(self, num, k):
       
       st = "".join(map(str, num))
       n = int(st)

       n = n + k

       newLst = map(int, str(n))  
       return newLst
