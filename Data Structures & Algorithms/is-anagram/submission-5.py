class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sdict = {}
        tdict = {}
        if len(s) != len(t):
            return False
        for i in range(len(s)):
            try:
                sdict[s[i]] += 1
            except:
                sdict[s[i]] = 0
            try:
                tdict[t[i]] += 1
            except:
                tdict[t[i]] = 0
        if sdict == tdict:
            return True
        return False