athletes = [
    {"name": "Остап", "time": 12.8},
    {"name": "Анна", "time": 11.5},
    {"name": "Денис", "time": 13.2},
    {"name": "Олена", "time": 12.1}
]

def selection_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
      
        for j in range(i + 1, n):
            if arr[j]["time"] < arr[min_idx]["time"]:
                min_idx = j
              
        if min_idx != i:
            arr[i]["time"], arr[min_idx]["time"] = arr[min_idx]["time"], arr[i]["time"]
    return arr
print(selection_sort(athletes))