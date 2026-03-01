while True:

    print('ENTER NUMBER:')
    input1 = int(input())
    print('ENTER SECOND NUMBER:')
    input2 = int(input())
    print('CHOOSE CALCULATION')
    print('1.MULTIPLICATION')
    print('2.Addition')
    print('3.substraction')
    print('4.division')

    calc = int(input())
    if calc == 1:
        print(f"the result is {input1 * input2}")
    elif calc == 2:
        print(f"the result is {input1 + input2}")
    elif calc == 3:
        print(f"the result is {input1-input2}")
    elif calc == 4:
        if input2 !=0:
            print(f"The result is {input1/input2}")
        else:
            print("you cannot divide by zero !")
    else:
        print("please choose a valid number!")
    print(' do you want to calculate again (yes/no)?')
    answer = input()
    if answer.lower() == "no":
        print(" Thank you for using my application")
        break   
