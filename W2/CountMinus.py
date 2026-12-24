def count_minus(text):
    if isinstance(text,str):
        return len([x for x in text.split() 
            if x[0] == "-" and x[1:].isdigit() 
            and x[1:].isascii() and int(x) < 0])
    else:
        return "Wrong Data type"