sqr = lambda x: x * x 

try:
    sqr_list = []

    for i in range(1, 21):
        sqr_list.append(sqr(i))

    print("Square of Numbers :", sqr_list)
    print("\nEven Squares :")

    for num in sqr_list:
        if(num % 2 == 0):
            print(num)

except Exception as e:
    print("Error :", e)