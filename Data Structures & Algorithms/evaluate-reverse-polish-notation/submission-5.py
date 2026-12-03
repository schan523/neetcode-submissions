class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = ["+", "-", "*", "/"]

        if len(tokens) == 1:
            return int(tokens[0])

        def compute(ind):
            a = ind-1
            if tokens[a] in operators:
                x, b = compute(a)
            else:
                x = tokens[a]
                b = ind-2
            if tokens[b] in operators:
                y, next_idx = compute(b)
            else:
                y = tokens[b]
                next_idx = b-1

            match tokens[ind]:
                case "+":
                    return int(x) + int(y), next_idx
                case "-":
                    return int(y) - int(x), next_idx
                case "*":
                    return int(x) * int(y), next_idx
                case "/":
                    return int(int(y) / int(x)), next_idx
        
        res, _ = compute(len(tokens)-1)
        return res
