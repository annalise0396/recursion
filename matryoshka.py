def open_doll(doll):
    if doll["inner_doll"] is None: #no inner doll
        print(doll["size"]) #print the current doll's size
    else:
        open_doll(doll["inner_doll"]) #otherwise open the inner doll


doll_one = {
    "size": 5,
    "inner_doll": None
}

doll_two = {
    "size": 12,
    "inner_doll": {
        "size": 7,
        "inner_doll": None
    }
}

doll_three = {
    "size": 20,
    "inner_doll": {
        "size": 15,
        "inner_doll": {
            "size": 10,
            "inner_doll": {
                "size": 3,
                "inner_doll": None
            }
        }
    }
}

open_doll(doll_one)   
open_doll(doll_two)   
open_doll(doll_three) 

