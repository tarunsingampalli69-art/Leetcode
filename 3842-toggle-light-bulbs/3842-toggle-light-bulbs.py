class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        cnt = [0] * 101
        for b in bulbs:
            cnt[b] ^= 1
        return [i for i in range(1, 101) if cnt[i]]