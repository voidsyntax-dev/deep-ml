def standout(score, class_scores):
    n = len(class_scores)
    mu = sum(class_scores) / n
    sigma = (sum((v - mu) ** 2 for v in class_scores) / n) ** 0.5
    return (score - mu) / sigma