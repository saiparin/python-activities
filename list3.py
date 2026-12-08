#Write a program to check whether the given tuple - (1,2,3,3,2,1) is a palindrome or not. If it's a palindrome, then it is the same after being reversed.
 
t=(1,2,3,3,2,1)
reversed_t=t[::-1]
if t==reversed_t:
    print("The tuple is a palindrome.")
else:
    print("The tuple is not a palindrome.")