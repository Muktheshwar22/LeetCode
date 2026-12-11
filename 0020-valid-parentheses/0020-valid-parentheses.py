class Solution:

    def isValid(self, s: str) -> bool:
        st = []
        for i in range(len(s)):
            if st:
                last = st[-1]
                # 🔹 directly checking pair here (no separate function)
                if (last == "(" and s[i] == ")") or \
                   (last == "{" and s[i] == "}") or \
                   (last == "[" and s[i] == "]"):
                    st.pop()
                    continue
            # 🔹 push current character
            st.append(s[i])
        # 🔹 if stack empty → valid
        return not st
