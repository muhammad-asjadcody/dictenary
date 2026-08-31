test_dict = {"Codignal" : 2, "is" : 2, "car": 2, "mole": 2, "book": 8}
print("the original dictenary : " + str(test_dict))
k = 2
result = 0
for key in test_dict:
    if test_dict[key] == k:
        result = result + 1
print("frequenacy of K is :" + str(result))