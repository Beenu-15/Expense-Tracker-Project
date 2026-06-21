import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Create DataFrame
data = {
    "Category": ["Food", "Travel", "Shopping", "FastFood", "light-bills",
     "Self-Investement","House Loan","College fees"],
    "Amount": [200, 400, 300, 150, 200, 600, 800, 750 ]
}

df = pd.DataFrame(data)

# Save to CSV
df.to_csv("expenses.csv", index=False)

while True:
    print("\n===== Expense Tracker =====")
    print("1. View All Expenses")
    print("2. Show Summary")
    print("3. Show chart")
    print("4. Show pie Chart")
    print("5. Shor bar chart")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nExpenses:")
        print(df)

    elif choice == "2":
        total = np.sum(df["Amount"])
        average = np.mean(df["Amount"])
        maximum = np.max(df["Amount"])

        print("\n----- Summary -----")
        print("Total Ex2pense:", total)
        print("Average Expense:", average)
        print("Highest Expense:", maximum)

    elif choice =='3':
        x=["Food", "Travel", "Shopping", "FastFood", "light-bills",
     "Self-Investement","House Loan","College fees"]
        y=[200, 400, 300, 150, 200, 600, 800, 750]
        #create the line plot
        plt.plot(x,y, marker='*', linestyle=':', color='blue',linewidth=5,
        markersize=9, markerfacecolor='red' )
        #add title and label
        plt.title("Category Distribution")
        plt.xlabel("Category")
        plt.ylabel("Amount")
        plt.show()
    
    elif choice =='4':
        plt.pie(category_total, labels=category_total , autopct="%1.1f%%")
        plt.title("Expense Distribution")

        plt.xlabel("Category")
        plt.ylabel("Amount")
        plt.show()

    elif choice =="5" :   
        df=pd.read_csv("expenses.csv")
        sns.barplot(x="Category", y="Amount", data=df)

        plt.title("Expense by Category")
        plt.xlabel("Category")
        plt.ylabel("Amount")
        plt.show()
    
    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")