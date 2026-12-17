class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []
        for i, pos in enumerate(position):
            cars.append([pos, speed[i]])
        cars.sort(key=lambda x: x[0])
        fleet = 0
        lowestTime = 0.0
        for car in reversed(cars):
            time = (target - car[0]) / car[1]
            if time > lowestTime:
                fleet += 1
                lowestTime = time
        return fleet



        