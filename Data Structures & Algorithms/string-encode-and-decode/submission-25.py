class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""

        for string in strs:
            encoded_string += str(len(string)) + "#" + string
        return encoded_string
    
    def decode(self, s: str) -> List[str]:

        decoded_strings = []
        l = 0
        r = 0

        while r < len(s):
            if s[r] == "#":
                length = int(s[l:r])
                new_string = s[r + 1 : r + length + 1]
                decoded_strings.append(new_string)
                l = r + length + 1
                r = r + length
            r += 1
        print(decoded_strings)
        return decoded_strings