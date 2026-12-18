class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = sorted(zip(position,speed), reverse = True)

        # curtime = fleet = 0

        # for dis, speed in pair:
        #     des_time = (target-dis)/speed

        #     if curtime<des_time:
        #         fleet+=1
        #         curtime = des_time
        # return fleet

        stack = []

        for des,speed in pair:
            des_time = (target-des)/speed
            stack.append(des_time)

            if len(stack)>1 and stack[-1]<=stack[-2]:
                stack.pop()
        return len(stack)