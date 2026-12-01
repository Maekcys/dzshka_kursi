#1 zadanie
def selectionSort(array, size):
    for ind in range(size - 1):
        max_index = ind

        for j in range(ind + 1, size):
            if array[j] < array[max_index]:
                max_index = j
                print(array)

        array[max_index], array[ind] =  array[ind], array[max_index]
        

arr = [-2, 45, 0, 11, -9, 88, -97, -202, 747]
size = len(arr)
selectionSort(arr, size)

print(arr)