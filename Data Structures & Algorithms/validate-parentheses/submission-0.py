class Solution:
    def isValid(self, s: str) -> bool:
        st = []
        for i in s:
            if i == '(' or i == '{' or i == '[':
                st.append(i)
            elif i == ')' or i == '}' or i == ']':
                if len(st) == 0:
                    return False

                res = st[-1]

                if (i == ')' and res == '(') or \
                   (i == '}' and res == '{') or \
                   (i == ']' and res == '['):
                    st.pop()
                else: 
                    return False
        return len(st) == 0
        

        
                        
        