from expense_tracker import *

def Program():
    while True:
        print("----------- Select a Number ------------")
        choice=int(input("1.Show Expenses , 2.Get Total ,3.Summarize by Category , 4.Insert , 5.Get by Category ,6.Exit : \n"))
        
        if choice == 1:
            print(f"{'ID':<5} || {'Title':<18} || {'Amount':<10} || {'Category':<15} || {'Date':<12} ||")
            print("-" * 76)
            for id, title, amount, category, date in show_all():
                print(f"{id:<5} || {title:<18} || ₹{amount:<9} || {category:<15} || {str(date):<12} ||")


        elif choice==2:
            print("Total is:",get_total_expense())

        elif choice == 3:
            print(f"{'Category':<15} || {'Total':<12} ||")
            print("-" * 36)
            for category, total in summarize_by_category():
                print(f"{category:<15} || ₹{total:<11} ||")

        elif choice==4:
            insert_db()

        elif choice==5:
            get_by_category()

        elif choice==6:
            break
        
        else:
            print("Enter a Valid Number")

if __name__=="__main__":
    Program()