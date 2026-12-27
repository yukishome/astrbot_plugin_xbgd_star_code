"""维护时运行一次，在安装 Noto Sans CJK 的环境中生成本地配方图。"""
import math
from PIL import Image,ImageDraw,ImageFont
from flowers import DATA,ROOT
ROOT.mkdir(exist_ok=True)
ink='#193D37'
def text(x,y,s,size=32,c=ink,b=False,anchor='mm'):
    weight='Bold' if b else 'Regular'
    font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-'+weight+'.ttc',size,index=2)
    draw.text((x,y),s,fill=c,font=font,anchor=anchor)
def bloom(x,y,r,color):
    for i in range(6):
        a=i*math.pi/3
        u,v=x+r*math.cos(a),y+r*math.sin(a)
        draw.ellipse((u-r*.76,v-r*.76,u+r*.76,v+r*.76),fill=color)
    draw.ellipse((x-r*.7,y-r*.7,x+r*.7,y+r*.7),fill='#FFC864')
for family,rows in list(DATA.items())+[('总览',[])]:
    h=456+len(rows)*152 if rows else 1010
    im=Image.new('RGB',(1160,h),'#F5F3E9')
    draw=ImageDraw.Draw(im)
    draw.rounded_rectangle((28,24,1132,204),38,fill='#184F44')
    text(81,73,'星 布 谷 地    /    花 卉 手 册',26,'#BCDFCE',True,'lm')
    text(78,140,family+'  ·  杂交配方' if rows else '花卉杂交指南',55,'#FFF8DF',True,'lm')
    bloom(998,112,39,'#FFCFB8')
    bloom(1075,68,13,'#DCF0BA')
    if rows:
        for x,label in [(180,'亲本一'),(510,'亲本二'),(916,'可能获得')]:
            text(x,251,label,28,'#547267')
        for i,(child,a,b,g) in enumerate(rows):
            y=364+i*152
            draw.rounded_rectangle((30,y-68,1130,y+68),22,fill='white')
            bg,fg={'蓝色':('#E3F2FA','#29608B'),'紫色':('#F0E6FA','#784797'),'金色':('#FFEBC1','#865714')}[g]
            draw.rounded_rectangle((726,y-62,1124,y+62),20,fill=bg)
            text(180,y,a,35,b=True);text(345,y,'+',44,'#679489')
            text(510,y,b,35,b=True);text(693,y,'→',38,'#679489')
            text(925,y-23,child,37,fg,True)
            text(925,y+27,g+'品质  ·  '+('自交' if a==b else '杂交'),23,fg)
    else:
        text(54,265,'群里 @机器人 + 花名，例如「黑绒月季怎么配」',34,b=True,anchor='lm')
        for i,name in enumerate(DATA):
            x,y=40+364*(i%3),329+98*(i//3)
            draw.rounded_rectangle((x,y,x+347,y+84),21,fill='white')
            bloom(x+44,y+42,14,['#F5BAA8','#B8D7F1','#CFBCE9'][i%3])
            text(x+82,y+42,name,32,b=True,anchor='lm')
    text(54,h-115,'同种成熟花横、竖或斜向相邻，周围留空，浇水后有机会长出新花。',29,b=True,anchor='lm')
    text(54,h-54,'同名亲本需要两株  ·  配方参考星布谷地 BWIKI  ·  非官方整理',24,'#587369',anchor='lm')
    im.save(ROOT/(family+'.png'))
