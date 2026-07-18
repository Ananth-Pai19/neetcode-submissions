class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq = {}
        
        for char in s:
            freq[char] = freq.get(char, 0) + 1

        for char in t:
            if char not in freq:
                return False
            else:
                freq[char] -= 1
            
                if freq[char] < 0:
                    return False

        for count in freq.values():
            if count != 0:
                return False
                
        return True