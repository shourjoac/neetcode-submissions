class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        #TC: O(n) where n is the number of elements in strs
        for s in strs:
            curr_count = len(s)
            res += str(curr_count) + '.' + s
        print(res)
        return res

    def decode(self, s: str) -> List[str]:
        # TC: O()
        n = len(s)
        i = 0
        res = []
        while i < n:
            currLength = ''
            while s[i] != '.':
                currLength += s[i]
                i += 1
            i += 1
            currLength = int(currLength)
            currWord = ''
            while currLength > 0:
                currWord += s[i]
                currLength -= 1
                i += 1
            res.append(currWord) 

        return res