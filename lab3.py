amount = float(input("Enter purchase amount: Rs. "))
if amount < 0:
    print("Invalid amount")
else:
    if amount < 2000:
        rate = 5
    elif amount <= 5000:
        rate = 10
    else:
        rate = 15

    discount = amount * rate / 100
    after_discount = amount - discount
    payable = after_discount + gst

    print("Purchase amount: Rs.", amount)
    print("Discount:", rate, "% = Rs.", discount)
    print("Amount after discount: Rs.", after_discount)
    print("GST (5%): Rs.", gst)
    print("Final amount: Rs.", payable)
