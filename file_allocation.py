# Contiguous File Allocation
disk = [0] * 15  # 0 = free, 1 = occupied

def contiguous_allocate(file, start, length):
    if start + length > len(disk):
        print(f"❌ Not enough space for {file}")
        return
    for i in range(start, start + length):
        if disk[i] == 1:
            print(f"❌ Block {i} already used.")
            return
    for i in range(start, start + length):
        disk[i] = 1
    print(f"✅ {file}: Blocks {start} to {start + length - 1}")

# Example
contiguous_allocate("File1", 2, 4)
contiguous_allocate("File2", 7, 3)
print("Disk:", disk)





# Linked File Allocation
disk = [0] * 15
links = {}  # block → next block

def linked_allocate(file, blocks):
    for b in blocks:
        if disk[b] == 1:
            print(f"❌ Block {b} already used.")
            return
    for i in range(len(blocks)):
        disk[blocks[i]] = 1
        links[blocks[i]] = blocks[i+1] if i+1 < len(blocks) else -1
    print(f"✅ {file}: Blocks {blocks}")
    print("   Links:", links)

# Example
linked_allocate("File1", [1, 4, 7])
linked_allocate("File2", [9, 10])
print("Disk:", disk)





# Indexed File Allocation
disk = [0] * 15
index_table = {}

def indexed_allocate(file, index, blocks):
    if disk[index] == 1:
        print(f"❌ Index block {index} used.")
        return
    for b in blocks:
        if disk[b] == 1:
            print(f"❌ Block {b} used.")
            return
    disk[index] = 1
    for b in blocks:
        disk[b] = 1
    index_table[file] = {"Index": index, "Blocks": blocks}
    print(f"✅ {file}: Index {index} → {blocks}")

# Example
indexed_allocate("File1", 2, [5, 6, 9])
indexed_allocate("File2", 8, [10, 11])
print("Index Table:", index_table)
print("Disk:", disk)
