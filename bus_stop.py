def number(bus_stops):
    # Good Luck!
    people=0
    for stop in bus_stops:
        people +=stop[0]
        people -=stop[1]
        
    return people

print(number([[10,0],[3,5],[5,8]]))
        