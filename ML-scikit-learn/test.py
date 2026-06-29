class ValidParenth:
    def __init__(self):
        pass

    def valid_parenth(self, inp):
        count = 0
        for n in inp:
            if n == "(":
                count += 1
            else:
                count -= 1
            
            if count < 0:
                return False
        if count == 0:
            return True
        return False
            
            