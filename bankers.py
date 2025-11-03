def bankers_algorithm(alloc, max_need, avail):
    n = len(alloc)
    m = len(avail)
    need = [[max_need[i][j] - alloc[i][j] for j in range(m)] for i in range(n)]
    finish = [False] * n
    safe_seq = []
    print("\nNeed Matrix:")
    for i in range(n):
        print("P"+str(i), need[i])

    while len(safe_seq) < n:
        executed = False
        for i in range(n):
            if not finish[i] and all(need[i][j] <= avail[j] for j in range(m)):
                avail = [avail[j] + alloc[i][j] for j in range(m)]
                safe_seq.append("P"+str(i))
                finish[i] = True
                executed = True
                break
        if not executed:
            break

    if len(safe_seq) == n:
        print("\n✅ System is in a SAFE STATE.")
        print("Safe Sequence:", " → ".join(safe_seq))
    else:
        print("\n❌ System is in an UNSAFE STATE (Deadlock may occur).")

# Example Input
alloc = [[0, 1, 0],
         [2, 0, 0],
         [3, 0, 2],
         [2, 1, 1],
         [0, 0, 2]]
max_need = [[7, 5, 3],
            [3, 2, 2],
            [9, 0, 2],
            [2, 2, 2],
            [4, 3, 3]]
avail = [3, 3, 2]

bankers_algorithm(alloc, max_need, avail)







def deadlock_detection(alloc, req, avail):
    n = len(alloc)
    m = len(avail)
    finish = [False] * n
    print("\nInitial Available:", avail)

    while True:
        done = False
        for i in range(n):
            if not finish[i] and all(req[i][j] <= avail[j] for j in range(m)):
                avail = [avail[j] + alloc[i][j] for j in range(m)]
                finish[i] = True
                done = True
        if not done:
            break

    deadlocked = [f"P{i}" for i in range(n) if not finish[i]]
    if deadlocked:
        print("\n❌ Deadlock detected among:", ", ".join(deadlocked))
    else:
        print("\n✅ No Deadlock. All processes completed.")

# Example Input
alloc = [[0, 1, 0],
         [2, 0, 0],
         [3, 0, 3]]
req = [[0, 0, 0],
       [1, 0, 2],
       [0, 0, 1]]
avail = [1, 1, 0]

deadlock_detection(alloc, req, avail)
