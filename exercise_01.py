name=input("what's your name?:")
age=int(input("how old are you?"))
if age >= 18 :
    print(f"hello {name} you are an adult.")
elif age < 0 :
    print(f"{name}  I think you misscklicked the minus button.")
else:
    print(f"hello {name} you are a minor.")

