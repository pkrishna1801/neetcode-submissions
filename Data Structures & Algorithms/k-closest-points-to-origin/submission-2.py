import math

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def dist_sq(point):
            return point[0]**2 + point[1]**2
        
        def quickselect(left, right):
            if left >= right:  # Changed from left == right
                return
            
            pivot_idx = partition(left, right)
            
            if k > pivot_idx:
                quickselect(pivot_idx + 1, right)
            elif k < pivot_idx:
                quickselect(left, pivot_idx - 1)
        
        def partition(left, right):
            pivot_dist = dist_sq(points[right])
            i = left
            
            for j in range(left, right):
                if dist_sq(points[j]) <= pivot_dist:
                    points[i], points[j] = points[j], points[i]
                    i += 1
            
            points[i], points[right] = points[right], points[i]
            return i
        
        quickselect(0, len(points) - 1)
        return points[:k]