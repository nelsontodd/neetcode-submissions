class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        studeque = deque(students)
        sandeque = deque(sandwiches)
        sand = sandeque.popleft()
        stud = studeque.popleft()
        initstud = stud
        cnt = 0
        while sandeque:
            if stud != sand:
                studeque.append(stud)
                stud = studeque.popleft()
                cnt += 1
                if cnt > len(studeque):
                    break
            else:
                sand = sandeque.popleft()
                stud = studeque.popleft()
                cnt = 0
        return cnt

                


