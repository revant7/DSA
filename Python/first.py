s = "abc"


def allSubsets(i="", j=s):
    if j == "":
        print(i)
        return
    allSubsets(i + j[0], j[1:])
    allSubsets(i, j[1:])


allSubsets()
