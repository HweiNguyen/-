
def next_string(s):
    s = list(s)
    i = len(s) - 1
    
    while i >= 0:
        if s[i] == 'a':
            s[i] = 'b'
            return ''.join(s)
        elif s[i] == 'b':
            s[i] = 'c'
            return ''.join(s)
        else: 
            s[i] = 'a'
            i -= 1
    
    return 'a' * len(s)

def previous_string(s):
    s = list(s)
    i = len(s) - 1
    
    while i >= 0:
        if s[i] == 'c':
            s[i] = 'b'
            return ''.join(s)
        elif s[i] == 'b':
            s[i] = 'a'
            return ''.join(s)
        else: 
            s[i] = 'c'
            i -= 1
    
    return 'c' * len(s)


def count_after(s):
    n = len(s)
    value = 0
    
    for ch in s:
        value *= 3
        if ch == 'b':
            value += 1
        elif ch == 'c':
            value += 2
    
    total = 3 ** n
    return total - value - 1


def count_contains(n, sub):
    result = 0
    
    def generate(curr):
        nonlocal result
        
        if len(curr) == n:
            if sub in curr:
                result += 1
            return
        
        for ch in ['a', 'b', 'c']:
            generate(curr + ch)
    
    generate("")
    return result

def main():
    while True:
        print("Next string")
        print("Previous string")
        print("Count strings after s")
        print("Count strings length n containing s")
        print("Exit")
        
        choice = input("Choose: ")
        
        if choice == '1':
            s = input("Enter string: ")
            print("Next:", next_string(s))
        
        elif choice == '2':
            s = input("Enter string: ")
            print("Previous:", previous_string(s))
        
        elif choice == '3':
            s = input("Enter string: ")
            print("Count after:", count_after(s))
        
        elif choice == '4':
            n = int(input("Enter n: "))
            sub = input("Enter substring s: ")
            print("Result:", count_contains(n, sub))
        
        elif choice == '0':
            print("Bye!")
            break
        
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()