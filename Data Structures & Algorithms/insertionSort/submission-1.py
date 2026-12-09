# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        if len(pairs)==0:
            output = []
        else :
            output = [pairs.copy()]
        for i in range(len(pairs)-1):
            j = i+1
            while j>0 and pairs[j].key<pairs[j-1].key:
                temp =pairs[j]
                pairs[j] = pairs[j-1]
                pairs[j-1] = temp
                j=j-1
            output.append(pairs.copy())
        return output