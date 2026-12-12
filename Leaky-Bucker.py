cap = int(input("Enter the bucket size: "))
process = int(input("Enter the processing rate: "))

if process <= 0:
    print("Processing rate must be greater than 0.")
    exit()

nsec = int(input("Enter the number of seconds you want to simulate: "))

inp = []
for i in range(nsec):
    packet = int(input(f"Enter the size of the packet entering at {i + 1} sec: "))
    inp.append(packet)

print("\nSecond | Packet Received | Packet Sent | Packet Left | Dropped")
print("-" * 62)

count = 0

# Process incoming packets
for i in range(nsec):
    drop = 0
    count += inp[i]
    if count > cap:
        drop = count - cap
        count = cap
    mini = min(count, process)
    count -= mini
    print(f"{i + 1:<6} | {inp[i]:<15} | {mini:<11} | {count:<11} | {drop}")

# Drain remaining packets in the bucket
sec = nsec
while count > 0:
    sec += 1
    mini = min(count, process)
    count -= mini
    print(f"{sec:<6} | {0:<15} | {mini:<11} | {count:<11} | {0}")