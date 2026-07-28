'''This is a recursive funtion example. We basically use the basic definition of Fibonacci series .i.e a nth fibonacci number is 
basically the sum of two previous fibonacci numbers. Therefore we break every number to be the sum of the two previous numabers
until we reach the base case .i.e F(1) & F(0) then we just sum every layer to finally get the nth Fibonacci number'''

def F(n):
    if n <= 1:
        return n
    else:
        return F(n-1) + F(n-2)

print(F(5))

'''The time complexity of this is O(2^n) since every number basically splits into 2 function calls until the base case'''