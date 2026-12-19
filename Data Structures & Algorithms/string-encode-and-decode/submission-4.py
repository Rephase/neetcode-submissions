class Solution:

    def encode(self, strs: List[str]) -> str:
        # before each string, write number of chars and then #
        # example: ["hee", "heee"] -> "3#hee4#hee"
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        return res

    def decode(self, s: str) -> List[str]:
        currLength = 0
        remaining = s
        res = []

        while remaining:
            # get all chars up to first "#" and convert to int
            currLength = int(remaining[:remaining.find('#')])
            # remove the separator
            remaining = remaining[remaining.find('#')+1:]
            # append the actual string to the list
            res.append(remaining[:currLength])
            # remove the string from remaining
            remaining = remaining[currLength:]
        
        return res

