class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        '''
        given cars with their pos and speed in no order, 1 lane highway
        have to do math with target, pos and speed. rate of change as well
        store # of hours before reach target dest, if that # is seen then reduce 1 from car fleet size
        '''
        car_fleets = len(position)
        seen = set()
        
        for p, s in zip(position, speed):
            turns = ( target - p ) / s
            if turns in seen:
                car_fleets -= 1
            else:
                seen.add(turns)

        return car_fleets