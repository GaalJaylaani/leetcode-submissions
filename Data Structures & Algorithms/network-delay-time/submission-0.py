from heapq import heappop, heappush
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        for u, v, weight in times:
            graph[u].append((v, weight))
        dist = [float('inf')] * (n + 1)
        dist[k] = 0
        heap = [(0, k)]

        while heap:
            distance, node = heappop(heap)
            if distance != dist[node]:
                continue
            for nei, weight in graph[node]:
                candidate = distance + weight
                if candidate < dist[nei]:
                    dist[nei] = candidate
                    heappush(heap, (candidate, nei))
        late = max(dist[1:])
        return -1 if late == float("inf") else late 