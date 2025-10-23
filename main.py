def dec_to_bin_str(n: int) -> str:
    if n == 0:
        return "0"
    bits = []
    while n > 0:
        bits.append(str(n % 2))
        n //= 2
    return "".join(reversed(bits))


def bin_to_dec_str(n: str) -> str:
    if n == "0":
        return "0"
    
    q = 0
    s = 0
    
    for i in n[::-1]:
        s += int(i) * 2 ** q
        q += 1
    return s

def sum_bin_to_bin(n1: str, n2: str) -> str:
    if len(n1) != len(n2):
        if len(n1) > len(n2):
            n2 = '0'*(len(n1) - len(n2)) + n2
        else:
            n1 = '0'*(len(n2) - len(n1)) + n1
            
    num = ''
    t = 0
    
    for i in range(len(n1)-1,-1,-1):
        s = int(n1[i]) + int(n2[i]) + t
        if s > 1:
            q = s % 2
            t = s // 2
            num = str(q) + num
        else:
            t = 0
            num = str(s) + num
    return num

number_1 = input('Enter decimal number: ')
number_2 = input('Enter another decimal number: ')

print(bin_to_dec_str(sum_bin_to_bin(dec_to_bin_str(int(number_1)),dec_to_bin_str(int(number_2)))))

"""
BY ALI
"""
