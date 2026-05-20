import heapq

class PriorityCrew:

    def __init__(self, priority, fault):
        self.priority = priority
        self.fault = fault

    def __lt__(self, other):
        return self.priority < other.priority


priority_queue = []

heapq.heappush(priority_queue,
               PriorityCrew(1, "Hospital Fault"))

heapq.heappush(priority_queue,
               PriorityCrew(3, "Residential Fault"))

while priority_queue:

    task = heapq.heappop(priority_queue)

    print("Dispatching:", task.fault)