def typical_person(salaries):
    salaries.sort()
    n = len(salaries)
    if n % 2:
        return salaries[n//2]
    else:
        return (salaries[n//2] + salaries[n//2 - 1]) / 2