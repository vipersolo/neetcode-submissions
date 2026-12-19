class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        dict_words ={}
        for word in strs:
            signature = [0]*26
            for char in word.lower():
                signature[ord(char)-ord('a')] +=1
            key = tuple(signature)
            dict_words[key] = dict_words.get(key,[])
            dict_words[key].append(word)
        values = list(dict_words.values())
        return  values