class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #Bruteforce - iterating 2 times 
        n = len(nums)
        for i in range(n):
            for j in range(i+1,n):
                if i!=j and nums[i]+nums[j]==target:
                    if i < j:
                        return [i,j]
                    else:
                        return [j,i]

        