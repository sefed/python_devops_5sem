def typed_counts(values):
    result = {}
    for value in values:
        key = (type(value), value)
        try:
            result[key] += 1
        except KeyError:
            result[key] = 1
    return result


result = typed_counts([True, 1, 1.0, "1", False, 0, True])
print(len(result))                    
print(result[(bool, True)])           
print(result[(int, 1)])              
print(result[(float, 1.0)])           
print(result[(str, "1")])         

print(typed_counts([False, 0]))      
print(typed_counts(["a", "a", "a"])) 
print(typed_counts([0.0, -0.0]))     
print(typed_counts([]))           