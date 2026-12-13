from collections import deque
class Solution:
    def isValid(self, st: str) -> bool:
        s=[]
        for i in st:
            if i == '(':
                s.append(')')
            elif i == '[':
                s.append(']')
            elif i == '{':
                s.append('}')
            else:
                if not s:
                    return False
                x=s.pop()
                if i != x:
                    return False
        return True if len(s) == 0 else False