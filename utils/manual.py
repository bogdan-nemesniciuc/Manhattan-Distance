def manual(v1,v2):
    if(len(v1) != len(v2)):
        raise ValueError("Lungime diferita!")
    distance=0.0
    for i in range(len(v1)):
        distance+=abs(v1[i] - v2[i])
    return distance
    