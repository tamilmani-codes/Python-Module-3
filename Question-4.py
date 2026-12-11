a = int(input())

initial_balance = 5000

if a > initial_balance:
    print("Insufficient balance")
    
else:
    print(f"Account Balance: {initial_balance - a}")