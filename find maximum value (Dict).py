e={"priya":35000,
   "shanmu":70000,
   "varsha":72000,
   "sri":72000,
   "sanju":33000}
m=0
for value in e.values():
    if value>=m:
        m=value       
print("Highest sal:",m)
for key in e.keys():
    if e[key]==m:
        print(key)
