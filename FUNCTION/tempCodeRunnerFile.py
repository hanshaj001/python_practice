def natural_num(num):
 
    if(num == 0):
       print(num)
    return natural_num(num-1)
natural_num(5)