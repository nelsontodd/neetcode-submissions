class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        def _is_anagram(str1, str2):
            if len(str1) != len(str2):
                return False
            if set(str1) != set(str2):
                return False
            
            for uchar in set(str1):
                count1 = 0
                count2 = 0
                for char in str1:
                    if char == uchar:
                        count1 +=1
                for char in str2:
                    if char == uchar:
                        count2 +=1
                if count1 != count2:
                    return False
            return True
        def _is_anagram_fast(str1, str2):
            if "".join(sorted(str1)) == "".join(sorted(str2)):
                return True
            return False
        groups = {}
        for i, _str in enumerate(strs):
            if "".join(sorted(_str)) in groups:
                groups["".join(sorted(_str))].append(_str)
                continue
            groups["".join(sorted(_str))] = [_str]
        return list(groups.values())

        #My actual solution below. Its too slow on some test cases
        groups = {}
        for i, str1 in enumerate(strs):
            _sorted = False
            for key in list(groups.keys()):
                if str1 in groups[key]:
                    _sorted = True
                    break
            if _sorted:
                continue

            groups[str1] = []
            for j, str2 in enumerate(strs[i:]):
                if _is_anagram(str1, str2):
                    groups[str1].append(str2)
        
        return list(groups.values())
