from typing import List

class Solution:

    def encode(self, strs: List[str]) -> str:
        encdd = ""
        for s in strs:
            # Convert each word to its underscore-separated ASCII string
            # Example: "ab" -> "97_98"
            word_ascii = "_".join(str(ord(char)) for char in s)
            
            # Prepend the exact length of this ASCII string followed by a '#' separator
            # Example: "5#97_98"
            encdd += f"{len(word_ascii)}#{word_ascii}"
        return encdd

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        
        while i < len(s):
            # 1. Find the delimiter to isolate the length prefix
            j = s.find('#', i)
            length = int(s[i:j])
            
            # 2. Advance the pointer past the '#' delimiter
            i = j + 1
            
            # 3. Read the exact slice containing the ASCII values
            ascii_segment = s[i : i + length]
            
            # 4. Reconstruct the original word
            if ascii_segment == "":
                res.append("")
            else:
                word = "".join(chr(int(num)) for num in ascii_segment.split("_"))
                res.append(word)
                
            # 5. Move the pointer past the processed slice
            i += length
            
        return res
