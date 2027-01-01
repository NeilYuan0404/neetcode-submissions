class Solution:
    def help(self, s1, s2):
        if s1 == "{" and s2 == "}":
            return True
        elif s1 == "[" and s2 == "]":
            return True
        elif s1 == "(" and s2 == ")":
            return True
        return False

    def isValid(self, s: str) -> bool:
        st = []
        for elem in s:
            if elem in ("{", "[", "("):
                st.append(elem)
            else:
                if not st or not self.help(st.pop(), elem):
                    return False

        return len(st) == 0