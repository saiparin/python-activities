
import array as arr
array_num=arr.array('i',[1,3,5,3,7,9,3])
print("orginal array:"+str(array_num))
print("amount of number 3 in the aaray:"+str(array_num.count(3)))
array_num.reverse()
print("reverse the order:")
print(str(array_num))