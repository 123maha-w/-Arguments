def cube(num):
    return num * num * num

num = 5 
print(f"the cube of {num} is {cube(num)}")

def by_three(number):
    if number %3 ==0:
        return cube (number)
    else:
        return False
    
print(by_three(9))
print(by_three(4))