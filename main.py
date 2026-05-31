def hanoi(n, source, destination, helper):
    if n == 1:
        print(f"Move disk 1 from {source} to {destination}")
    else:
        hanoi(n-1, source, helper, destination)
        #Move the disk
        print(f"Move disk {n} from {source} to {destination}")

        #Move n-1 disks from helper to destination
        hanoi(n-1, helper, destination, source)

hanoi(100, 'A', 'C', 'B')