"""
100
1
100 months 

100 
2
50 months 

months = target / monthly_savings 
"""
target = int(input("Enter your target amount: "))
monthly_savings = float(input("Enter your monthly savings amount: "))
num_months = target / monthly_savings
print(f"Estimated time: {num_months:.1f} months")