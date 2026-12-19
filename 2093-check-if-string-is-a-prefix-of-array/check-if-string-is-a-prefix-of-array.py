class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool: 
        concated="" 
        for word in words:
            concated+=word
            if s==concated:
                return True 
        
        return False

            

                