class Solution(object):
    def rearrangeBarcodes(self, barcodes):
        """
        :type barcodes: List[int]
        :rtype: List[int]
        """
        import heapq
        freq = defaultdict(int)
        for i in barcodes:
            freq[i] += 1
        update = []
        heap = []
        for val in freq:
            heapq.heappush(heap, [-freq[val], val])
        while heap:
            if not update or update[-1] != heap[0][1]:
                negFreq, val = heapq.heappop(heap)
                update.append(val)
                if negFreq != -1:
                    heapq.heappush(heap, [negFreq + 1, val])
            else:
                negFreq1, val1 = heapq.heappop(heap)
                negFreq2, val2 = heapq.heappop(heap)
                update.append(val2)

                if negFreq2 != -1:
                    heapq.heappush(heap, [negFreq2 + 1, val2])
                heapq.heappush(heap, [negFreq1, val1])
        return update


        
