n=int(input("Enter number: "))
if n<0:
    print("invalid number")
else:
    s=str(n)    
    if s==s[::-1]:
        print("palindrome")
    else:
        print("not palindrome")