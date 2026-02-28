def company():
    """finding the list of companies I invested in"""
    company_roster = ["Apple", "Tesla", "Boeing", "Meta", "Amazon", "Walt Disney", "Microsoft", "NVIDIA", "Walmart", "Netflix", "Super Micro", "American Express", "Coca-Cola", "Nike", "Visa"]
    company_list = []
    for name in company_roster:
        invest = input(f"Did you invest in {name} ")
        if invest == "y":
            company_list.append(name)
    return company_list   
    
def price1(company_list, past_price):
    """finding the past stock prices of each company"""
    past_price = {"Apple": 179.66, "Tesla": 202.64, "Meta": 505.95, "Amazon": 175.35, "Microsoft": 406.22, "NVIDIA": 87.53, "Netflix": 604.82, "Super Micro": 114.00, "Coca-Cola": 59.52, "Nike": 99.16}
    for firm in company_list:
        print(f"The stock price of {firm} on February 24, 2024 is ${past_price[firm] : .2f}")

def price2(company_list, current_price):
    """finding the current stock prices of each company"""
    current_price = {"Apple": 247.10, "Tesla": 330.53, "Meta": 657.50, "Amazon": 212.80, "Microsoft": 397.90, "NVIDIA": 126.63, "Netflix": 977.24, "Super Micro": 45.54, "Coca-Cola": 71.49, "Nike": 81.72}
    for firm in company_list:
        print(f"The stock price of {firm} on February 24, 2025 is ${current_price[firm] : .2f}")        

def return_on_investment(company_list, price_after, price_before):
    """Assume I bought 10 stocks equally"""
    for i in range(10):
       price_after = (247.10, 330.53, 657.50, 212.80, 397.90, 126.63, 977.24, 45.54, 71.49, 81.72)
       price_before = (179.66, 202.64, 505.95, 175.35, 406.22, 87.53, 604.82, 114, 59.52, 99.16)
       return_on_investment = (price_after[i] * 10) / (price_before[i] * 10) * 100 - 100
       print(f"The return on investment of {company_list[i]} is {return_on_investment : .2f}%")  
    
def conditional(company_list, price_now, price_before):    
    """changing current prices of stocks and check their return on investment"""
    new_roi = []
    price_now = (213.49, 249.98, 607.60, 197.95, 388.56, 121.67, 918.00, 42.17, 69.16, 71.66)
    price_before = (179.66, 202.64, 505.95, 175.35, 406.22, 87.53, 604.82, 114, 59.52, 99.16)
    for i in range(len(price_now)):
        new_roi += [(price_now[i] * 10) / (price_before[i] * 10) * 100 - 100]
    chosen_companies = company_list[0 : 5]
    if chosen_companies == company_list[0 : 5]:
        for company in chosen_companies:
            new_index = company_list.index(company)
            print(f"chosen {company}'s return on investment is {new_roi[new_index] : .2f}%")        

def slicing(price_after, price_before, company_list): 
    """pick several companies and check their return on investment"""
    roi = []
    for name in range(10):
        price_after = (247.10, 330.53, 657.50, 212.80, 397.90, 126.63, 977.24, 45.54, 71.49, 81.72)
        price_before = (179.66, 202.64, 505.95, 175.35, 406.22, 87.53, 604.82, 114, 59.52, 99.16)
        roi += [(price_after[name] * 10) / (price_before[name] * 10) * 100 - 100]    
    selected_companies = company_list[2 : 8 : 2]
    for company in selected_companies:
        index = company_list.index(company)
        print(f"{company}'s return on investment is {roi[index] : .2f}%")

def main():
    past_price = {"Apple": 179.66, "Tesla": 202.64, "Meta": 505.95, "Amazon": 175.35, "Microsoft": 406.22, "NVIDIA": 87.53, "Netflix": 604.82, "Super Micro": 114.00, "Coca-Cola": 59.52, "Nike": 99.16}
    current_price = {"Apple": 247.10, "Tesla": 330.53, "Meta": 657.50, "Amazon": 212.80, "Microsoft": 397.90, "NVIDIA": 126.63, "Netflix": 977.24, "Super Micro": 45.54, "Coca-Cola": 71.49, "Nike": 81.72}
    price_after = (247.10, 330.53, 657.50, 212.80, 397.90, 126.63, 977.24, 45.54, 71.49, 81.72)
    price_before = (179.66, 202.64, 505.95, 175.35, 406.22, 87.53, 604.82, 114, 59.52, 99.16)
    price_now = (213.49, 249.98, 607.60, 197.95, 388.56, 121.67, 918.00, 42.17, 69.16, 71.66)
    company_list = company()
    print("My investment list:", company_list)
    price1(company_list, past_price)
    price2(company_list, current_price)
    return_on_investment(company_list, price_after, price_before)
    conditional(company_list, price_now, price_before)
    slicing(price_after, price_before, company_list)

main()   
        



    
    






    
        




       