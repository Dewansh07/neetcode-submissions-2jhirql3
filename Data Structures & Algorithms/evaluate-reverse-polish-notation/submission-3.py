class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        def eval_opr(a,b,i):
            if i == '+':
                return a+b
            elif i == '-':
                return a-b
            elif i == '*':
                return (a*b)
            elif i == '/':
                return (int(a/b))
        
        stack = []
        for i in tokens:
            if i in '+-*/':
                b,a = stack.pop(), stack.pop()
                res = eval_opr(a,b,i)
                stack.append(res)
            else:
                stack.append(int(i))
        return stack[0]