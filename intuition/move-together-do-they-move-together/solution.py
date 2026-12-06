def together(xs, ys):
    Mx, My, mx, my = max(xs), max(ys), min(xs), min(ys)
    xs = [x/(Mx - mx) for x in xs]
    ys = [y/(My - my) for y in ys]
    y, x, xy, x2 = sum(ys), sum(xs), sum([x*y for x, y in zip(xs, ys)]), sum([x*x for x in xs])
    n = len(xs)
    return (n*xy - x*y) / (n*x2 - x*x)