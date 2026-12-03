class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {c: set() for w in words for c in w}
        indeg = {c: 0 for c in adj}

        for a,b in zip(words, words[1:]):
            if len(a) > len(b) and a[:len(b)] == b:
                return ""
            for x,y in zip(a, b):
                if x != y:
                    if y not in adj[x]:
                        adj[x].add(y)
                        indeg[y] += 1
                    break
            
        
        q = deque([c for c in indeg if indeg[c] == 0])
        res = []

        while q:
            ch = q.popleft()
            res.append(ch)
            for nei in adj[ch]:
                indeg[nei] -= 1
                if indeg[nei] == 0:
                    q.append(nei)
        if len(res) != len(indeg):
            return ""
        return "".join(res)