import os
data = "hello world\n"
os.write(1, data.encode("utf-8"))


