from queue import Queue

class Crew:

    def __init__(self, crew_id, burst_time):
        self.crew_id = crew_id
        self.burst_time = burst_time
        self.remaining_time = burst_time
        self.waiting_time = 0

class RoundRobinScheduler:

    def __init__(self, quantum):
        self.quantum = quantum

    def schedule(self, crews):

        queue = Queue()

        for crew in crews:
            queue.put(crew)

        time = 0
        gantt = []

        while not queue.empty():

            crew = queue.get()

            execution = min(self.quantum, crew.remaining_time)

            gantt.append((crew.crew_id, time, time + execution))

            time += execution
            crew.remaining_time -= execution

            if crew.remaining_time > 0:
                queue.put(crew)

        return gantt