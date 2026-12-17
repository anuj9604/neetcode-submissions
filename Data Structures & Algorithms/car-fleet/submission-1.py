class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        sp_arr = [(i,j) for i, j in zip(position, speed)]
        sp_arr.sort(key = lambda x: x[0], reverse = True)
        timey = 0.0
        car_fleet = 0
        for i,j in sp_arr:
            if timey < ((target - i)/j):
                car_fleet += 1
                timey = ((target - i)/j)
            else:
                pass
        return car_fleet