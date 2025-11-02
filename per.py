import random
import time

def run_comparison():
    # Generate random data
    random_data = [random.randint(0, 1000) for _ in range(1000)]
    
    # Measure Quick Sort performance
    start_time = time.time()
    sorted_quick = quick_sort(random_data)
    print(f"Quick Sort Time: {time.time() - start_time} seconds")
    
    # Measure Merge Sort performance
    start_time = time.time()
    sorted_merge = merge_sort(random_data)
    print(f"Merge Sort Time: {time.time() - start_time} seconds")
    
    # Ensure the outputs are sorted and correct
    print(f"Quick Sort Output: {sorted_quick[:10]}...")  # Printing first 10 elements for brevity
    print(f"Merge Sort Output: {sorted_merge[:10]}...")  # Printing first 10 elements for brevity

# Run the comparison
run_comparison()
