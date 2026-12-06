def update(average, count, new_value):
    s = average*count + new_value
    return s / (count+1)
