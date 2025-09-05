email=input("Enter your email: ")
uname,domain=email.split('@')
print("Masked email id: ",uname[0]+'*'*(len(uname)-1)+"@"+domain)