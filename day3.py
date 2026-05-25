# Day 3: College Attendance and Bunk Predictor
total_classes = int(input("Total kitni classes hui hai abhi tak? "))
attended_classes = int(input("Aapki kitni classes attend ki hain? "))

if total_classes > 0:
    percentage = (attended_classes / total_classes) * 100
    print(f"\n📊 Aapki total attendance hai: {percentage:.2f}%")
    
    if percentage >= 75:
        print("Aapki attendance theek hai, aap bunk kar sakte hain.")
    else:
        print("Aapki attendance kam hai, aapko classes attend karni chahiye.")
else:
    print("Total classes ka number zero ya negative nahi ho sakta.")
    print("Please enter a valid number of total classes.")