import json,re
old=open('tools/old.html').read()
k=old.index('CR:{');CR,_=json.JSONDecoder().raw_decode(old[k+3:])
i=old.index('const MSG_PADRAO=`')+len('const MSG_PADRAO=`');j=old.index('`',i);MSG=old[i:j]
PROD=['Kit Sérum Cílios + Antifrizz','Prohairin (cílios)','Antifrizz 8ml','Gel Fixador','Sabonete p/ Cílios','Sabonete Antiacne','Kit Gel Brow + Sérum','Kit 2 Séruns + Gel','Antifoliculite','Creme 180g','Kit 3x Antifrizz','Creme Corporal 200ml']
def parse(s):
    d={}
    for t in s.split():
        u,p=t.split(':');d[u]=[int(x) for x in p.split(',')]
    return d
V=parse("nandinhalz:5,2,1,3 antoniamurilolaiza:5 grandejota:8 vick.indica:3 rosielyferraz_:3,2,1 thaizarayanne1:1,3,5,2 dayane.ramos92:2,5,3 bruna.charme.shop:5 eugislaine9:3,2,5,1 dailyleandraa:3 jucamils:1,3 n0vember8th:3,5 milenasantosfh:5 belinha__nv:3 nathysouza068:5,3,1,2 alexiaaugustyn2:5,3,2,1 renatamello261:5 kat.liry:3 acasadagisa:5,2,1,3 antunesamaanda:2 tavaresvamanda:1 bybah.official:1 joymoraisss:2 ludmilarosa.shopcreators:1 lardabiah_:1 felavinas:3 brunasssmaranhao:3 gleeiceeofcc:3,1,4 debora_dascalakis:3 dayeonlive:4,5,1 flavia.cunha__:3,1 chrysoliveiiraa:1 anirosso0:1,3,4,2,5 luciana.mendes.vr:4,1,3")
T=parse("vitrinedaaylaa:8,5")
Ch=parse("napraticaof:8 manugontijo22:2,3 sophiescreator:5 milaprado26:2,1,5 vitrineisaa:3,8,1 railansoares.rs:8 fernandomultimarca:8 visual_shopp:8 john.sert:8 lojaviral12:8 thiago_tiktokshop:8 wesleyexpert:8 esterecomenda:3,5,2,1 paolacarvalhotiktokshop:3 daniellesousa632:1,5,2 ladytada:3,5,1,2 thatypaglioni:1,5,3 alineteixeiraa0292:2 mari_pinheiro_lemos:1 luanavargasf:3,1,5,2 santaloshop:3 gamazutticreator:5 ondudanny:3,1,2,5 rosielyferraz_:5 bruna.charme.shop:3,1 achadinhosmybaby:5,1,3 bemditoeh:1,5,3,2 angelmonteiro19:2 jucamils:5 milenasantosfh:3,1,2 anaaaninha_:5 brenysilva1:3 bellashopeviana26:2 iaracore:5,3,2,1 fabi.recomenda:7 nandaaasts:3,2,5,1 danubiavenancio:5,2,3,1 caroline.figueire58:2,5,1,3 lethyindica_:1 nixss_m:6")
ORD={'nixss_m':'18/11','lethyindica_':'18/11','acasadagisa':'18/11','kat.liry':'18/11','caroline.figueire58':'18/11','danubiavenancio':'18/11','nandaaasts':'18/11','iaracore':'18/11','renatamello261':'18/11','alexiaaugustyn2':'18/11','nathysouza068':'18/11','brenysilva1':'18/11','anaaaninha_':'18/11','milenasantosfh':'18/11','n0vember8th':'18/11','jucamils':'18/11','dailyleandraa':'18/11','bemditoeh':'18/11','eugislaine9':'18/11','achadinhosmybaby':'18/11','bruna.charme.shop':'19/11','dayane.ramos92':'19/11','thaizarayanne1':'19/11','rosielyferraz_':'19/11','ondudanny':'19/11','gamazutticreator':'19/11','santaloshop':'19/11','luanavargasf':'19/11','mari_pinheiro_lemos':'20/11','thatypaglioni':'20/11','ladytada':'20/11','daniellesousa632':'21/11','esterecomenda':'21/11','vitrineisaa':'25/11','thiago_tiktokshop':'25/11','bellashopeviana26':'25/11','wesleyexpert':'25/11','fabi.recomenda':'25/11','angelmonteiro19':'25/11','vick.indica':'25/11','belinha__nv':'25/11'}
L="2026-11-30T23:59:59-03:00";H="2026-12-01T23:59:59-03:00"
# [creator, produto, criado, prazo, prazo lido no TikTok(1/0), nota]
S=[["eu_vitoriabraz","Antifoliculite","2026-12-01T14:36","2026-12-03T23:59:59-03:00",1,"Prazo estourado. Cancelamento automático em ~1 dia 5 h (lido 08/12 às 16:05)"],["robson.recomenda","Antifoliculite","2026-12-01T14:41","2026-12-03T23:59:59-03:00",1,"Prazo estourado. Cancelamento automático em ~1 dia 5 h (lido 08/12 às 16:05)"]]
NAO=[["clau_achadinhoos","Sabonete Antiacne","Aprovada por engano em 01/12. Decisão: deixar o pedido cancelar sozinho (prazo de envio 03/12, cancelamento automático 09/12)."],["vitrinedaaylaa","Gel Fixador","Aprovada por engano em 01/12. Decisão: deixar o pedido cancelar sozinho (cancelamento automático em 09/12)."],["sarahhhonorato","Prohairin, Sabonete Antiacne, Gel Fixador","Aprovada e cancelada sem envio. Convite Leva2 encerrado em 01/12; se ela responder, precisa pedir a amostra de novo."]]
users=set(V)|set(parse('eugislaine9:1 kat.liry:1 antunesamaanda:0 tavaresvamanda:1 bybah.official:1 joymoraisss:2 ludmilarosa.shopcreators:1 lardabiah_:1 felavinas:3 brunasssmaranhao:3 gleeiceeofcc:3 debora_dascalakis:3 dayeonlive:4 flavia.cunha__:3 chrysoliveiiraa:1 anirosso0:1 luciana.mendes.vr:4'))|set(T)|set(Ch)|{x[0] for x in S}|{x[0] for x in NAO}
cr={u:{kk:CR.get(u,{}).get(kk,'') for kk in ['n','c','d','cu','g','i']} for u in users}
newcr={'clau_achadinhoos':('Clau Souza','Moda feminina e roupas íntimas','3,1 mil, Feminino 74%, 45-54','93.69%','R$ 32.851,14','560'),'eu_vitoriabraz':('Vitória Braz','Esportes e atividades ao ar livre','2,3 mil, Feminino 75%, 25-34','96.43%','R$ 582,02','6'),'nandinhalz':('Fernanda | Shop Creator','Artigos para casa','6,7 mil, Feminino 54%, 25-34','95.54%','R$ 154.017,73','3,4 mil'),'napraticaof':('napraticaof','Telefones e eletrônicos','4 mil, Masculino 48%, 35-44','75.86%','R$ 273.973,49','757'),'manugontijo22':('manugontijo22','Beleza e cuidados pessoais','9,3 mil, Feminino 85%, 25-34','50.00%','R$ 8.509,02','34'),'sophiescreator':('Sophies Creator','Beleza e cuidados pessoais','12,5 mil, Feminino 71%, 35-44','77.27%','R$ 5.673,34','190'),'milaprado26':('Mila Prado ✨️','Moda feminina e roupas íntimas','37,2 mil, Feminino 68%, 55+','22.50%','R$ 16.182,36','260'),'robson.recomenda':('Robson Recomenda','Melhorias para o lar','14,3 mil, Masculino 51%, 45-54','91.63%','R$ 80.094,39','956')}
for u,v in newcr.items():
    if u in cr and not cr[u]['n']: cr[u]=dict(zip(['n','c','d','cu','g','i'],v))
    elif u in cr: pass
for u in cr:
    if not cr[u]['n'] and u in CR: cr[u]['n']=CR[u].get('n','')
VID=json.load(open('tools/vid.json'))
NEW={'antoniamurilolaiza','grandejota','vick.indica','bruna.charme.shop','dailyleandraa','jucamils','belinha__nv','renatamello261','alexiaaugustyn2','nandinhalz','milenasantosfh'}
VOLD={u:p for u,p in V.items() if u not in NEW}
V={u:p for u,p in V.items() if u in NEW}
SD=json.load(open('tools/seed.json'))
SALES=dict(since='03/11',read='07/12 12:35',prog=0,o=[dict(d='08/11',c='valpetrin',v=69.9,st='liquidado'),dict(d='01/12',c='brazil.operations',v=69.9,st='pendente')])
DATA=dict(SALES=SALES,SD=SD,VID=VID,VOLD=VOLD,V=V,T=T,C=Ch,ORD=ORD,S=S,NAO=NAO,CR=cr,PROD=PROD)
tpl=open('tools/tpl.html').read()
out=tpl.replace('/*DATA*/','const D='+json.dumps(DATA,ensure_ascii=False,separators=(',',':'))+';').replace('/*MSG*/','const MSG='+json.dumps(MSG,ensure_ascii=False)+';').replace('__STAMP__','08/12/2026 16:10')
open('index.html','w').write(out)
print(len(out),len(users),'sem nome:',[u for u in cr if not cr[u]['n']])
