import sys,re
for i in sys.argv[1:]:
    t=open(f'/home/claude/public-domain-gallery/data/wiki/{i}.txt').read()
    t=re.split(r'\n== (References|External links|See also|Further reading|Notes|Sources|Bibliography) ==',t)[0]
    t=re.sub(r'\n+',' \n',t)
    print('=====',i);print(t[:2600])
