class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        if len(temperatures) == 1:
            return [0]
        
        result = [0] * len(temperatures)
        stack = [(temperatures[-1], len(temperatures)-1)]

        for i in range(len(temperatures)-2, -1, -1):
            if stack[-1][0] <= temperatures[i]:
                while stack and stack[-1][0] <= temperatures[i]:
                    stack.pop()
                if stack and stack[-1][0] > temperatures[i]:
                    result[i] = stack[-1][1] - i
                stack.append((temperatures[i], i))
            else:
                result[i] = stack[-1][1] - i 
                stack.append((temperatures[i], i))
            
        
        return result

