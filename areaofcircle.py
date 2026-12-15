import threading

def area():
    r = 5
    print("Area:", 3.14 * r * r)

t1 = threading.Thread(target=area)
t1.start()
t1.join()