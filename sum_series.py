def series_sum(n):
    if n == 0:
        return "0.00"
    terms = [1 / (3 * i - 2) for i in range(1, n + 1)]
    print("계산된 항들:", terms)  # 디버깅용 출력
    total = sum(terms)
    return f"{total:.2f}"

print(series_sum(1))
print(series_sum(2))
print(series_sum(3))
print(series_sum(4))
    
    
    

