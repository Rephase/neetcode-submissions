class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # negate values so min-heap acts as a max-heap
        # REMEMBER LIST COMPREHENSIONS!!
        heap = [-s for s in stones]
        heapq.heapify(heap)

        # simulate stone smashing until one/zero left
        while len(heap) > 1:
            # grab two heaviest stones, negate them back
            # remove both stones regardless

            h1 = heap[0] * -1
            heapq.heappop(heap)

            # pop before getting 2nd largest since children aren't sorted

            h2 = heap[0] * -1
            heapq.heappop(heap)

            # if h2 was smaller than h1, add stone with h1-h2 weight back 
            if h2 < h1:
                heapq.heappush(heap, (h1-h2) * -1)
        
        # return final stones (negated again)
        if not heap:
            return 0
        else:
            return heap[0] * -1
