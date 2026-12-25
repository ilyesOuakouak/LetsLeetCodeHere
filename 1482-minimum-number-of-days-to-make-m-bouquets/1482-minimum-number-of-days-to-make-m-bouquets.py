class Solution:
    def minDays(self, bloom_day: list[int], m: int, k: int) -> int:
        def helper(day):
            counter_k = 0
            counter_m = 0
            
            for d in bloom_day:
                
                if d <= day:
                    counter_k += 1
                    if counter_k == k:
                        counter_m += 1
                        counter_k = 0
                else:
                    counter_k = 0
                
            return counter_m >= m
        
        low = min(bloom_day)
        high = max(bloom_day)
        
        if m * k > len(bloom_day):
            return -1

        while low < high:
            mid = (low + high) // 2
            
            if helper(mid):
                high = mid
            else:
                low = mid + 1
            
        return low    
    