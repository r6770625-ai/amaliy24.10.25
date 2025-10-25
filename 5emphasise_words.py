def emphasise(s):
    words = s.split()     
    result = []           

    for w in words:       
        first = w[0].upper()   
        rest = w[1:].lower() 
        new_word = first + rest  
        
        result.append(new_word) 

    return " ".join(result)     




print(emphasise("hello world"))

print(emphasise("GOOD MORNING"))      

print(emphasise("99 red balloons!"))  
