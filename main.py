import time

N = 10_000_000
data_list = list(range(N))
data_set = set(data_list)

# Шукаємо елемент, якого точно немає (найгірший випадок для списку)
target = -1

# Замір часу для list
start = time.perf_counter()
found_in_list = target in data_list
time_list = time.perf_counter() - start

# Замір часу для set
start = time.perf_counter()
found_in_set = target in data_set
time_set = time.perf_counter() - start

print(f"Пошук у list (O(N)): {time_list:.6f} сек")
print(f"Пошук у set  (O(1)): {time_set:.8f} сек")
print(f"Set швидший приблизно у {time_list / time_set:,.0f} разів")