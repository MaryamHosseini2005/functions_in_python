def calculate_price(price,discount):
  discount = discount/100
  total = price*discount
  total = price-total
  return total




user_price = float(input("Enter your price:"))
discount = float(input("Enter your discount:"))
result = calculate_price(user_price,discount)
print(result)











