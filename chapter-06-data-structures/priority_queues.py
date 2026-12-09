import heapq

# A min-heap returns the smallest priority number first.
tasks = []
heapq.heappush(tasks, (2, "reply to email"))
heapq.heappush(tasks, (1, "fix urgent bug"))
heapq.heappush(tasks, (3, "write notes"))

while tasks:
    priority, task = heapq.heappop(tasks)
    print(priority, task)  # 1 fix urgent bug, 2 reply to email, 3 write notes: one per line
