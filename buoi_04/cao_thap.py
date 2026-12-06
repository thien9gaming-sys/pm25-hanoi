def caonhat(ds):
    max = ds[0]
    for i in range(1, len(ds)):
        if ds[i] > max:
            max = ds[i]
    return max


def thapnhat(ds):
    min = ds[0]
    for i in range(1, len(ds)):
        if ds[i] < min:
            min = ds[i]
    return min
