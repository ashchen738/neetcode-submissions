class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # one zero: [0, product, 0, 0, 0]
        # two zeros: [0, 0, 0, 0, 0]
        # count number of zeros
        numZeros = 0
        for num in nums:
            if not num:
                numZeros += 1

        if numZeros >= 2:
            return [0 for num in nums]

        totalProduct = 1
        for num in nums:
            if num:
                totalProduct *= num
        
        if numZeros == 1:
            return [0 if num else totalProduct for num in nums]
        
        return [int(totalProduct / num) for num in nums]