print("--- Welcome to Day 6: Token Generator ---")

# Ek variable banaya jahan se token number shuru hoga
token = 1

# 'while True' ka matlab hai yeh loop tab tak chalta rahega jab tak hum ise khud na rokein
while True:
    print(f"\nNext person in line! Your Token Number is: {token}")
    
    # User se pucho ki kya line mein koi aur bacha hai?
    choice = input("Kya koi aur person line mein hai? (yes/no): ").lower()
    
    if choice == 'no':
        print("\nLine khatam! Counter ab band ho raha hai. Bye!")
        break  # 'break' ka matlab hai loop ko yahin rok do
    else:
        token = token + 1  # Agle bande ke liye token number 1 badha diya

print("-----------------------------------------")