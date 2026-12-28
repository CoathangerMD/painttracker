# Builds units.json from github.com/MegaMek/mm-data plus BV and PV worked out by MegaMek itself (CalcBV.java): python3 -I build_units.py <mekfiles> <points.tsv> <out>
import sys,re,json,pathlib,collections
root,pts,out=pathlib.Path(sys.argv[1]),{l.split('\t')[0]:l.rstrip('\n').split('\t')[1:] for l in open(sys.argv[2],encoding='utf-8')},sys.argv[3];U={};bad=[];types=collections.Counter();mot=collections.Counter();cfgs=collections.Counter()
tech=lambda s:'M' if 'mixed' in s.lower() else 'C' if 'clan' in s.lower() else 'I'
for d in('meks','vehicles','battlearmor','infantry'):
  for f in sorted((root/d).rglob('*')):
    if f.suffix.lower() not in('.mtf','.blk'):continue
    t=f.read_text('utf-8',errors='replace').replace('\r','')
    kv=lambda k:(re.search(r'^'+re.escape(k)+r'[ \t]*:[ \t]*(.*?)[ \t]*$',t,re.I|re.M) or ['',''])[1]
    bk=lambda k:(re.search(r'<'+re.escape(k)+r'>\s*(.*?)\s*</'+re.escape(k)+'>',t,re.I|re.S) or ['',''])[1]
    if d=='meks':
      n,a,m,w,y,te,ro=kv('chassis'),kv('clanname'),kv('model'),kv('mass'),kv('era'),kv('techbase'),kv('role');cfg=kv('config');cfgs[cfg]+=1
      c='mech';om=re.search('omni',cfg,re.I);k=('T' if om else 't') if re.search('tripod',cfg,re.I) else 'q' if re.search('quad',cfg,re.I) else 'o' if om else ''
      if a:n,a=a,n
    else:
      n,a,m,w,y,te,ro=bk('Name'),bk('clanname'),bk('Model'),bk('tonnage'),bk('year'),bk('type'),bk('role');ut=bk('UnitType');types[d+':'+ut]+=1;mo=bk('motion_type').lower();mot[d+':'+mo]+=1
      if ut=='GunEmplacement':continue
      c={'vehicles':'veh','battlearmor':'ba','infantry':'inf'}[d];k=''
      if c=='veh':k='v' if 'vtol' in mo or 'VTOL' in ut else 'h' if 'hover' in mo or 'wige' in mo else 'n' if mo in('naval','hydrofoil','submarine') else ''
      if c=='ba':m=re.sub(r'\s*\((?:Sqd|Squad)\s*(\d)\)',r' (Squad of \1)',m,flags=re.I).strip()
      if c in('ba','inf'):w=''
    if not n:bad.append(str(f));continue
    if a==n:a=''
    try:w=round(float(w),2);w=int(w) if w==int(w) else w
    except:w=None
    y=int(y) if y.isdigit() else None
    bv,pv,p8=pts[str(f.relative_to(root))];k=p8 or k
    key=(c,n.lower(),m.lower())
    if key in U and (U[key][5] or 9999)<=(y or 9999):continue
    U[key]=[n,a,m,c,w,y,tech(te),'' if ro.lower() in('undetermined','none') else ro.title(),k,int(bv),int(pv)]
L=sorted(U.values(),key=lambda u:(u[0].lower(),u[2].lower()))
open(out,'w').write('[\n'+',\n'.join(json.dumps(u,ensure_ascii=False,separators=(',',':')) for u in L)+'\n]\n')
print(len(L),collections.Counter(u[3] for u in L),'chassis',len({(u[3],u[0]) for u in L}),'bad',bad[:5]);print(types);print(mot);print(cfgs)
print('no year',sum(u[5] is None for u in L),'no tons mech/veh',[u for u in L if u[4] is None and u[3] in('mech','veh')][:5])
