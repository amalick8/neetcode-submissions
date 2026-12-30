from typing import List
from collections import Counter

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        remaining = len(students)
        frequency = Counter(students)

        for sandwich in sandwiches:
            if frequency[sandwich] > 0:
                remaining -= 1
                frequency[sandwich] -= 1
            else:
                break
        return remaining 
