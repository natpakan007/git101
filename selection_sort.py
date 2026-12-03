def selection_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        # Assume the first unsorted element is the smallest
        min_idx = i
        
        # Scan the rest of the unsorted list for a smaller element
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
                
        # Swap the found minimum with the first unsorted element
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            
    return arr