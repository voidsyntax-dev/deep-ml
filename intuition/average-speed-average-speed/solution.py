def average_speed(speeds):
    v = sum([1/x for x in speeds])**(-1)
    return len(speeds)*v