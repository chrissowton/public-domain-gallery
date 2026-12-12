import sys,re
n=int(sys.argv[1])
for i in sys.argv[2:]:
    t=open(f'data/wiki/{i}.txt',encoding='utf-8').read()
    t=re.sub(r'\n{2,}','\n',t)
    t=re.sub(r'== (References|External links|See also|Notes|Further reading|Sources|Bibliography).*','',t,flags=re.S)
    print('=====',i,len(t));print(t[:n])
