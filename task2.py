

def USD_to_UAH (amount : float, rate : float, fee_percantage = 0):
    return (amount * rate)*(1-fee_percantage/100)



def UAH_to_USD (amount : float, rate : float, fee_percantage = 0):
    return (amount / rate)*(1-fee_percantage/100)

print(UAH_to_USD(1000, 42))
print(USD_to_UAH(50, 44.5, 10))
