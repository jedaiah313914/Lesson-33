#o(n)time complexity
def Ontime(n):
    iteration=0
    for i in range(n):
        iteration+=1
    print("When n is: ",n," the number of iterations is: ",iteration)
Ontime(10)
Ontime(20)
Ontime(42)

print("\n With any 'n' value, the number of iterations is equal to 'n'.")