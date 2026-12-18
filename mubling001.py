def accum(st):
    # result=[]
    # for i,string in enumerate(st):
    #     string=string.upper()+string.lower()*i
    #     result.append(string)
        
    # return "-".join(result)
    return "-".join(
        char.upper()+char.lower()*i for i,char in enumerate(st)
    )
    
print(accum("abcd"))
print(accum("RqaEzty"))
print(accum("cwAt"))