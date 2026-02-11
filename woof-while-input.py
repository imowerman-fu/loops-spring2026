
while True:
    n = int(input("How many times should I say woof? "))
    if n <= 0:
        continue
    else:
        break
    
for _ in range(n):
    print("Woof!")

