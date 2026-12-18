def ten_div(x):
    try:
        return 10/x
    except:
        return "예외가 발생했습니다."

print(ten_div(2))
print(ten_div(0))

"""
ValueError        → 값이 잘못됨
TypeError         → 타입이 잘못됨
IndexError        → 인덱스가 잘못됨
KeyError          → 키가 없음
NameError         → 이름이 없음
AttributeError    → 속성이 없음
FileNotFoundError → 파일이 없음
PermissionError   → 권한이 없음
ZeroDivisionError → 0으로 나눔
MemoryError       → 메모리 부족    
"""