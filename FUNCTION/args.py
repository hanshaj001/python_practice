def sum_of(*args):
    sum = 0
    for num in args:
         sum+=num
    return sum
print(sum_of(12,6,4,5,6,7))