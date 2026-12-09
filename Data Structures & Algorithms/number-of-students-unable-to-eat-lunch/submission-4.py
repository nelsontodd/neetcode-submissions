class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        stud = students[0]
        sand = sandwiches[0]

        while len(students) > 0: # They are always the same length
            if not sandwiches[0] in students:
                break

            if sand == stud:
                students.pop(0)
                sandwiches.pop(0)
            else:
                students.append(students.pop(0))

            sand = sandwiches[0] if len(sandwiches) > 0 else None
            stud = students[0] if len(students) > 0 else None
            
        return len(students)