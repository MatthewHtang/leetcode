class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        
        greatest_num = max(candies)
        output = []
        for i in range(len(candies)):
            output.append(greatest_num <= candies[i] + extraCandies)
        return output
        