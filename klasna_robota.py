# athletes = [
#     {"name": "Остап", "time": 12.8},
#     {"name": "Анна", "time": 11.5},
#     {"name": "Денис", "time": 13.2},
#     {"name": "Олена", "time": 12.1}
# ]

# def selection_sort(arr):
#     n = len(arr)
#     for i in range(n - 1):
#         min_idx = i
      
#         for j in range(i + 1, n):
#             if arr[j]["time"] < arr[min_idx]["time"]:
#                 min_idx = j
              
#         if min_idx != i:
#             arr[i]["time"], arr[min_idx]["time"] = arr[min_idx]["time"], arr[i]["time"]
#     return arr
# print(selection_sort(athletes))


# def sortinggg(arr):
#     n = len(arr)
#     for i in range(n - 1):
#         min_idx = i
#         for j in range(i + 1, n):
#                     if arr[j]["score"] < arr[min_idx]["score"]:
#                         min_idx = j

#                     elif arr[j]["score"] == arr[min_idx]["score"]:
                        
#                         if arr[j]["name"][0] < arr[min_idx]["name"][0]:
#                              min_idx = j
#                         arr[i]["name"], arr[min_idx]["name"] = arr[min_idx]["name"], arr[i]["name"]
                        
#                     if min_idx != i:
#                         arr[i]["score"], arr[min_idx]["score"] = arr[min_idx]["score"], arr[i]["score"]

#     return arr
# students = [
#     {"name": "Богдан", "score": 85},
#     {"name": "Аліна", "score": 95},
#     {"name": "Остап", "score": 85},
#     {"name": "Вікторія", "score": 95},
#     {"name": "Дмитро", "score": 72}
# ]
# print(sortinggg(students))


def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif target < arr[mid]:
            right = mid - 1
        else:
            left = mid + 1
    return -1

listick = [1 ,2 ,3 ,4 ,5]

def bisect_left_moe(arr, target):
    left = 0
    right = len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] > target:
            arr[mid-1] == target
            return arr
        elif target < arr[mid]:
            right = mid - 1
        else:
            left = mid + 1
    return -1
print(bisect_left_moe(listick, 345))