d = int(input('digite o ano que você: '))
r = (2025 - d)

if r <= 9:
    print(f'\033[1mMIRIM\033 sua idade é {r}')
elif r <= 14:
    print(f'\033[1mINFANTIL\033[m sua idade é {r}')
elif r <= 19:
    print(f'\033[1mJUNIOR\033[m sua idade é {r}')
elif r <= 20:
    print(f'\033[1mSÊNIOR\033[m sua idade é {r}')
else:
    print(f'\033[1mMASTER\033[m sua idade é {r}')