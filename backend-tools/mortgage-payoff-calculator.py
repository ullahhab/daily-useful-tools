from collections import defaultdict
def take_input(inputFor="", t='f'):
    while True:
        try:
            if t=='f':
                i = float(input(f'Please type {inputFor}: '))
            else:
                i = int(input(f'Please type {inputFor}: '))
            return i
        except Exception as e:
            print(f"invalid input for {inputFor}: e")

def calculate():
    global principalAmount, yearsLeft, monthlyPayments, escrow, interestRate
    for pay in multiplePaymentsdict[3]:
        principalAmount-=pay
    interestPaid = 0
    yearToMonths = int(yearsLeft*12)
    monthlyInterest = round(float(interestRate/12), 3)
    for month in range(1, yearToMonths):
        print(principalAmount)
        if month % 12 == 0 and multiplePaymentsdict[1]:
            for pay in multiplePaymentsdict[1]:
                principalAmount-=pay
        amountApplied = monthlyPayments-escrow-((principalAmount * monthlyInterest)/100)
        interestPaid += ((principalAmount * monthlyInterest)/100)
        principalAmount -= amountApplied
        for pay in multiplePaymentsdict[2]:
            principalAmount-=pay
        if principalAmount<=0:
            print(f"Total interest paid: {interestPaid}\n you will be done with payments in: {month//12} years and {(month%12)} months")
            return
    print(f"Total interest paid: {interestPaid}\n you will be done with payments in: {month//12} years and {(month%12)} months")
    return





if __name__=="__main__":
    yearsLeft = take_input(inputFor="total years left")
    monthlyPayments = take_input(inputFor="monthly payments")
    escrow = take_input(inputFor="escrow payments")
    principalAmount = take_input(inputFor="Principal amount")
    interestRate = take_input(inputFor="interest rate(APR)")
    MultipleOfExtraPayments = take_input(inputFor='type of different payments you can have multiple of payments type configured for (1) Yearly, (2) Monthly, (3)one time', t='i')
    multiplePaymentsdict = defaultdict(list)
    for i in range(MultipleOfExtraPayments):
        extraPrincipalPayment = take_input(inputFor="extra principal payment")
        typeOfPayment = take_input(inputFor="For yearly type (1), for montly (2), and for (3) one time")
        multiplePaymentsdict[typeOfPayment].append(extraPrincipalPayment)
    calculate()
    
    

