
values=[2,3,4,"rahul",5.6]
#List is a data type that allows multiple values & can be different datatypes

print(values[0])
print(values[3])
print(values[4])

print(values[-1])
print(values[1:4])

values.insert(3,"sai") # [2, 3, 4, 'sai', 'rahul', 5.6]
print(values)
values.append("finish") #[2, 3, 4, 'sai', 'rahul', 5.6, 'finish']
print(values)

values[3] ="sai sushma"
print(values)
del values[0]
print(values)