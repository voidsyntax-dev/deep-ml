def encode(color, all_colors):
    import numpy as np

    n = len(all_colors)
    code = np.eye(n)

    for i in range(len(all_colors)):
        if all_colors[i] == color:
            return code[i].tolist()