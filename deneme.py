def flatten(lst):
    flat = []
    for item in lst:
        if isinstance(item, list):
            flat.extend(flatten(item))   # iç içe liste ise yine flatten
        else:
            flat.append(item)
            
    return flat
liste = [[1,'a',['cat'],2],[[[3]],'dog'],4,5]
print(flatten(liste))