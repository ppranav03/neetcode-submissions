class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        
        found = {0: -1}
        total = 0
        mx_len = 0
        for i, num in enumerate(nums):
            if num == 0:
                total -= 1
            else:
                total += 1
            
            if total not in found:
                found[total] = i
            else:
                mx_len = max(mx_len, i - found[total])
                # print(mx_len)
        
        return mx_len