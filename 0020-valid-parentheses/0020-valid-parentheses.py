class Solution:
    def isValid(self, s: str) -> bool:
        # Store unmatched opening brackets
        stack = [] #if s = "([])"

        # Map those closing brackets with their openings
        closeToOpen = {
            ")" : "(", # ) --> return (
            "]" : "[", # ] --> return [
            "}" : "{"  # } --> return {
        }

        for c in s:
            if c in closeToOpen:
                if stack and stack[-1] == closeToOpen[c]:
                    stack.pop()

                else:
                    return False
            else:
                stack.append(c) # stack = '(', '['
        return True if not stack else False
        