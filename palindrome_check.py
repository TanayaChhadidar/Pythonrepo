text = "racecar"
cleaned = text.lower()
print("Palindrome" if cleaned == cleaned[::-1] else "Not palindrome")
