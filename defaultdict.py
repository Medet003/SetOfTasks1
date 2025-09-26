from collections import defaultdict

students = [("Медет", 1), ("Данияр", 2), ("Николай", 1), ("Бахтияр", 3), ("Ризабек", 4), ("Аружан", 4)]

groups = defaultdict(list)
for name, course in students:
    groups[course].append(name)

print(dict(groups))
