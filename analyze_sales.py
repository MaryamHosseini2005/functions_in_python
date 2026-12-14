def analyze_sales(price):
   total = 0
   count = len(price)
   max = price[0]
   min = price[0]
   for price in price :
      total += price
      if price > max:
         max = price
      if price < min :
         min = price

   avg = total/count
   return{
      total:"total",
      avg:"average",
      max:"your max price",
      min:"your min price"
   }


price_list = []
while True:
   price = int(input("Enter your price:"))
   if price == 0:
      break
   price_list.append(price)

result = analyze_sales(price_list)
print(result)