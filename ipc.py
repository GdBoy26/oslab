#pipes
from multiprocessing import Process, Pipe

def child_process(conn):
    msg = conn.recv()
    print(f"Child received: {msg}")
    conn.send("Hello Parent, message received!")
    conn.close()

if __name__ == "__main__":
    parent_conn, child_conn = Pipe()

    p = Process(target=child_process, args=(child_conn,))
    p.start()

    parent_conn.send("Hello Child, this is Parent")
    response = parent_conn.recv()
    print(f"Parent received: {response}")

    p.join()





#shared memory
from multiprocessing import Process, Value
import time

def add_one(shared_val):
    for _ in range(5):
        with shared_val.get_lock():  # Lock to prevent race condition
            shared_val.value += 1
        time.sleep(1)

if __name__ == "__main__":
    shared_val = Value('i', 0)  # 'i' for integer

    p1 = Process(target=add_one, args=(shared_val,))
    p2 = Process(target=add_one, args=(shared_val,))

    p1.start()
    p2.start()
    p1.join()
    p2.join()

    print(f"Final shared value: {shared_val.value}")





#semaphores
from multiprocessing import Process, Semaphore
import time, random

def worker(sem, worker_id):
    print(f"Worker {worker_id} waiting to enter critical section...")
    with sem:  # Acquire semaphore
        print(f"Worker {worker_id} entered critical section.")
        time.sleep(random.randint(1, 3))
        print(f"Worker {worker_id} leaving critical section.")

if __name__ == "__main__":
    sem = Semaphore(2)  # Allow 2 processes at a time
    workers = [Process(target=worker, args=(sem, i)) for i in range(5)]

    for w in workers:
        w.start()
    for w in workers:
        w.join()
