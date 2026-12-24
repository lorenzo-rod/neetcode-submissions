class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        
        n = len(hand)

        if n % groupSize != 0:
            return False

        counter = Counter(hand)

        for num in hand:
            start = num

            while counter[start-1]:
                start -= 1
            
            while start <= num:
                while counter[start]:

                    for number in range(start, start + groupSize):
                        if number not in counter or counter[number] == 0:
                            return False
                        counter[number] -= 1
                
                start += 1

        return True
        