def merge(PLeft, PRight, PMerge, PAsc=True):
    PMerge.clear()
    l = 0
    r = 0
    while l < len(PLeft) and r < len(PRight):
        if PAsc:
            takeLeft = PLeft[l] <= PRight[r]
        else:
            takeLeft = PLeft[l] >= PRight[r]
        if takeLeft:
            PMerge.append(PLeft[l])
            l += 1
        else:
            PMerge.append(PRight[r])
            r += 1
    while l < len(PLeft):
        PMerge.append(PLeft[l])
        l += 1
    while r < len(PRight):
        PMerge.append(PRight[r])
        r += 1
    return None

def mergeSort(PValues, PAsc=True):
    if len(PValues) <= 1:
        return None
    mid = len(PValues) // 2
    left = PValues[:mid]
    right = PValues[mid:]
    mergeSort(left, PAsc)
    mergeSort(right, PAsc)
    merge(left, right, PValues, PAsc)
    return None