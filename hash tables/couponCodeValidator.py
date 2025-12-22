def validateCoupons(code:list[str], businessLine:list[str], isActive:list[bool]):
    my_dict = {}
    businessLineList = ["electronics", "grocery", "pharmacy", "restaurant"]
    validCoupons = []
    #VALIDATE coupon
    for i in range(len(code)):
        if((code[i].isalnum() or "_" in code[i]) and isActive[i]==True):
            #GROUPING with hash tables
            my_dict.setdefault(businessLine[i], []).append(code[i])
    
    #RETRIVE hash and SORT by businessLine
    for i in range(len(businessLineList)):
        if businessLineList[i] in my_dict:
            validCoupons.extend(sorted(my_dict.get(businessLineList[i])))
    
    print(validCoupons)
         
     
code = ["SAVE20","","PHARMA5","SAVE@20","SAVE25"]
businessLine = ["restaurant","grocery","pharmacy","restaurant","restaurant"]
isActive = [True,True,True,True,True]

validateCoupons(code, businessLine, isActive)