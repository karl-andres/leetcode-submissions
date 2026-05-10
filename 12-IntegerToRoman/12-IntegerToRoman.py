# Last updated: 5/10/2026, 5:01:01 PM
class Solution:
    def intToRoman(self, num: int) -> str:
        values = {
            1000: "M",
            900: "CM",
            500: "D",
            400: "CD",
            100: "C",
            90: "XC",
            50: "L",
            40: "XL",
            10: "X",
            9: "IX",
            5: "V",
            4: "IV",
            1: "I",
        }

        builder = ""

        for v, s in values.items():
            print(v)
            while num >= v:
                builder += s
                num -= v
        
        return builder