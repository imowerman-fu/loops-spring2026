
def main():
    n = get_number()
    
    woofs(n)

def get_number():
    while True:
        x = int(input("How many times should I say woof? "))
        if x > 0:
            return x

            

def woofs(y):
    for _ in range(y):
        print("Woof!")
        
main()      


