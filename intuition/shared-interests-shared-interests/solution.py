def overlap(likes_a, likes_b):
    n, same = len(likes_a) + len(likes_b), 0
    likes_a = set(likes_a)
    for like in likes_b:
        if like in likes_a:
            same += 1
    return same / (n - same)