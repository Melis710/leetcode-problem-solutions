class Solution:
    # Frequency Map (hashmap) + Sorting solution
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

class Solution:
    # OPTIMIZED: Frequency Map (hashmap) + BUCKET SORT solution
    # time complexity: O(N)
    # space complexity: O(N)
    def frequencySort(self, s: str) -> str:
        freq_map = dict()
        for char in s:
            freq_map[char] = freq_map.get(char, 0) + 1

        max_freq = max(freq_map.values())
        bucket = [[] for _ in range(max_freq + 1)]
        for char, freq in freq_map.items():
            bucket[freq].append(char)
        
        res = []
        for freq in range(max_freq, 0, -1): 
            for char in bucket[freq]:
                res.append(char*freq)
        
        return "".join(res)