class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        remaining = len(students)
        frequency = Counter(students)

        for s in sandwiches:
            if frequency[s] > 0:
                remaining -= 1
                frequency[s] -= 1
            else:
                break
        return remaining 

    