

print("--- 💰 Welcome to Day 5: Smart Budget Assistant 💰 ---")
budget = float(input("Aapka is mahine ka total budget/pocket money kitni hai? ₹"))
kharcha = float(input("Aapne abhi tak total kitna kharcha kar diya hai? ₹"))

savings = budget - kharcha

print("\n--- 📊 Budget Report ---")
print(f"Total Budget: ₹{budget}")
print(f"Total Kharcha: ₹{kharcha}")
print(f"Bachi hui Savings: ₹{savings}")
if savings < 0:
    print("🚨 Warning: Aap udhaar (debt) mein ho! Apne kharche kam karo. 😭")
elif savings == 0:
    print("⚠️ Alert: Aapka balance ekdam 0 ho chuka hai! Bachkar chalo.")
else:
    savings_percentage = (savings / budget) * 100
    print(f"Aapne apne budget ka {savings_percentage:.2f}% bacha liya hai.")
    
    if savings_percentage >= 50:
        print("🎉 Superb! Aap bohot acche se paise bacha rahe ho, Future AI Engineer! 🚀")
    elif savings_percentage >= 20:
        print("👍 Good job! Aapka budget control mein hai.")
    else:
        print("💸 Hmm, paise toh bache hain par thoda sambhal kar kharch karo, bohot kam savings hain.")

print("-----------------------------------------------------")