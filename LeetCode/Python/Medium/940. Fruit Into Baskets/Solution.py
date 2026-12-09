class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        left = 0
        maxi = 0
        basket = {}
        for right in range(len(fruits)):
            element = fruits[right]
            basket[element] = basket.get(element,0)+1
            while len(basket)>2:
                basket[fruits[left]] -= 1
                if basket[fruits[left]] == 0:
                    del basket[fruits[left]]
                left += 1
            length = right -left + 1
            maxi = max(length,maxi)
        return maxi
        