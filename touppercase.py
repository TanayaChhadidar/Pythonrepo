import threading

def upper():
    s = "hello python"
    print(s.upper())

t1 = threading.Thread(target=upper)
t1.start()
t1.join()