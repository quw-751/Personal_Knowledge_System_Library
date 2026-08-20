def main():
    value = 1
    print(f'The value is {value}')
    change_value(value)
    print(f'Back in main, the value is {value}')

def change_value(arg):
    print(f'In change_value, the value is {arg}')
    arg = 2
    print(f'In change_value, the value is now {arg}')
    
main()