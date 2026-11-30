import json as J,os,re,difflib as D
T=lambda s:re.findall('[a-z0-9]+',s.lower())
P='/input/';O='/output/';I=os.listdir(P)[0]
d=J.load(open(P+I));r=d['request']
Q=[t for t in T(r['query'])if t!='on'];Q*=r['budget'].get('maxBeliefs',9)>2
k=[];U=[]
for i,e in enumerate(d['events']):
 g=e['attributes'].get
 if e['role']<'u'and not(g('pinned')or g('superseded_by'))and g('type',' ')[:1]!='o'and(g('scope')or' ')[0]in r['scope']:
  C=g('canonical_name','').split('_');L=[*map(T,g('aliases',[]))];N=C+sum(L,[]);f=any(set(t)<=set(Q)for t in L);s=0
  for x in Q:
   if x in N:s+=2;f|=x in C
   elif D.get_close_matches(x,N,1,.85):s+=1.4;f=1
  if s:k+=[(-s,i,e['id'],f)]
 elif e['role']>'f':U+=[e['id']]
o=[]
if k and min(k)[3]:o=[x[2]for x in k]
elif'city'in Q and U:o=U[:1]
os.makedirs(O,0o777,1)
J.dump(o,open(O+I[:-2]+'out','w'))
