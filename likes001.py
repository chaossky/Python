def likes(names):
    if names==[]:
        return "no one likes this"
    elif len(names)==1:
        return names[0]+" likes this" 
    elif len(names)==2:
        names= " and ".join(names)
        return names +" likes this" 
    elif len(names)==3:
        return ", ".join(names[:-1])+ " and "+names[-1] + " likes this"
    else:
        first_two=", ".join(names[:2])
        others=len(names)-2
        return f"{first_two} and {others} others like this"
    
print(likes([]))
print(likes(['Peter']))
print(likes(['Peter','Steve']))
print(likes(['Peter','Steve','Sam']))
print(likes(['Peter','Steve','Sam','John']))
print(likes(['Peter','Steve','Sam','John','Alice']))