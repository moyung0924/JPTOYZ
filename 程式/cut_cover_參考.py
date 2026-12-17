from PIL import Image
from rembg import remove,new_session
S=new_session('birefnet-general-lite')
C={'luffy':('g000',(115,10,660,650)),'poke':('g010',(330,170,770,640)),'pooh':('g054',(120,420,440,850)),'tigger':('g054',(640,380,1000,850)),'gundam':('g082',(320,180,690,800)),'sakaban':('g087',(136,110,355,355)),'tako':('g086',(255,90,570,440)),
'jiba':('p074',(20,200,395,860)),'sanrio':('p031',(30,440,1010,868)),'bread':('p015',(380,160,670,470)),'yoshi':('p072',(260,420,560,868)),'shanks':('p001',(270,85,520,625)),'white':('p001',(40,70,300,625)),'ray':('p026',(120,200,900,720))}
import sys,os
for n,(f,b) in C.items():
    p='five/'+f+('.jpg' if f[0]=='g' else '.png');a=Image.open(p).convert('RGB').crop(b);k=800/max(a.size);a=a.resize((int(a.width*k),int(a.height*k)),Image.LANCZOS);r=remove(a,session=S);bb=r.getbbox();r.crop(bb).save(f'five/c_{n}.png')
W=Image.new('RGB',(7*260,2*270),(90,200,120))
for j,n in enumerate(C): a=Image.open(f'five/c_{n}.png');a.thumbnail((250,260));W.paste(a,(j%7*260,j//7*270),a)
W.save('cc.jpg')
