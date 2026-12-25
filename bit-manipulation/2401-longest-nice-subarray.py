class Solution:
    # dynamic sliding window
    # 1s need to be in different positions
    # (p | q | t | z ...) & w <=> (p & w) | (q & w) | (t & w) | (z & w) ... 
    # there exist no pair yielding non-zero result
    # time complexity: O(N)
    # space complexity: O(1)
    def longestNiceSubarray(self, nums: list[int]) -> int:
        unique_bits = nums[0]
        left = 0
        longest = 1
        for right in range(1, len(nums)):
            while unique_bits & nums[right] != 0:  # shrink
                unique_bits ^= nums[left]
                left += 1
            unique_bits |= nums[right]  # expand
            longest = max(longest, right - left + 1)
        return longest
            