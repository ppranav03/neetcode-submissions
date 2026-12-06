class Solution:
    def leastBricks(self, wall: List[List[int]]) -> int:
        counts = {}
        max_count = 0
        for row in wall:
            pfx_sum = 0
            for i, wth in enumerate(row):
                if i == len(row) - 1:
                    continue
                pfx_sum += wth
                if pfx_sum in counts:
                    counts[pfx_sum] += 1
                else:
                    counts[pfx_sum] = 1
        # print(counts)
        for p, count in counts.items():
            max_count = max(max_count, count)
        
        return len(wall) - max_count


        