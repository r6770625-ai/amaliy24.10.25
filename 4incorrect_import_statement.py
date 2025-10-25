def fix_import(s):
    
    parts = s.split()              
    obj = parts[1]                 
    module = parts[3]              
    return f"from {module} import {obj}"


print(fix_import("import object from module_name"))


print(fix_import("import randint from random"))


print(fix_import("import pi from math"))

