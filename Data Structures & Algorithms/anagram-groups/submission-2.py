from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # need a hashmap
        # what if we get the same word more than once? we must keep still

        defdict = defaultdict(list)

        for s in strs:
            sorted_s = ''.join(sorted(s))
            if sorted_s in defdict:
                defdict[sorted_s].append(s)
            else:
                defdict[sorted_s] = [s]
        
        # ans = []
        # for key in defdict:
        #     ans.append(defdict[key])
        # return ans

        return list(defdict.values())