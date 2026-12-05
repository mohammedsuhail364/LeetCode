class Solution:
    def resultingString(self, s: str) -> str:
        # main thing is stack
        stack=[] # just add the ord(i)-ord('a')
        for i in s:
            cur=ord(i)-ord('a')
            if stack and ((stack[-1]+1==cur or stack[-1]-1==cur) or (stack[-1]==25 and cur==0) or (stack[-1]==0 and cur==25)):
                stack.pop()
            else:
                stack.append(cur)
        res=[]
        for i in stack:
            res.append(chr(i+ord('a')))
        return ''.join(res)