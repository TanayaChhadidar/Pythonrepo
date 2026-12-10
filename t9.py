import threading

def total():
    s = sum(range(1, 6))
    print("Sum:", s)

t1 = threading.Thread(target=total)
t1.start()
t1.join()