class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:

    
        for i in range(len(flowerbed)):
            left = False
            right = False
            if flowerbed[i] == 0:
                #left
                if i == 0 or flowerbed[i - 1] == 0:
                    left = True
                    #right

                if i == len(flowerbed) - 1 or flowerbed[i + 1] == 0:
                    right = True


                if left and right:
                    flowerbed[i]= 1
                    n -= 1

        if n<=0:
            return True
        else:
            return False

"""
       count = 0
        length = len(flowerbed)
        for i in range(len(flowerbed)):
            if flowerbed[i] == 0:
                if (i==0 or flowerbed[i-1]==0) and (i+1 <= length - 1) and flowerbed[i+1] == 0:
                    count += 1
                if count == n:
                    return True
               
        return False
"""

        








        
        