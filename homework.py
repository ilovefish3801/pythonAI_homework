import numpy as np

### Task 1
# arr = np.arange(50)
# print(arr)

# number = int(input("Введіть порогове значення: "))

# count = 0
# for i in arr:
#     if i > number: 
#         count += 1
# print(count)

# max = arr.max()
# maxFirstIndex = np.where(arr == max)[0][0]
# print(f"Максимальне число: {max}\nЙого індекс: {maxFirstIndex}")

# np.sort(arr)
# print(arr[::-1])


### Task 2
# topLimit = int(input("Верхня межа: "))
# bottomLimit = int(input("Нижня межа: "))

# matrix = np.random.randint(bottomLimit, topLimit, size=(5, 5))
# print("\tМатриця: \n" ,matrix)

# diagonal = np.diagonal(matrix)
# print("\tДіагональ: \n", diagonal)
# print("\tСума елементів діагоналі: \n", diagonal.sum())

# print("\tЕлементи вище гол. діагоналі: \n" ,np.tril(matrix, 0))


### Task 3
# topLimit = int(input("Верхня межа: "))
# bottomLimit = int(input("Нижня межа: "))

# arr = np.arange(bottomLimit, topLimit)
# matrix = np.resize(arr, (6, 5))
# print("\tМатриця: \n" ,matrix)

# sumArr = np.sum(matrix, axis=1)
# print("\tСума: \n" , sumArr)

# maxArr = np.max(matrix, axis=0)
# print("\tМакс: \n" , maxArr)


### Task 4
# topLimit = int(input("Верхня межа: "))
# bottomLimit = int(input("Нижня межа: "))

# arr = np.random.randint(bottomLimit, topLimit, size=15)
# print("\tМасив: \n" , arr)

# arrNegativeNums = arr[arr < 0]
# print("\tМасив, де num < 0: \n" , arrNegativeNums)

# arrZeros = arr.copy()
# arrZeros[arrZeros < 0] = 0
# print("\tМасив з нулями: \n" , arrZeros)

# zeroCount = len(arrZeros[arrZeros == 0])
# print("\tК-сть нулів: \n" , zeroCount)


### Task 5
# firstSize = int(input("Довжина 1: "))
# secondSize = int(input("Довжина 2: "))

# arr1 = np.random.randint(0, 10, size=firstSize)
# arr2 = np.random.randint(10, 20, size=secondSize)
# print("\tМасив 1: \n" , arr1)
# print("\tМасив 2: \n" , arr2)

# arrConcatenated = np.concatenate((arr1, arr2))
# print("\tОб'єднані масиви: \n" , arrConcatenated)

# arrSum = arr1 + arr2
# arrDifference = arr1 - arr2
# print("\tСума: \n" , arrSum)
# print("\tРізниця: \n" , arrDifference)


### Task 6
# rows = int(input("Rows: "))
# cols = int(input("Cols: "))
# size = (rows, cols)

# matrix = np.arange(0, rows*cols).reshape(size)
# print("\tМатриця: \n" , matrix)

# rows = int(input("New Rows: "))
# cols = int(input("New Cols: "))
# size = (rows, cols)

# matrix = np.resize(matrix, size)
# print("\tНова матриця: \n" , matrix)

# matrixMax = np.max(matrix, axis=1)
# print("\tМаксимум в кожному рядку: \n" , matrixMax)

# matrixMin = np.min(matrix, axis=1)
# print("\tМінімум в кожному рядку: \n" , matrixMin)

# sum = np.sum(matrix)
# print("\tСума: \n" , sum)


