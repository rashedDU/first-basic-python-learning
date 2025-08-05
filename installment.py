# # product price, interest and installemnt

product_price = float(input("Product Price: "))
interest_rate = float(input("Rate of Interest: "))
n_install = int(input("Number of Installment: "))

# num_inst = [ ]
# for i in range(n_install):
#     i += 1
#     num_inst.insert(1, i)
#     # print(num_inst)
# rest_num_inst = len(num_inst)
# #print(len(num_inst))

interest = (product_price * interest_rate) / 100

t_price = product_price + interest

per_month = t_price // n_install

print(f'Product Price: {product_price}')
print(f'Total Product Price: {t_price}')
print(f'Per Month to Pay Amount: {per_month}')

while True:

    pay_install = int(input('Number Of Installment: '))
    pay_amount = float(input('Monthly Pay Amount: '))


    if pay_install >= 1:
        #num_inst.remove(pay_install)
        x = n_install - pay_install
    else: 
        break
    print(f'Your Remain Installmnt: {x}')

    # rest_amount = t_price - pay_amount
    # print(f'Remain Installment: {rest_inst} and Remain Amount: {rest_amount}')

