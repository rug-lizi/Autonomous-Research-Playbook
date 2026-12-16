"""Build from the project root with Python 3.11+, XeLaTeX and the fonts listed in layout.tex."""
import re,os,sys,math,subprocess,shutil,json,hashlib,csv,io
from pathlib import Path as P
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.graphics.barcode.qrencoder import QRCode,QRErrorCorrectLevel
from reportlab.lib.utils import ImageReader
from PIL import Image,ImageFont
import pypdfium2 as pdfium
from pypdf import PdfReader,PdfWriter,Transformation
from pypdf.generic import RectangleObject
from html import escape
os.chdir(P(__file__).resolve().parent.parent)
for folder in ['_out/art','book','wiki','figures','press']:P(folder).mkdir(exist_ok=True,parents=True)
base='https://github.com/rug-lizi/Autonomous-Research-Playbook'
web=base+'/blob/main/wiki/'
title='AI智能体自主研究Playbook'
sub='一线工程师与研究团队的七个优秀实践案例'
full=title+'——'+sub
refs=json.loads(P('source/links.json').read_text('utf8'))
def url(i):return refs[int(i)-1][2]
def rid(i):return 'S%02d'%int(i)
def save(p,s):P(p).write_text(s,encoding='utf8',newline='\n')
def digest(p):return hashlib.sha256(P(p).read_bytes()).hexdigest()
chap=[]; pages={}
for l in P('source/pages.txt').read_text('utf8').splitlines():
 if not l:continue
 if l.startswith('# '):
  no,slug,label,src=l[2:].split('|')
  ch=dict(no=no,slug=slug,label=label,src=src.split(','),pp=[]);chap.append(ch);pg=None
 elif pg==None:
  t,u,v=l.split('|');p=len(pages)+4
  pg=dict(p=p,t=t,u=u,v=v,sections=[],ch=ch);pages[p]=pg;ch['pp'].append(p)
 elif l.startswith('='):
  s,r=l[1:].split('|');pg['end']=s;pg['refs']=r.split(',');pg=None
 elif l.startswith('@'):pg['diagram']=l[1:].split('|')
 elif l.startswith('!'):pg['form']=l[1:].split('|')
 else:pg['sections'].append(l.split('|'))
assert len(pages)==26 and all(len(c['pp'])==2 for c in chap)
people=['Lance Martin 演讲，Anthropic 团队实验','Wilson Lin 受访，Simon Willison 记录','Noam Brown 受访，OpenAI 团队报告','Lance Martin、Jake Eaton 等合著','Anthropic 与 Diode 工程团队','Adam Khakhar 受访，OpenAI 客户案例','Sergey Shirobokov、Ben Jaderberg 与 Ryan Babbush 撰文']
M=72/25.4
ink='112842';blue='1E4EC1';red='C13E13';hot='FF693B';paper='FAF7F0';light='EAF0FB';grey='465D77';line='CAD4E2';white='FFFFFF'
fonts={k:ImageFont.truetype('C:/Windows/Fonts/'+s,100) for k,s in [('Song','simsun.ttc'),('Hei','simhei.ttf'),('Latin','arialbd.ttf')]}
def width(s,sz,f='Song'):return sum(fonts[f].getlength(i) for i in s)*sz/100/M
def wrap(s,sz,w,f='Song'):
 lines=[];b='';bad='，。、；：！？」”）】》％,.?;:'
 for t in re.findall(r"[a-zA-Z0-9]+(?:[.,\-:][A-Za-z0-9]+)*%?|.",s):
  if width(b+t,sz,f)>w and t not in bad and b:
   tail=b[-1] if b[-1] in '（《“「' else ''
   lines.append(b[:len(b)-len(tail)].strip());b=tail
  b+=t
 if b.strip():lines.append(b.strip())
 return lines
def col(k):return HexColor('#'+k)
def rect(x,y,w,h,k):
 c.setFillColor(col(k));c.rect(x*M,(210-y-h)*M,w*M,h*M,stroke=0,fill=1)
def ln(x,y,xx,yy,k=line,sw=.25):
 c.setStrokeColor(col(k));c.setLineWidth(sw*M);c.line(x*M,(210-y)*M,xx*M,(210-yy)*M)
def dot(x,y,r,k):
 c.setFillColor(col(k));c.circle(x*M,(210-y)*M,r*M,fill=1,stroke=0)
def arrow(x,y,xx,yy,k=blue):
 ln(x,y,xx,yy,k,.4);a=math.atan2(yy-y,xx-x)
 for t in [-.49,.49]:ln(xx,yy,xx-1.6*math.cos(a+t),yy-1.6*math.sin(a+t),k,.35)
def qr(x,y,w,s):
 q=QRCode(None,QRErrorCorrectLevel.M);q.addData(s);q.make(); n=len(q.modules)+8
 im=Image.new('L',(n,n),255)
 for j,row in enumerate(q.modules):
  for i,val in enumerate(row):
   if val: im.putpixel((i+4,j+4),0)
 im=im.resize((n*4,n*4),Image.Resampling.NEAREST)
 c.drawImage(ImageReader(im),x*M,(210-y-w)*M,w*M,w*M)
def tx(x,y,s,sz=11,f='Hei',color=ink,a='l',mw=0,link=None):
 if mw:sz=min(sz,sz*mw/max(.001,width(s,sz,f)))
 dx=width(s,sz,f)*{'l':0,'r':1,'c':.5}[a];x-=dx
 if x<-.1 or x+width(s,sz,f)>148.2:print('edge',n,s)
 s=''.join({'%':r'\%','&':r'\&','_':r'\_','#':r'\#'}.get(t,t) for t in s)
 val='\\'+f+' '+s
 if link:val=(r'\hyperlink{'+link[1:] if link.startswith('#') else r'\href{'+link.replace('%',r'\%').replace('#',r'\#'))+'}{'+val+'}'
 tex.append(r'\at{%.3f}{%.3f}{%s}{%.2f}{%s}'%(x,y,color,sz,val))
def paragraph(x,y,s,w=112,sz=11.2,step=6.45,f='Song',color=ink):
 for t in wrap(s,sz,w-3.7,f):tx(x,y,t,sz,f,color,mw=w);y+=step
 return y
def orbit(cx,cy,scale):
 for i in range(43):
  t=i/42;angle=t*math.pi*1.52-1.03
  x=cx+scale*math.cos(angle);y=cy+scale*.85*math.sin(angle)
  k=[blue,'678FF4','9CBCFF',white][i//11]
  c.setStrokeColor(col(k));c.setLineWidth(.32*M)
  c.bezier(x*M,(210-y)*M,(x-30*math.sin(angle))*M,(210-y-30*math.cos(angle))*M,(cx-26)*M,(210-cy+13)*M,(cx+6)*M,(210-cy)*M)
  dot(x,y,.6+(i%4)*.16,k)
 dot(cx+6,cy,7,hot);dot(cx+6,cy,2.1,ink)
def fig(d,y):
 kind=d[0];parts=[s.split('/') for s in d[1:]];rect(X,y,112,36,light)
 if kind=='tables':
  for i,(a,b) in enumerate(parts):
   x=X+12+i*22;rect(x-9.7,y+6,19.4,23,white);rect(x-9.7,y+6,19.4,1.1,red if i==3 else blue)
   tx(x,y+14,a,10,'Hei',ink,'c');tx(x,y+20,b,7.9,'Latin',blue,'c',18)
   for j in range(3):ln(x-6,y+22+j*1.7,x+5-j*1.5,y+22+j*1.7,line,.38)
 elif kind=='bars':
  for j,((a,b),pc) in enumerate(zip(parts,[1/11.8,4338/5650])):
   yy=y+11+j*14;tx(X+4,yy,a,9.1);rect(X+35,yy-3.4,54,4,line);rect(X+35,yy-3.4,54*pc,4,blue)
   tx(X+108,yy,b,10,'Latin',ink,'r')
 elif kind=='tilt':
  for i,(a,b) in enumerate(parts):
   x=X+28+i*56
   for xx in [x-17,x+17]:ln(xx,y+11,xx,y+23,ink,1)
   ln(x-17,y+23,x+17,y+23,ink,1);rect(x+13,y+10,4,3,ink)
   ang=.436*i;ex=15*math.cos(ang);ey=15*math.sin(ang)
   ln(x-ex,y+11-ey,x+ex,y+11+ey,blue,1.6);dot(x+ex,y+11+ey,1.6,hot);arrow(x,y+2,x,y+7)
   tx(x,y+30,a+' · '+b,9.4,'Hei',ink,'c',51)
 elif kind=='fork':
  for j in range(2):
   yy=y+10+16*j;rect(X+4,yy-6,52,12,white);tx(X+30,yy,' / '.join(parts[j]),9.4,'Hei',ink,'c',48);arrow(X+57,yy,X+71,y+18)
  dot(X+73,y+18,1.5,hot);tx(X+91,y+15,parts[-1][0],11,'Hei',ink,'c');tx(X+91,y+23,parts[-1][1],9,'Hei',blue,'c')
 else:
  for i,(a,b) in enumerate(parts):
   x=X+19+37*i
   if i<2 and kind in ['loop','path']:arrow(x+13,y+15,x+23,y+15)
   if kind=='screen':
    rect(x-10,y+4,20,12,white);rect(x-10,y+4,20,2,blue)
    for j in range(3):ln(x-7,y+8+2.4*j,x+6-j*1.5,y+8+2.4*j,grey,.42)
    rect(x+3,y+11,5,3,hot)
   elif kind=='triage':
    ln(X+56,y+3,x,y+10,blue,.45);dot(x,y+10,1.2,red)
   else:dot(x,y+6,1.4,blue if i<2 else red)
   ty=y+(22 if kind=='screen' else 17 if kind=='triage' else 14)
   tx(x,ty,a,10.8,'Hei',ink,'c',34);tx(x,ty+7,b,9.3,'Hei',grey,'c',34)
  if kind=='loop':
   ln(X+93,y+24,X+93,y+30,red,.4);ln(X+93,y+30,X+19,y+30,red,.4);arrow(X+19,y+30,X+19,y+24,red)
def chaptertype(i):
 return '读法  /  %02d'%i if i<4 else '案例  /  %02d'%(i-3) if i<11 else '实验  /  %02d'%(i-10)
def header(label):
 tx(X,13,'AI  /  RESEARCH     +     PLAYBOOK',8,'Latin',blue)
 tx(X+112,13,label,9,'Hei',grey,'r',58);ln(X,17,X+112,17)
def foot(n):
 ln(X,193,X+112,193);tx(X if n%2==0 else X+112,199,'%02d'%n,10,'Latin',blue,'l' if n%2==0 else 'r')
 tx(X+112 if n%2==0 else X,199,'目录   /   CONTENTS',8.2,'Hei',grey,'r' if n%2==0 else 'l',link='#p3')
def mainpage(pg):
 i=int(pg['ch']['no']);header(chaptertype(i)+'   '+pg['ch']['label'])
 tx(X,30,pg['t'],20.8,'Hei',ink,mw=112);tx(X,40,pg['u'],10.3,'Hei',blue,mw=112)
 y=paragraph(X,51,pg['v'],112,11.7,6.7,'Hei')+2
 if 'diagram'in pg:
  fig(pg['diagram'],y);pg['crop']=(X,y);y+=44
 if 'form' in pg:
  for label in pg['form']:
   tx(X,y+4,label,10.7,'Hei',ink);ln(X,y+15,X+112,y+15,grey,.2);y+=17.4
 for a,b in pg['sections']:
  rect(X,y-2.7,1.2,3.6,red);tx(X+3.3,y,a,11.2,'Hei',blue)
  y=paragraph(X,y+6.3,b,112,11.15,6.2)+2.2
 print(n,round(y,1),'OVERFULL' if y>168 else '')
 rs=pg['refs']; ln(X,168,X+112,168);qr(X+91,169,22,url(rs[0]))
 paragraph(X,174.6,pg['end'],90,10.1,5.1,'Hei',ink)
 tx(X,187.5,'来源',8.6,'Hei',grey)
 for j,r in enumerate(rs):tx(X+11.5+j*12.5,187.6,rid(r),8.6,'Latin',blue,link=url(r))
 tx(139 if n%2 else 8,30,rid(rs[0]),7.3,'Latin',red,'c',link=url(rs[0]));foot(n)
def cover(back):
 rect(0,0,148,210,ink)
 if not back:
  orbit(74,125,54)
  tx(14,17,'AUTONOMOUS RESEARCH',9,'Latin','A7C4FF');tx(134,17,'01  /  2026',9,'Latin','A7C4FF','r');ln(14,22,134,22,'789BE9')
  tx(13,39,'AI智能体自主研究',34,'Hei',white,mw=122);tx(13,59,'Playbook',48,'Latin',white)
  tx(14,71,sub,12.2,'Hei',white,mw=120)
  ln(14,185,134,185,'789BE9');tx(14,194,'简体中文   /   第一版',9,'Hei',white);tx(134,194,'FIELD NOTES     01—07',9,'Latin',white,'r')
 else:
  tx(15,22,'THE EVIDENCE TRAIL',9,'Latin','A7C4FF')
  for k,s in enumerate(['谁做的？','怎么知道做对了？','换一组人还能重现吗？']):
   tx(14,49+k*16,s,23,'Hei',white)
  for i in range(18):ln(15,98+i*3,126,122+i*.07,'82A8FD',.34)
  dot(126,123,4,hot);qr(14,163,31,base);tx(51,173,'在线读全书，下载打印版',11,'Hei',white,link=base)
  tx(51,183,'rug-lizi / Autonomous-Research-Playbook',8.7,'Latin','B4CBFF',mw=84,link=base)


def extras(n):
 header({2:'写在前面',3:'阅读地图',30:'查证索引',31:'版本与印制'}[n]);foot(n)
 if n==2:
  tx(X,36,'AI智能体自主研究',24);tx(X,52,'Playbook',36,'Latin',blue)
  tx(X,66,sub,12,'Hei',ink,mw=112)
  ln(X,76,X+112,76,blue,.6)
  paragraph(X,90,'如果一千名助手都交来同一份错误答案，谁会先发现？',112,14,8,'Hei')
  paragraph(X,113,'你可以从一个十分钟练习开始。选一段演示，记下你亲眼看到的动作，再写一句这段演示无法证明的事。把两句话交给另一位读者，看看他能否指出同一个画面。')
  paragraph(X,149,'接下来的七个案例，从数学证明到实物装配，追问的是同一个问题。团队怎样知道自己做对了？每个案例的后一页都留有可移用的方法或练习。')
  tx(X,184,'打开电子版可点击来源编号。纸书二维码指向本页首条来源。',9.1,'Hei',blue,mw=112)
 elif n==3:
  tx(X,33,'从这里开始',22)
  for i,ch in enumerate(chap,1):
   y=45+10.9*(i-1);t='#p'+str(ch['pp'][0]);tx(X,y,chaptertype(i),9,'Hei',blue,link=t);tx(X+25,y,ch['label'],11.2,'Hei',ink,link=t);tx(X+112,y,'%02d'%ch['pp'][0],10,'Latin',red,'r',link=t);ln(X,y+3.7,X+112,y+3.7)
  tx(X,187,'30   出处与讲者      /      31   打印与版本',9.8,'Hei',blue,link='#p30')
 elif n==30:
  tx(X,32,'谁记录了这七个案例',19.5)
  for j,ch in enumerate(chap[3:10]):
   y=45+j*17;r=ch['src'][0];tx(X,y,'%02d'%(j+1),9,'Latin',red);tx(X+9,y,ch['label'],11.6,'Hei',ink,link='#p'+str(ch['pp'][0]));tx(X+112,y,rid(r),9,'Latin',blue,'r',link=url(r));tx(X+9,y+6.6,people[j],9.8,'Hei',grey,mw=102);ln(X,y+10,X+112,y+10)
  qr(X+86,164,26,web+'sources.md');tx(X,173,'原始资料、演讲与开源代码',11,'Hei',blue,link=web+'sources.md')
  tx(X,182,'扫码按 S 编号查找，视频附重点时间。',9.6,'Hei',grey)
 elif n==31:
  tx(X,33,'读完以后，留下可复查的记录',18,'Hei',ink,mw=112)
  for i,(k,v) in enumerate([('纸上阅读','A5 顺页文件含封面与封底。用 A5 纸原尺寸双面打印，选择长边翻转，按页序左侧装订。'),('八张纸装成一册','A4 横版已经拼好。选实际大小、双面、短边翻转，关闭小册子与多合一。最外张正面是 32 和 1，背面是 2 和 31。依序套叠，对折后沿折线装订。'),('证据说明','案例数字按所列报告和访谈转述。图解由本书重绘，练习为教学设计。未独立复现原团队实验。外部资料的著作权归各权利人。'),('版本记录','简体中文第一版，2026 年 12 月 17 日。阅读版第 1 至 32 面与文件页序一致。外侧编号可回查 Wiki 的来源索引。')]):
   y=48+i*35;tx(X,y,k,11.4,'Hei',blue);paragraph(X,y+7,v,112,10.6,5.95)
  tx(X,188,'github.com/rug-lizi/Autonomous-Research-Playbook',9,'Latin',blue,mw=112,link=base)
tex=[]
for n in range(1,33):
 X=20 if n%2 else 16
 c=Canvas('_out/art/%d.pdf'%n,pagesize=(148*M,210*M),invariant=1,pageCompression=1)
 tex.append(r'\sheet{%s}\hypertarget{p%s}{}'%(n,n))
 if n in [1,32]:cover(n==32)
 elif n in pages:mainpage(pages[n])
 else:extras(n)
 c.showPage();c.save();tex.append(r'\done')
save('_out/pages.tex','\n'.join(tex));shutil.copy('source/layout.tex','_out/layout.tex')
for _ in range(2):
 with open('_out/compile.log','w') as log:subprocess.run(['xelatex','-interaction=nonstopmode','-halt-on-error','layout.tex'],cwd='_out',check=True,stdout=log,stderr=subprocess.STDOUT)
raw=PdfReader('_out/layout.pdf')
assert len(raw.pages)==32,len(raw.pages)
w=PdfWriter(clone_from=raw)
for j in [1,2,3,*[c['pp'][0] for c in chap],30,31]:
 t=pages[j]['ch']['label'] if j in pages else {1:title,2:'写在前面',3:'阅读地图',30:'查证索引',31:'版本与印制'}[j]
 w.add_outline_item(t,j-1)
w.write('book/Playbook-A5.pdf')
print('A5 complete')

exec(compile(P('source/publish.py').read_text('utf8'),'source/publish.py','exec'))
