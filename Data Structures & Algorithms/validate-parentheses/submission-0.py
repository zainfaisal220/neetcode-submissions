
class Solution:
    def isValid(self, s: str) -> bool:
        ans = []
        for i in s:
            if i in "({[":
                ans.append(i)

            elif i in ")}]":
                if not ans:
                    return False

                top = ans[-1]

                if (i == ')' and top == '(') or (i == '}' and top == '{') or (top == '[' and i == ']'):
                    ans.pop()
                else:
                    return False

        return len(ans) == 0
