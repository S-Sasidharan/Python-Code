def count_upto_n(n):
    count = 1
    while count <= n:
        yield count
        count += 1

gen = count_upto_n(10)

print("Using next(): ")
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))

print("\nUsing Loop:")
for n in gen:
    print(n)