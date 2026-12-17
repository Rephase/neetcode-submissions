class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # use dictionary to save groups
        # save the SORTED string as a key, because all its anagrams will sort to the same string
        savedAnagrams = {}

        for s in strs:
            # sort the string, using shortcut below
            sortedString = "".join(sorted(s))
            
            # if it's in an existing group...
            if sortedString in savedAnagrams:
                # just add the anagram to existing group
                savedAnagrams[sortedString].append(s)
            else:
                # else, create new key, and value is a list with string inside
                savedAnagrams[sortedString] = [s]
        
        # list comprehension is peak
        return [savedAnagrams[key] for key in savedAnagrams]