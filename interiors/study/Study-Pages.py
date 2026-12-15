# -*- coding: utf-8 -*-
"""Recreate the comparison booklet from the three original Blender plates,
the archive views and the font files in 04-Source. No outside images.
python Study-Pages.py MY_COPY.pdf   (Python 3.10+, ReportLab, Pillow)
"""
import argparse
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab import rl_config
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth as width
rl_config.useA85=False
ROOT=Path(__file__).resolve().parent
ARCHIVE='https://tehne.com/event/arhivsyachina/arhitektura-dvorca-sovetov-1939'
REFERENCE='https://x.com/sharifshameem/status/2131470229683548483'
W,H=960.,790.
MARGIN=31.
PAGES=[
 ('A-Gallery.jpg','34.jpg','D4    /    ОБХОД МАЛОГО ЗАЛА',
  'Над веерной лестницей','1,63 м    /    28,5 мм',
  'В Сутро на восьмой секунде взгляд проходит над поручнем к дальним окнам. Здесь перила тоже близко. Чуть дальше, у колонны, беседуют двое. От них взгляд уходит вправо, за изгиб галереи. Для сравнения: на снимке 34 камера стоит с другой стороны колоннады.',
  'Эскизы Малого зала    /    118', 'Sutro Baths    /    00:08'),
 ('B-Marble.jpg','12.jpg','B1    /    ЗАЛ КОНСТИТУЦИИ',
  'Свет между пилонами','1,54 м    /    32,7 мм',
  'В наружном фильме Дворца в 00:23 начинается проход вдоль пилонов. Здесь вместо движения камеры длину зала показывают полосы света на полу. Два ряда опор и золотистый мрамор описал Гельфрейх. Рисунок теней и время суток выбраны для этой пробы.',
  'Главное фойе    /    115–116', 'Sutro Baths    /    00:25'),
 ('C-Office.jpg','83.jpg','J2    /    СЕКРЕТАРИАТ',
  'На уровне стола','1,53 м    /    31,1 мм',
  'В Сутро камера опускается почти к воде. Здесь передний план занимает стол: по лампе и клавишам легко оценить расстояние до людей у окон. Число столов, рисунок клавиш и бланк придуманы. Уровень +108 м иллюстрирует программу башни, а не её установленную поэтажную планировку.',
  'Назначение башни    /    А. В. Пекарев', 'Sutro Baths    /    00:17')]
def build(dest,base=ROOT.parent,photos=None):
    if dest.exists():raise FileExistsError(dest)
    fontdir=base/'04-Source/book/fonts'
    for k,name in [('D','cormorant-garamond/CormorantGaramond_700Bold.ttf'),
                   ('R','ibm-plex-sans/IBMPlexSans_400Regular.ttf'),
                   ('B','ibm-plex-sans/IBMPlexSans_700Bold.ttf')]:
        pdfmetrics.registerFont(TTFont(k,str(fontdir/name)))
    c=canvas.Canvas(str(dest),pagesize=(W,H),pageCompression=1,lang='ru-RU')
    c.setTitle('Дворец Советов · Три расстояния')
    c.setAuthor('Инес • цифровая реконструкция')
    c.setSubject('Три постановочных световых этюда и соответствующие ракурсы основной модели')
    for i,row in enumerate(PAGES):
        art,original,wing,title,cam,note,ref,compare=row
        dark=i==1
        bg,ink,accent,sub,rule=(('#112B2C','#FBF6EA','#F5C58A','#B7D1C8','#4B6663') if dark else
                                ('#F6F3E9','#132D30','#873C24','#435957','#C8CABC'))
        c.bookmarkPage('p'+str(i))
        c.addOutlineEntry(title,'p'+str(i),level=0)
        def label(x,y,txt,k='R',pt=12,tone=ink,span=W-MARGIN,align='left'):
            l=width(txt,k,pt)
            if align=='right':x-=l
            assert x>=MARGIN-.1 and x+l<=span+.1,(title,txt,x+l,span)
            c.setFillColor(HexColor(tone));c.setFont(k,pt)
            c.drawString(x,H-y,txt);return (x,H-y-4,x+l,H-y+pt)
        def paragraph(x,y,span,txt):
            font=15.25;line=''
            for word in txt.split():
                new=(line+' '+word).strip()
                if line and width(new,'R',font)>span:
                    label(x,y,line,'R',font,ink,x+span)
                    y+=20.8;line=word
                else:line=new
            label(x,y,line,'R',font,ink,x+span)
            assert y<728.,(title,y)
        def picture(file,x,y,w,h):
            original_size=ImageReader(str(file)).getSize()
            assert abs(original_size[0]/original_size[1]-w/h)<1e-4
            c.drawImage(str(file),x,H-y-h,w,h)
        c.setFillColor(HexColor(bg));c.rect(0,0,W,H,stroke=0,fill=1)
        picture((photos or base/'05-Study')/art,0,0,960,540)
        picture(base/'03-Views'/original,MARGIN,563,245,153.125)
        letter=chr(65+i)
        label(MARGIN,733,'Основная модель   /   03-Views   /   '+original,'R',11.34,sub,280)
        label(304,576,letter+'     •     '+wing,'B',11.85,accent)
        label(W-MARGIN,576,cam,'R',12,sub,align='right')
        label(303,615,title,'D',34.2,ink)
        paragraph(304,644,623,note)
        c.setStrokeColor(HexColor(rule));c.setLineWidth(.56)
        c.line(MARGIN,H-746,W-MARGIN,H-746)
        label(MARGIN,771,'ДВОРЕЦ СОВЕТОВ     /     СВЕТОВАЯ ПРОБА','B',10.93,accent,281)
        for x,txt,url in [(304,ref,ARCHIVE),(612,compare,REFERENCE)]:
            box=label(x,771,txt,'B',11.25,accent)
            c.linkURL(url,box,relative=0,thickness=0)
            c.setStrokeColor(HexColor(accent));c.line(box[0],box[1],box[2],box[1])
        for j in range(3):
            x=824+j*38;box=label(x,771,'0'+str(j+1),'B',12.75,accent if j==i else sub)
            if i==j:c.line(box[0],box[1],box[2],box[1])
            else:c.linkRect('', 'p'+str(j),box,relative=0,thickness=0)
        c.showPage()
    c.save()
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('save_as',type=Path)
    build(p.parse_args().save_as)

