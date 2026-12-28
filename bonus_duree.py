seconds = int(input())

print(f'Duree en seconds : {seconds}')

h = seconds // 3600
m = seconds % 3600 //60
s = seconds % 60
print(f'{h} h {m:02d} min {s:02d} s')
