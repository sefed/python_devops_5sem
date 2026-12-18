def energy_report(values):
    count = 0
    total = 0
    for x in values:
        count += 1
        total += x
    if count == 0:
        return (0, 0, None)
    return (count, total, total / count)


stream = iter([3, -1, 4])
print(energy_report(stream))      
print(list(stream))               

print(energy_report(iter([])))   
print(energy_report(x for x in [0, 0])) 

print(energy_report(iter([42])))          
print(energy_report(iter([-1, -2, -3])))   