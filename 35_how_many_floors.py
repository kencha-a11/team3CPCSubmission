def countFloors(str_count):
    list_sum = 0
    space_count = 1
    full_path = ''
    
    if str_count[0] == " ": full_path += '0'
    
    str_num = '' # string
    for index in range(len(str_count)): # 012345678
        # print(f'MAIN index [{index}] value [{str_count[index]}]')
        
        
        if str_count[index] == ' ':
            list_sum += int(str_num)
            full_path += '->' + str_num
            str_num = ''
        elif len(str_count) - 1 == index:  
            list_sum += int(str_count[index])
        else: str_num += str_count[index]
        
        print(f"list sum {list_sum} str_num {str_num}")
    

                    
    for i in range(len(str_count)):
        if str_count[i] == " ":
            space_count += 1
            
            
    # print(f'SPACE count: [{space_count}]')  
    print(f'PATH: {full_path}')
    print(f'TOTAL distance traveled: {list_sum + space_count} floors')

                        
# str_floor = str(input('Enter the floor requests in order (separated by space): '))
str_floor = '10 24 5 2 1'
countFloors(str_floor)

        
