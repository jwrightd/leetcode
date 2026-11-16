class Solution(object):
    def minMutation(self, startGene, endGene, bank):
        """
        :type startGene: str
        :type endGene: str
        :type bank: List[str]
        :rtype: int
        """
        # BFS
        L = len(startGene)
        queue = [[startGene, 0]]
        mutate = {}
        bank = set(bank)
        visited = set()
        while queue:
            gene, cnt = queue.pop(0)
            if gene in visited:
                continue
            visited.add(gene)
            if gene == endGene:
                return cnt
            
            for _ in range(L):
                for mutation in ["A", "T", "G", "C"]:
                    potential = gene[:_] + mutation + gene[_ + 1:] # O(K) since gene size bounded
                    if potential in bank: # O(M) since bank size bounded, can also just do O(1) with set transfer
                        queue.append([potential, cnt + 1])
        return -1


        
