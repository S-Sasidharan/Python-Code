my_list = [1, 2, 3, 4, 5]

my_iter = iter(my_list)

# 1. Using Built-in iterator

print("Iterating using next()")
print(next(my_iter))
print(next(my_iter))
print(next(my_iter))
print(next(my_iter))

# 2. Using a for loop
print("\nIterating using for loop")
for item in my_list:
    print(item)

# 3. Creating a custom iterator
class Count_UpTo:
    def __init__(self, max_val):
        self.max = max_val
        self.current = 1

    def _iter(self):
        return self

    def __next__(self):
        if self.current <= self.max:
            num = self.current
            self.current += 1
            return num
        else:
            raise StopIteration

counter = Count_UpTo(5)

print("\nCustom Iterator Output")
for num in counter:
    print(num)