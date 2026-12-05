class Solution:
    def resultingString(self, s: str) -> str:
        st=[]

        for i in s:
            if len(st)>0:
                k=abs(ord(st[-1])-ord(i))
                if k==1 or (26-k)==1:
                    st.pop()
                else:
                    st.append(i)
            else:
                st.append(i)
        return "".join(map(str,st))