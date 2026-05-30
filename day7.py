

print("--- Welcome to Day 7: Table Generator! ---")
number = int(input("Aapko kaunse number ka table print karna hai? "))

print(f"\n--- Here is the table of {number} ---")


for i in range(1, 11):
    result = number * i
    # Ekdam saaf aur sundar format mein print karna (e.g., 5 x 1 = 5)
    print(f"{number} x {i} = {result}")

print("------------------------------------------")
print("Day 7 Code Executed Successfully! 🚀")