from collections import Counter
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        counter = Counter(tasks)
        cycle = []
        for k, v in counter.items():
            heapq.heappush(cycle, (-v,k))
        
        queue = deque()
        time = 0

        while cycle or queue:
            time += 1
            if cycle:
                freq, letter = heapq.heappop(cycle)
                freq += 1
                if freq < 0:
                    queue.append([time+n, (freq, letter)])
            if queue and queue[0][0] == time:
                freq, letter = queue.popleft()[1]
                heapq.heappush(cycle, (freq, letter))
            
        return time
