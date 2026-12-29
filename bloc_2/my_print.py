import sys

def my_print(*args, sep=' ', end='\n', file=None, flush=False):
    if file is None:
        file = sys.stdout
    output = sep.join(str(arg) for arg in args) + end
    file.write(output)
    if flush:
        file.flush()
my_print("hello world!")
my_print(12 + 1)
my_print("")
