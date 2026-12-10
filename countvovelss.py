import threading

def vowels():
    s = "hello python"
    count = 0

    for ch in s:
        if ch in "aeiou":
            count += 1

    print("Vowels:", count)

t1 = threading.Thread(target=vowels)
t1.start()
t1.join()