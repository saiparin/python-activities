#Write a program to perform the following operations: 1. Create a tuple with different datatypes 2. Create another tuple of integers 3. Create a new tuple by adding 9 to the previous tuple 4. Count the occurrences of an element in the tuple 5. Perform slicing on the tuple.


tuple1=(1,'Hello')
tuple2=(1,2,3,4,5)
tuple3=tuple2+(9,)
tuple4=(1,2,3,4,5,1,2,1)
tuple5=tuple4.count(1)
print(tuple4[1:4])
print(tuple1,tuple2,tuple3,tuple4,tuple5)