#Dining Philosopher
import threading
import time
import random

N = 5  # Number of philosophers
chopsticks = [threading.Semaphore(1) for _ in range(N)]

def philosopher(i):
    left = i
    right = (i + 1) % N
    for _ in range(3):  # Each philosopher eats 3 times
        print(f"Philosopher {i} is thinking 💭")
        time.sleep(random.uniform(0.5, 1.5))
        
        # Deadlock avoidance (pick lower ID first)
        first, second = (left, right) if left < right else (right, left)
        chopsticks[first].acquire()
        chopsticks[second].acquire()
        
        print(f"Philosopher {i} is eating 🍜")
        time.sleep(random.uniform(0.5, 1.5))
        
        chopsticks[second].release()
        chopsticks[first].release()
        print(f"Philosopher {i} finished eating ✅")

threads = [threading.Thread(target=philosopher, args=(i,)) for i in range(N)]
for t in threads: t.start()
for t in threads: t.join()
print("All philosophers have finished dining! 🎉")


#Production Consumer
import threading
import time
import random

buffer = []
BUFFER_SIZE = 3
empty = threading.Semaphore(BUFFER_SIZE)
full = threading.Semaphore(0)
mutex = threading.Semaphore(1)

def producer(pid):
    for i in range(3):
        item = f"P{pid}-Item{i+1}"
        time.sleep(random.uniform(0.5, 1.5))
        empty.acquire()
        mutex.acquire()
        buffer.append(item)
        print(f"Producer {pid} produced {item} | Buffer: {buffer}")
        mutex.release()
        full.release()

def consumer(cid):
    for i in range(3):
        full.acquire()
        mutex.acquire()
        item = buffer.pop(0)
        print(f"Consumer {cid} consumed {item} | Buffer: {buffer}")
        mutex.release()
        empty.release()
        time.sleep(random.uniform(0.5, 1.0))

producers = [threading.Thread(target=producer, args=(i,)) for i in range(2)]
consumers = [threading.Thread(target=consumer, args=(i,)) for i in range(2)]

for t in producers + consumers: t.start()
for t in producers + consumers: t.join()
print("Production and consumption complete! ✅")
