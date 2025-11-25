# I/p = 3456
def dsum(n):
    if n <10:
        return n
    return dsum(n // 10) + n % 10
print(dsum(3456))


#  I/p = 333
def dsum(n):
    if n <10:
        return n
    return dsum(n // 10) + n % 10
print(dsum(333))
