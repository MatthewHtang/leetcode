# 1) Build an array, asssuming empty pot before the array start and after the end of the array
# 2) Iterate normal range of the f
# 3) three conditions must met inorder to plant, if left/current/right are empty, then plant, decrement n by 1
# 4) If n<=0, meaning if we plant all the n flowers then return true, else false


class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        f = [0] + flowerbed + [0]

        for i in range(1, len(f)-1):
            if f[i-1] == 0 and f[i] == 0 and f[i+1] == 0:
                f[i] = 1
                n -= 1
        return n <= 0

        