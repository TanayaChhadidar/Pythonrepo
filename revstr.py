import threading

def reverse():
    s = "Python"
    print(s[::-1])

t1 = threading.Thread(target=reverse)
t1.start()
t1.join()