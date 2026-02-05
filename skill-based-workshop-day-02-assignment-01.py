s = input("Enter the message: ")
cleaned = ""
for ch in s:
    if ch.isalnum():
        cleaned += ch.lower()

if cleaned == cleaned[::-1]:
    print(True)
else:
    print(False)
