class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        if len(position) == 1:
            return 1
        
        cars = [(position[i], speed[i]) for i in range(len(position))]
        cars.sort()
        cars_ = [cars[0]]
        for i in range(1, len(cars)):
            if cars[i][0] == cars_[-1][0]:
                continue
            else:
                cars_.append(cars[i])
        times = [(target-pos) / speed for pos, speed in cars_]
        stack = [times[-1]]

        for i in range(len(position)-2, -1, -1):
            if times[i] <= stack[-1]:
                continue
            else:
                stack.append(times[i])
        
        return len(stack)
