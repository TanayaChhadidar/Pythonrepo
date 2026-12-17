import codecs

message = "Python is fun"
encoded = codecs.encode(message, "rot_13")
print(encoded)
print(codecs.decode(encoded, "rot_13"))
