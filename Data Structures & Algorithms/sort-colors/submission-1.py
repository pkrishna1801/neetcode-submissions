class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        numsmap ={0:nums.count(0),1:nums.count(1),2:nums.count(2)}
        # for num in nums:
        #     numsmap[num]+=1
        i=0
        for key, val in numsmap.items():
            for j in range(val):
                nums[i+j]=key
            i+=val
        
        return nums
        