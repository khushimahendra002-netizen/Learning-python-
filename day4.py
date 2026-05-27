import random  

print("--- Welcome to Day 4: Rock, Paper, Scissors Game ---")

options = ["rock", "paper", "scissors"]

user_choice = input("Apni choice likho (rock, paper, ya scissors): ").lower()

# 3. Computer se randomly ek choice select karwana
computer_choice = random.choice(options)

print(f"\nAapne chuna: {user_choice}")
print(f"Computer ne chuna: {computer_choice}\n")

if user_choice == computer_choice:
    print("Arey! Yeh toh Tie (barabari) ho gaya! 🤝")
    
elif user_choice == "rock":
    if computer_choice == "scissors":
        print("Aap Jeet Gaye! 🎉 Rock ne scissors ko tod diya.")
    else:
        print("Computer Jeet Gaya! 😢 Paper ne rock ko lapet liya.")

elif user_choice == "paper":
    if computer_choice == "rock":
        print("Aap Jeet Gaye! 🎉 Paper ne rock ko lapet liya.")
    else:
        print("Computer Jeet Gaya! 😢 Scissors ne paper ko kaat diya.")

elif user_choice == "scissors":
    if computer_choice == "paper":
        print("Aap Jeet Gaye! 🎉 Scissors ne paper ko kaat diya.")
    else:
        print("Computer Jeet Gaya! 😢 Rock ne scissors ko tod diya.")
        
else:
    print("Oops! Aapne galat spelling likhi hai. Khelne ke liye rock, paper, ya scissors hi likhein.")

print("---------------------------------------------------")