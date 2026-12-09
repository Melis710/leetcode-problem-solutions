import heapq 
class Solution:
    ## MIN HEAP solution
    # time complexity: O(N)
    # space complexity: O(1)
    def maxProduct(self, nums: list[int]) -> int:
        heap = []  # min heap

        for num in nums:
            heapq.heappush(heap, num)
            if len(heap) > 2:
                heapq.heappop(heap)
            ## or with one sift
            #if len(heap) < 2:
            #    heapq.heappush(heap, num)
            #else:
            #    heapq.heappushpop(heap, num)
                # docs: "Push item on the heap, then pop and return the smallest item from the heap. The combined action runs more efficiently than heappush() followed by a separate call to heappop()."


        return (heap[0] - 1)*(heap[1] - 1)

class Solution:
    ## Running Prefix Pattern: Converting to LeetCode 121: Best Time to Buy and Sell Stock Problem
    # time complexity: O(N)
    # space complexity: O(1)
    def maxProduct(self, nums: list[int]) -> int:
        num1 = nums[0]
        product = 0
        for i in range(1, len(nums)):
            product = max(product, (num1 - 1)*(nums[i] - 1))
            if nums[i] > num1:
                num1 = nums[i]
        return product

class Solution:
    ## Sorting
    # time complexity: O(NlogN)
    # space complexity: O(1)
    
    # disadvantage: mutates the input array
    def maxProduct(self, nums: list[int]) -> int:
        nums.sort()
        return (nums[-1] - 1)*(nums[-2] - 1)

class Solution:
    ## Two Pass, Pythonic way
    # time complexity: O(N)
    # space complexity: O(1)
    def maxProduct(self, nums: list[int]) -> int:
        max_idx = max(range(len(nums)), key=nums.__getitem__)
        second = max(num for i, num in enumerate(nums) if i != max_idx)
        return (nums[max_idx] - 1) * (second - 1)

class Solution:
    ## Floyd's Algorithm: Heapify
    # time complexity: O(N)
    # space complexity: O(N)
    # useful to know when k is large and you want O(N + klogN) instead of O(Nlogk)
    def maxProduct(self, nums: list[int]) -> int:
        negation = [-num for num in nums]
        heapq.heapify(negation)
        num1 = -heapq.heappop(negation)
        num2 = -heapq.heappop(negation)
        return (num1 - 1)*(num2 - 1)

class Solution:
    ## Two Variable Single Pass
    # time complexity: O(N)
    # space complexity: O(1)
    def maxProduct(self, nums: list[int]) -> int:
        first = second = 0
        for num in nums:
            if num >= first:
                second = first
                first = num
            elif num > second:
                second = num
        return (first - 1)*(second - 1)
