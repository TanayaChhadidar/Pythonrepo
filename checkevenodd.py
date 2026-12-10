import threading

def check(n):
    if n % 2 == 0:
        print("Even")
    else:
        print("Odd")

t1 = threading.Thread(target=check, args=(10,))
t1.start()
t1.join()