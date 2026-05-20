import threading
import time

def repair_fault(crew_name, fault):

    print(f"{crew_name} repairing {fault}")

    time.sleep(2)

    print(f"{crew_name} completed {fault}")

thread1 = threading.Thread(target=repair_fault,
                           args=("Crew A", "Fault 1"))

thread2 = threading.Thread(target=repair_fault,
                           args=("Crew B", "Fault 2"))

thread3 = threading.Thread(target=repair_fault,
                           args=("Crew C", "Fault 3"))

thread1.start()
thread2.start()
thread3.start()

thread1.join()
thread2.join()
thread3.join()