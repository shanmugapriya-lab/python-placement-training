c={"a":99,
   "s":85,
   "v":95,
   "t":96,
   "m":100}
k=input("Enter the key:")
for key in c.keys():
    if key==k:
        print("Exist")
        break
    else:
        print("Not exist")
