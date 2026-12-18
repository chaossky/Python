def desc_order(num):
    temp=str(num)
    temp=list(temp)
    temp="".join(sorted(temp, reverse=True))
    return temp
    
    
print(desc_order(42145))
