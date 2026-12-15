import threading

def length():
    s = "Python Programming"
    print("Length:", len(s))

t1 = threading.Thread(target=length)
t1.start()
t1.join()