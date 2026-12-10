import threading

def display():
    for ch in "PYTHON":
        print(ch)

t1 = threading.Thread(target=display)
t1.start()
t1.join()