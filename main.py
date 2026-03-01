from utils.manual import manual
from utils.automat import automat


with open ("input.txt","r") as file:
    lines= file.readlines()
    v1=list(map(int,lines[0].strip().split()))
    v2=list(map(int,lines[1].strip().split()))

if __name__ == "__main__":

    print(manual(v1,v2))
    print(automat(v1,v2))