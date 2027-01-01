from time import sleep

print('contagem regressiva!')
for i in range(10, -1, -1):
    print("{}!".format(i))
    sleep(1)
print('boom!!!')
