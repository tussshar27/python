# pattern 1:
# Frequency Counting
You are given a single string containing names of products sold, separated by spaces.
Write a Python program to find the most frequently sold product and return it along with its frequency.

If multiple products have the same highest frequency, return the one that comes first in alphabetical order.
Example 1:

Input:
sales = "Laptop Fridge AC Laptop Fridge Mobile Laptop" 
Output:
('Laptop', 3)
Explanation:
The input string contains 7 product names.
"Laptop" appears 3 times — more than any other product —
so the output is ('Laptop', 3).

code:
def get_most_selling_product(sales: str) -> tuple[str, int]:
    # write your code here
	products = sales.split(' ')
	dic = {}
	for d in products:
		if d in dic:
			dic[d] = dic[d] + 1
		else:
			dic[d] = 1
			
	max_value = max(dic.values())
	
	prod_key = [prod for prod, value in dic.items() if value == max_value]

	min_key = min(prod_key)

	return (min_key,max_value)

output:
('laptop', 3)
		
	
# pattern 2:
# remove duplicates, keep order



















