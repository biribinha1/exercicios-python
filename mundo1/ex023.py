def res_int(n:int):
    print('='*20)
    while n > 0:
        print(n % 10)
        n = n // 10
    print('=' * 20)

def res_str(n:str):
    #so funciona qnd tem 4 digitos
    #o guanabara n ensinou laços de repetição ainda
    print('=' * 20)
    print(n[0])
    print(n[1])
    print(n[2])
    print(n[3])
    print('=' * 20)

n_int = 1834
n_str = '834'
res_int(n_int)
#res_str(n_str)