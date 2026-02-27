# o(n^2) time complexity
def OnSquare(n):
    iteration=0
    for i in range(0,n):
        for j in range(0,n):
            print("*",end=" ")
            iteration+=1
        print("")
    print("When n is: ",n," the number of iterations is: ",iteration)
OnSquare(5)
OnSquare(4)
OnSquare(3)

print("\n With any 'n' value, the number of iterations is equal to 'n^2'.")