import threading

def factorial():
    for n in range(1, 6):
        f = 1
        for i in range(1, n+1):
            f *= i
        print(n, "=", f)

t1 = threading.Thread(target=factorial)
t1.start()
t1.join()