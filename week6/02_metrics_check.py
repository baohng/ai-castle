from metrics import first_rank, recall_at_k, reciprocal_rank

GOLD = ["house_key", "car_key"]

found1 = ["sock", "pen", "house_key", "coin", "phone"]
print("case 1:", first_rank(found1, GOLD), recall_at_k(found1, GOLD), round(reciprocal_rank(found1, GOLD), 3))

found2 = ["car_key", "sock", "pen", "coin", "house_key"]
print("case 2:", first_rank(found2, GOLD), recall_at_k(found2, GOLD), round(reciprocal_rank(found2, GOLD), 3))

try:
    print("case 3:", recall_at_k(found1,[]))
except ZeroDivisionError as e:
    print("case 3 - ZeroDivisionError:", e)

    
