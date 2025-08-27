import time
n = int(input("n: "))
m = int(input("m: "))
result = 0
start = time.time()
for i in range(1, m+1):
    result += n
end = time.time()
print(result)
print(f"time taken:{end - start}")