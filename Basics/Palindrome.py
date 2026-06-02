s1 = input("Enter a string to check if palindrome or not: ")
s2 = s1[-1::-1]

if(s2==s1):
 print("The entered word is a palindrome.")
else:
 print("The entered word is not a palindrome.")