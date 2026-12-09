class Solution:
    # visited set + DFS 
    # time complexity: O(N^2)
    # space complexity: O(N)
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        num_components = 0
        n = len(isConnected)
        visited = set()

        def dfs(i):  # explore a component from node i
            visited.add(i)  # add node i to visited set      
            for j in range(n):
                if isConnected[i][j] and j not in visited:
                    dfs(j)
        
        for i in range(n):
            if i not in visited:
                dfs(i)  # explore from node i 
                num_components += 1  # after dfs explored a component, increment number of components 
                
        return num_components

class Solution:
    # MICRO OPTIMIZATION: visited array + DFS
    # since there are n nodes in the graph, array of size n is better than hashing overhead with set
    # time complexity: O(N^2)
    # space complexity: O(N)
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        num_components = 0
        n = len(isConnected)
        visited = [False]*n

        def dfs(i):  # explore a component from node i
            visited[i] = True # add node i to visited set      
            for j in range(n):
                if isConnected[i][j] and not visited[j]:
                    dfs(j)
        
        for i in range(n):
            if not visited[i]:
                dfs(i)  # explore from node i 
                num_components += 1  # after dfs explored a component, increment number of components 
                
        return num_components
