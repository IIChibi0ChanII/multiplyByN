import time
n = int(input("n: "))
m = int(input("m: "))
result = 0
start = time.time()
result = n*m
end = time.time()
print(result)
print(f"time taken:{end - start}")