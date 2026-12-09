class Solution:
    # Frequency Map (hashmap) solution
    # time complexity: O(N + KlogK) where K number of unique chars
    # space complexity: O(N)
    def frequencySort(self, s: str) -> str:
        freq_map = dict()
        for char in s:
            freq_map[char] = freq_map.get(char, 0) + 1

        res = []
        for char, freq in sorted(freq_map.items(), key=lambda x: x[1], reverse=True):
            res.append(char*freq)
        return "".join(res)