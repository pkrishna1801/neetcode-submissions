from collections import deque

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        q = deque(students)
        stack = sandwiches[:]   # index 0 = top
        refusals = 0
        while q:
            if q[0] == stack[0]:
                q.popleft()
                stack.pop(0)
                refusals = 0
            else :
                q.append(q.popleft())
                refusals += 1
                if refusals == len(q):   # full rotation, no one wants top
                    break
        return len(q)
