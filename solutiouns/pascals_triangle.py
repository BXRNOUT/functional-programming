def getRow(rowIndex: int) -> list:
    row = [1] * (rowIndex + 1)
    
    for i in range(1, rowIndex):
        for j in range(i, 0, -1):
            row[j] += row[j - 1]
    
    return row

rowIndex = 3
print(getRow(rowIndex))