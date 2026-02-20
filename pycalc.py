def calc (n1 : float,op : str,n2 : float) :
    """
    Réalise un calcul simple entre deux nombres. 
    Retourne None si les entrées ne sont pas numériques ou si l'opération est invalide.
    """
    if not isinstance(n1, (int, float)) or not isinstance(n2, (int, float)):
        return None

    if op == "+" :
        return n1 + n2
    elif op == "-" :
        return n1 - n2
    elif op == "*" or op == "x" :
        return n1 * n2
    elif op == "/" :
        if n2 == 0 :
            return None
        else :
            return n1 / n2

    return None

assert calc(1,"+",2) == 3
assert calc(2,"-",1) == 1
assert calc(2,"*",4) == 8
assert calc(2,"x",4) == 8
assert calc(4,"/",2) == 2
assert calc(4,"/",0) == None
assert calc("chien","+","chat") == None
assert calc(2.5,"*",3) == 7.5
print("Test OK")