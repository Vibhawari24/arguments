def total_calc(total_amt,tip_perc):
    total=total_amt*(1+0.01*tip_perc)
    total=round(total,2)
    print("please pay ",total)
total_calc(150,20)
