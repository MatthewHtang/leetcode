# 1) we have three conditions, when the word1 is the same as word2, 
#  when word1 is longer than word2, and when word2 is longer than 1
# our approach is that if the len of both strings are the same, then 
# we will just iterate through the len of either of the string
# if word2 is greater, then we will use the range of i and just add the leftover string of word1 from the current index
# Same concept apply when word1 is greater than word2. if word2 len is smaller, use its range,
# and when the iteration end, add the left over of word1 from current index to the end

class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        output = ""
        i = len(word1)
        j = len(word2)

        if i == j:
            for k in range(i):
                output += word1[k]+word2[k]
        elif i < j:
            for k in range(i):
                output += word1[k]+word2[k]
            output += word2[k+1:]
        elif i > j:
            for k in range(j):
                output += word1[k]+word2[k]
            output += word1[k+1:]
        return output

        