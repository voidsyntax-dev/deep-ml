def final_grade(scores, weights):
    a, b = 0, 0
    for x, y in zip(scores, weights):
        a += x*y
        b += y

    return a/b