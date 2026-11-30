import heapq
class Rev:
    def __init__(self, w):
        self.w = w
    def __lt__(self, other):
        return self.w > other.w

class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        counts = {}

        for w in words:
            counts[w] = counts.get(w, 0) + 1

        heap = []
        for w, f in counts.items():
            heapq.heappush(heap, (f, Rev(w)))

            if len(heap) > k:
                heapq.heappop(heap)

        result = []
        while heap:
            f, word = heapq.heappop(heap)

            result.append(word.w)

        return result[::-1]

