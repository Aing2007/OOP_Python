def delete_minus(x):
    for row in x :
        if not(isinstance(row,list)):
            return "Need 2D List"
    result = [[n for n in row if isinstance(n,int) if n >= 0] 
              for row in x if isinstance(row,list)]
    return [n for n in result if len(n)>0]
#print(delete_minus([[1, -3, 2], [-8, "a"]]))