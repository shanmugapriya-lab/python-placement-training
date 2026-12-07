n=input("Enter the sentence:")
m=""
for char in n.lower():
    
    if char not in m:
        m=m+char
print(m)
