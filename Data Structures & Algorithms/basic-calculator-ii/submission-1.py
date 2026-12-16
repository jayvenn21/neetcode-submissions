class Solution:
    def calculate(self, s: str) -> int:
        s = s.replace(' ', '')
        op = '+'
        num = 0
        st = []
        for i, c in enumerate(s):
            if c.isdigit():
                num = num * 10 + int(c)
            if not c.isdigit() or i == len(s) - 1:
                if op == '+':
                    st.append(num)
                elif op == '-':
                    st.append(-num)
                elif op == '*':
                    tmp = st.pop()
                    st.append(tmp * num)
                elif op == '/':
                    tmp = st.pop()
                    st.append(int(tmp / num))
                num = 0
                op = c
        return sum(st)


