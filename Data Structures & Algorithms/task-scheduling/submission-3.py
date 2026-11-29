class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq_list = [0] * 26

        for c in tasks:
            freq_list[ord(c) - ord('A')] += 1
        
        freq = []
        for i in range(len(freq_list)):
            f = freq_list[i]
            if f > 0:
                char = chr(ord('A') + i)
                freq.append([-f, char])
        
        heapq.heapify(freq)
        rejoin = deque()
        time = 0

        while freq or rejoin:
            if freq:
                f = heapq.heappop(freq)
                f[0] += 1
                if f[0] < 0:
                    rejoin.append([(time+n), f])
            
            if rejoin and rejoin[0][0] == time:
                f = rejoin.popleft()[1]
                if f[0] < 0:
                    heapq.heappush(freq, f)

            time += 1
        
        return time