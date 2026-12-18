def stray(arr):
    if arr[0]!=arr[1]:
        if arr[0]==arr[2]:
            return arr[1]
        elif arr[1]==arr[2]:
            return arr[0]
    else:
        for i in range(2,len(arr)):
             if arr[0]!=arr[i]:
                    return arr[i]
            
       
  
   
        
print(stray([1, 1, 1, 1, 1, 1, 2]))
        