class Solution:
    # time complexity: O(N)
    # space complexity: O(1)
    def maximumLengthSubstring(self, s: str) -> int:
        counts = [0]*26  # since constrained with 26 lowercase english letters, lower constant factor than hash maps
        max_len = 0
        left = 0
        for right, char in enumerate(s):
            idx = ord(char)-ord('a')  # relative positions to index array
            counts[idx] += 1  # expand to right
            while counts[idx] > 2:  # while constraint given not satisfied
                counts[ord(s[left])-ord('a')] -= 1  # shrink from left
                left += 1
            max_len = max(max_len, right-left+1)
        return max_len
