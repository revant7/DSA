def meanArray(array, idx=0, mean=0):
    if idx >= len(array):
        return mean / idx
    return meanArray(array, idx + 1, mean + array[idx])


print(meanArray([1, 2, 3, 4, 5]))
