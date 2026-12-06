def classify(point, known_points, labels):
    def dist(a, b):
        return ((a[0] - b[0])**2 + (a[1] - b[1])**2)**0.5
    
    m = ["nofruit", float("inf")]

    for fruit, quality in zip(labels, known_points):
        close = dist(point, quality)
        if close < m[1]:
            m = [fruit, close]

    return m[0]