nums = [1, 2, 3]


def ways(s, c, result):
    if len(s) == 0:
        result.append(c)
        return
    char = s[0]
    for i in range(0, len(c) + 1):
        ways(s[1:], c[:i] + [char] + c[i:], result)
    return result


print(ways(nums, [], []))
