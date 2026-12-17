class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # num : # appearances
        counts = {}
        for num in nums:
            if num in counts:
                counts[num] += 1
            else:
                counts[num] = 1
        
        # learn this notation; shortcut to order keys by their values
        # default is least to greatest # of appearances, so reverse
        mostFrequent = sorted(counts.items(), key=lambda pair: pair[1], reverse=True)
        return [key for key, val in mostFrequent][0:k]
