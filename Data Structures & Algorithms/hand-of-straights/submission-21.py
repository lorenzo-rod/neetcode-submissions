class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        
        n = len(hand)

        if n % groupSize != 0:
            return False
        
        hand.sort()
        counter = Counter(hand)

        for num in hand:
            if counter[num]:
                for number in range(num, num + groupSize):
                    if number not in counter or counter[number] == 0:
                        return False
                    counter[number] -= 1
        
        return True
