def calculate_years(principal, interest, tax, desired):
    years=0
    while principal<desired:
        interest=principal*interest
        #print(interest)        
        net_interest=interest*(1-tax)
        #print(net_interest)
        principal += net_interest
        #print("P= ",principal)
        years +=1
    return years

print(calculate_years(1000.0, 0.05, 0.18, 1100))
# print(calculate_years(1000,0.01625,0.18,1200))
# print(calculate_years(1000,0.05,0.18,1000))

