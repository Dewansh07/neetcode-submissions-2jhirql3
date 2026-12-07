class Solution:
    def isValid(self, s: str) -> bool:
        dic = {']':'[', '}':'{', ')':'('}
        stack = []

        for i in s:
            if i in dic.values():
                stack.append(i)
            elif i in dic.keys():
                if not stack or stack.pop()!= dic[i]:
                    return False
        
        return True if not stack else False
