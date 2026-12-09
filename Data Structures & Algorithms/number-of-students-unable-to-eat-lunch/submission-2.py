class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        studeque = deque(students)
        stud = studeque.popleft()
        fail = True
        for sandwich in sandwiches:
            cnt = 0
            while cnt <= len(studeque):
                if sandwich == stud:
                    if len(studeque) > 0:
                        stud = studeque.popleft()
                    fail = False
                    break
                else:
                    cnt+=1
                    studeque.append(stud)
                    stud = studeque.popleft()
                    fail = True
            if fail:
                return cnt
        return 0
            


                


