username=input("enter the name:")
cleaned = username.lower()
cleaned = "".join(cleaned.split())
if len(cleaned)>8:
    print(cleaned[:8])
else:
    print(cleaned)