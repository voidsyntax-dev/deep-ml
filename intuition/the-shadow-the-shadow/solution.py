def shadow(arrow, direction):
    arrow_direction = (arrow[0]*direction[0] + arrow[1]*direction[1])
    dirn_mag = (direction[0]**2 + direction[1]**2)**0.5
    return arrow_direction / dirn_mag