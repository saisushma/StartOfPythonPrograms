
obj = [2,3,4,5,7,8]

for i in obj:
    #print(i)
    if i%2 == 0:
        print("{}{}".format("its an even num",i))
    else:
        print("not an even num")


#sum of first natural numbers 1+2+3+4+5 = 15
#range(i,j) -> i to j-1
summ=0
for j in range(1,6):
    summ = summ+j

print(summ)

