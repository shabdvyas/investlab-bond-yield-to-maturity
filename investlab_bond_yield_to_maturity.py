def bond_price(face, coupon_rate, years, ytm):
    coupon=face*coupon_rate
    return sum(coupon/(1+ytm)**t for t in range(1,years+1))+face/(1+ytm)**years
def yield_to_maturity(face, coupon_rate, years, market_price):
    lo,hi=-0.5,2.0
    for _ in range(200):
        mid=(lo+hi)/2
        if bond_price(face,coupon_rate,years,mid)>market_price: lo=mid
        else: hi=mid
    return (lo+hi)/2
def main():
    face,coupon,years,price=1000,0.07,10,940
    ytm=yield_to_maturity(face,coupon,years,price)
    print(f"Face Rs {face}, coupon {coupon*100:.0f}%, {years} yrs, market price Rs {price} (discount)")
    print(f"Yield to maturity: {ytm*100:.3f}%  | current yield: {face*coupon/price*100:.2f}%")
    print(f"Price check at that YTM: Rs {bond_price(face,coupon,years,ytm):,.2f}")
    assert abs(bond_price(face,coupon,years,ytm)-price)<0.01
    assert abs(bond_price(1000,0.07,10,0.07)-1000)<1e-6  # par when yield == coupon
if __name__=="__main__": main()
