def gridPermutations(x: int, y: int, z:int, n:int):
    response = [ [i,j,k] for i in range(x+1) for j in range(y+1) for k in range(z+1) if i+j+k!=n ] 
    print(response)

gridPermutations(1,1,1,2)
