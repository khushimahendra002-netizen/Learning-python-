# Day 8: Python Lists and Budget Tracker

print("--- Welcome to Day 8: Friends & Budget Tracker ---")

# 1. Ek simple string list banana (Dosto ke naam)
# Humne ek list banayi jisme primary school se lekar abhi tak ke dosto ka data save ho sake
friends_list = ["Dhanashri", "Ananya", "Rahul"]

print(f"Mera friend circle: {friends_list}")
print(f"Mera sabse purana dost list mein pehle number par hai: {friends_list[0]}")

print("\n--- Chalo ek naya dost list mein add karte hain ---")
naya_dost = input("Apne ek aur dost ka naam batao: ")

# .append() ka use karke list ke aakhri mein naya naam jodna
friends_list.append(naya_dost)
print(f"Updated Friend List: {friends_list}")


print("\n--- Hostel/College Budget Calculator (Number List) ---")
# 2. Ek numbers ki list banana (Hafte ka kharcha)
kharcha_list = []

print("Apne pichle 3 din ka hostel ka kharcha enter karo:")
day1_exp = int(input("Day 1 ka kharcha (Rs): "))
day2_exp = int(input("Day 2 ka kharcha (Rs): "))
day3_exp = int(input("Day 3 ka kharcha (Rs): "))

# Kharchon ko list mein add karna
kharcha_list.append(day1_exp)
kharcha_list.append(day2_exp)
kharcha_list.append(day3_exp)

# sum() function se list ke saare numbers ko ek sath joda ja sakta hai
total_kharcha = sum(kharcha_list)

print(f"\nAapki expenses list: {kharcha_list}")
print(f"Total Kharcha: Rs {total_kharcha}")

# Chhota sa logic built-in function max() use karke
print(f"Sabse zyada kharcha kis din hua? Rs {max(kharcha_list)}")
print("--------------------------------------------------")