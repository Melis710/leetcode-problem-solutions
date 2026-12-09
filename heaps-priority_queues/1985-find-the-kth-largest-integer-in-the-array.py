import heapq
class Solution:
    # Min Heap solution: a MIN HEAP of size k ends in the k largest elements whose minimum (k-th) is at the top
    # time complexity: O(Nlogk)
    # space complexity: O(k)
    def kthLargestNumber(self, nums: list[str], k: int) -> str:
        heap = []  # min heap
        
        for num_str in nums:
            if len(heap) < k:
                heapq.heappush(heap, int(num_str))
            else:
                heapq.heappushpop(heap, int(num_str))

        return str(heap[0])

class Solution:
    # The problem constraints allow strings up to 100 digits long.

    # In Python: int(num_str) works out of the box because Python has arbitrary-precision integers.
    # In Java / C++ (or if an interviewer bans BigInt): int and long will overflow. Since the strings have no leading zeros, you can compare them directly without ever converting to integers using the tuple (len(s), s) — a longer string is always a larger number, and equal-length strings compare lexicographically in exact numerical order:
    def kthLargestNumber(self, nums: list[str], k: int) -> str:
        heap = []  # min heap
        
        for num_str in nums:
            if len(heap) < k:
                heapq.heappush(heap, (len(num_str), num_str))
            else:
                heapq.heappushpop(heap, (len(num_str), num_str))

        return heap[0][1]