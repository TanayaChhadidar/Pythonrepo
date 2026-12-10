import threading

def square():
    for i in range(1, 6):
        print("Square:", i*i)

t1 = threading.Thread(target=square)
t1.start()
t1.join()