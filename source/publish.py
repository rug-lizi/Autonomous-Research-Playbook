"""Publishing pass. Run via source/build.py from the repository root."""
from PIL import ImageChops,ImageStat
from zipfile import ZipFile,ZIP_DEFLATED
reader='book/Playbook-A5.pdf'
duplex='book/Playbook-A4.pdf'
d=pdfium.PdfDocument(reader)
def render(doc,idx,scale=1):
 return doc[idx-1].render(scale=scale).to_pil().convert('RGB')
def spreads(out,order,W,H,dx,dy):
 src=PdfReader(reader)
 for a in src.pages:
  if '/Annots' in a:del a['/Annots']
 w=PdfWriter()
 for i,pair in enumerate(order):
  page=w.add_blank_page(W*M,H*M)
  if dy:
   page.trimbox=RectangleObject([dx*M,dy*M,(W-dx)*M,(H-dy)*M])
   page.bleedbox=page.mediabox
   if i==0:
    from pypdf.generic import DecodedStreamObject,NameObject
    bg=DecodedStreamObject()
    bg.set_data(f'q 0.066667 0.156863 0.258824 rg 0 0 {W*M:.5f} {H*M:.5f} re f Q'.encode())
    page[NameObject('/Contents')]=bg
  for j,p in enumerate(pair):page.merge_translated_page(src.pages[p-1],(dx+148*j)*M,dy*M)
  page.compress_content_streams()
 w.add_metadata({'/Title':full+(' · 封套' if dy else ' · A4 双面短边翻转')});w.write(out)
order=[s for j in range(8) for s in [(32-2*j,1+2*j),(2+2*j,31-2*j)]]
spreads(duplex,order,297,210,.5,0)
spreads('press/cover.pdf',order[:2],302,216,3,3)
w=PdfWriter()
w.append(reader,pages=(2,30),import_outline=False,excluded_fields=['/Annots'])
w.write('press/body.pdf')
dp=pdfium.PdfDocument(duplex)
assert len(dp)==16 and sorted(sum(order,()))==list(range(1,33))
for i,pair in enumerate(order):
 im=render(dp,i+1,25.4/72*3)
 for j,p in enumerate(pair):
  x=round((.5+148*j)*3);cmp=im.crop((x,0,x+444,630))
  dif=ImageStat.Stat(ImageChops.difference(render(d,p,25.4/72*3).crop((0,0,444,630)),cmp)).mean
  assert max(dif)<11,(p,dif)
print('A4 pairs verified')
rr=PdfReader(reader)
assert all('p'+str(i) in rr.named_destinations for i in range(1,33))
for p,pg in pages.items():
 txt=d[p-1].get_textpage().get_text_range()
 ann=[o.get_object().get('/A',{}) for o in rr.pages[p-1]['/Annots']]
 targets=[a.get('/URI') for a in ann]
 for r in pg['refs']:assert rid(r) in txt and url(r) in targets,(p,r,targets)
 if 'diagram' in pg:
  x,y=pg['crop'];s=3
  render(d,p,s).crop(tuple(round(a*M*s) for a in (x,y,x+112,y+36))).quantize(120).save('figures/'+pg['ch']['slug']+'.png',optimize=True)
pair=Image.new('RGB',(1536,1100),'#dde5f1')
for i,p in enumerate((10,11)):pair.paste(render(d,p,2.8).resize((746,1058),Image.Resampling.LANCZOS),(18+754*i,21))
pair.save('figures/preview.jpg',quality=89,subsampling=0,optimize=True)
print('Text, sources and figures verified')


def link(ch,prefix=''):return '['+ch['label']+']('+prefix+ch['slug']+'.md)'
def cites(ids):return ' · '.join(f'[{rid(r)} {refs[int(r)-1][0]}]({url(r)})' for r in ids)
def tab(ch,pre=''):
 j=int(ch['no']);p,q=ch['pp']
 return f"| {chaptertype(j).replace('  /  ',' ')} | {link(ch,pre)} | {pages[p]['t']} | {p}–{q} |"
dl=base+'/raw/refs/heads/main/book/Playbook-'
buttons=f'[**下载 A5 阅读版**]({dl}A5.pdf)　·　[**下载 A4 双面打印版**]({dl}A4.pdf)'
intro=f'# {title}——{sub}\n\n'
toc=['[返回首页](../README.md)　·　'+buttons,intro.strip(),'如果一千名助手都交来同一份错误答案，谁会先发现？\n\n每章对应纸书的一个跨页。先看案例里最难验收的那一步，再试右页的办法。点击来源编号旁的标题可打开原文。','**[查找全部 46 项资料](sources.md)**　·　[复制任务委托](brief.md)　·　[填写验收单](worksheet.md)']
for j,ch in enumerate(chap):
 if j in (0,3,10):toc.append('## '+{0:'入门 · 读懂一次演示',3:'案例 · 七个团队如何做判断',10:'实作 · 值不值得多开五个助手'}[j]+'\n\n| 章节 | 内容 | 问题 | 书页 |\n|---|---|---|---:|')
 toc[-1]+='\n'+tab(ch)
 nav='　·　'.join((['← '+link(chap[j-1])] if j else [])+['[全书目录](README.md)','[资料索引](sources.md)']+([link(chap[j+1])+' →'] if j<12 else []))
 a=[nav,'# '+chaptertype(j+1)+'　'+ch['label']]
 if 3<=j<10:a+=['**公开记录**　'+people[j-3]]
 for p in ch['pp']:
  g=pages[p];a+=['## '+g['t'],f"**P{p:02d}　{g['u']}**"]
  if p==26:
   a+=['~~~text\n'+g['v']+'\n\n'+'\n\n'.join(x+'\n'+y for x,y in g['sections'])+'\n~~~']
  else:
   a+=[g['v']]
   if 'diagram' in g:
    alt='，'.join(g['diagram'][1:]);a+=[f"![{alt}](../figures/{ch['slug']}.png)"]
   for x,y in g['sections']:a+=['### '+x,y]
   if 'form' in g:a+=['| 栏目 | 填写内容 |\n|---|---|\n'+'\n'.join('| '+k+' |  |' for k in g['form'])]
  a+=['> '+g['end'],cites(g['refs'])]
 if j==11:a+=['### 共用任务表','| 任务 | 负责人 | 证据位置 | 状态 | 验收人 |\n|---|---|---|---|---|\n| 核对样机数量 | 取证组 | [S17 设计报告]('+url(17)+') | 待验收 | 复核组 |\n| 查验批次良率 | 反证组 | 尚无批次记录 | 未知 | 复核组 |']
 a+=['---',nav]
 save('wiki/'+ch['slug']+'.md','\n\n'.join(a)+'\n')
save('wiki/README.md','\n\n'.join(toc)+'\n')
a=['[全书目录](README.md)　·　[仓库首页](../README.md)','# 来源索引','按纸书页边的 S 编号查找。页码链接指向对应章节。“延伸”表示该条保留在资料库，未用作正文依据。产品功能与用量以原站当前说明为准。']
for i,(name,why,u) in enumerate(refs,1):
 if i in [1,17,25,32,39]:a+=['## '+{1:'演示与访谈',17:'工程报告与评测',25:'产品发布与技术背景',32:'代码与工具',39:'补充记录与研究文献'}[i]+'\n\n| 编号 | 打开资料 | 重点 | 书页 |\n|---|---|---|---|']
 back='、'.join(f"[{p}]({g['ch']['slug']}.md)" for p,g in pages.items() if str(i) in g['refs']) or '延伸'
 a[-1]+=f'\n| {rid(i)} | [{name}]({u}) | {why} | {back} |'
save('wiki/sources.md','\n\n'.join(a)+'\n')


paths=[]
for i in range(43):
 t=i/42*math.pi*1.52-1.03;x=916+156*math.cos(t);y=146+136*math.sin(t)
 k=[blue,'678FF4','9CBCFF',white][i//11]
 paths.append(f'<path d="M{x:.1f} {y:.1f} Q{x-116*math.sin(t):.1f} {y+106*math.cos(t):.1f} 934 146" stroke="#{k}" stroke-width="1.4" fill="none"/><circle cx="{x:.1f}" cy="{y:.1f}" r="2.3" fill="#{k}"/>')
save('figures/cover.svg',f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 330" width="1120" height="330" role="img">
<title>{full}</title>
<rect width="1120" height="330" fill="#112842"/>
<g font-family="Arial, Microsoft YaHei, PingFang SC, Noto Sans CJK SC, sans-serif" fill="white">
<text x="48" y="53" font-size="16" letter-spacing="3" fill="#a7c4ff">AUTONOMOUS RESEARCH　 /　 01 — 07</text>
<text x="46" y="142" font-size="53" font-weight="700">{title}</text>
<text x="48" y="199" font-size="31">{sub}</text>
<path d="M48 248H682" stroke="#728ebc"/>
<rect x="48" y="274" width="13" height="13" fill="#ff693b"/>
<text x="77" y="289" font-size="23" fill="#dbe8ff">在线读 Wiki　 /　 下载 PDF　 /　 8 张 A4 纸装订成册</text>
</g>{''.join(paths)}<circle cx="934" cy="146" r="21" fill="#ff693b"/><circle cx="934" cy="146" r="6" fill="#112842"/></svg>''')
questions=[
'任务清单还没清空，证明为什么可以结束？','两千个智能体一起写浏览器，谁检查按钮能不能用？','为什么把一部分算力专门留给寻找反例的人？','服务不停机，怎么判断重写的程序和原来一样？','尺寸完全吻合的电路板，为什么装不进外壳？','回测从三小时缩到几分钟，时间究竟省在哪里？','资源成本降到原来的 8.5%，为什么不能说快了近十二倍？']
groups=['Anthropic','Cursor','OpenAI','Anthropic','Anthropic × Diode','Third Moment Research','Google DeepMind × Quantum AI']
table='\n'.join(f"| {i+1:02d} | {groups[i]} | [{questions[i]}](wiki/{ch['slug']}.md) | [原始记录]({url(ch['src'][0])}) |" for i,ch in enumerate(chap[3:10]))
save('README.md',f'''[![{full}](figures/cover.svg)](wiki/README.md)

[**在线读 Wiki**](wiki/README.md)　·　{buttons}　·　[查 46 项资料](wiki/sources.md)

# {title}——{sub}

**一千个智能体做一道题，谁来判断可以收工了？**

Anthropic 团队把费马大定理的已有证明交给智能体，要求它们写成能被 Lean 检查的形式。约 28.7 小时后，最终定理通过了检查。再看[原报告图 6]({url(18)})，60 项任务只完成了 54 项。另有 5 条替代路线已无须继续，1 项被放弃。

这个细节值得带回自己的项目。下次把任务交给 AI 之前，先写下**哪一项检查通过后，其他人就可以停下来**。

[读这个案例](wiki/fermat.md)　·　[从 02:27 看演讲]({url(8)})　·　[直接复制研究委托单](wiki/brief.md)

## 七次实践，七个值得追问的细节

| 案例 | 团队 | 点击问题阅读 | 查证 |
|:--|:--|:--|:--|
{table}

七个案例涵盖不同规模的项目。文中分别标明团队报告、访谈记录和教学练习。并发峰值、累计任务量与模拟角色数各有含义，[这里有三个例子](wiki/scale.md)。本书没有独立复现这些实验。

## 先翻两页

[![第 10–11 页，左页为千人协作记录，右页为五张表的分工图解](figures/preview.jpg)](book/Playbook-A5.pdf)

**左页读经过，右页试方法。** 电子版可点目录和来源编号。纸书可扫页脚二维码，或按外侧编号回到[资料索引](wiki/sources.md)。

## 把这本书装订起来

| 想怎么读 | 打开文件 | 用法 |
|---|---|---|
| 手机或电脑 | [在线目录](wiki/README.md) | 按问题选读，随时查看原文 |
| 平板批注、逐页打印 | [A5 顺页 PDF]({dl}A5.pdf) | 含封面共 32 页。用 A5 纸时选实际大小、双面长边翻转 |
| 8 张纸装订成册 | [A4 横向 PDF]({dl}A4.pdf) | 已拼好 16 面，双面短边翻转，关闭小册子与多合一 |

先用一张 A4 纸试印文件的第 1–2 面。正面左封底、右封面，翻面左 2、右 31。确认方向后再印余下部分，从外到内套叠，对折，沿中缝装订。普通打印机会在深色封面四周留白。

想实际比较 1 个和 6 个助手？从[对照实验](wiki/trial.md)开始，再单印 A5 顺页版第 28–29 页的任务单和匿名验收单。

[编排源文件与重建说明](source/README.md)　·　简体中文第一版　·　2026 年 12 月 17 日
''')


save('source/README.md',f'''# {full}

## 重建

使用 Windows、Python 3.11 或更高版本，安装 XeLaTeX 和宋体、黑体、Arial Bold。字体文件位置见 layout.tex 与 build.py。请在仓库根目录运行以下命令。

~~~powershell
python -m pip install -r source/requirements.txt
python source/build.py
~~~

源稿为 pages.txt，资料编号按 links.json 的排列从 1 开始。追加来源时保留旧编号。build.py 生成矢量图、二维码与中文文字层，将版面写入 _out 目录并编译两次。publish.py 由构建脚本自动调用，负责拼版、检查、输出 Wiki 与印厂用文件。只重编已生成的中文图层时，在 _out 目录运行两次 xelatex layout.tex。单独重编不会更新书签、Wiki 或拼版。

## 页码和来源

[逐页记录](map.csv)与[按来源反查](../wiki/sources.md)可相互对照。图中的工作单、分组练习、排班和审查表为编者设计。其他图解依据公开材料重绘，装配路径为示意，未按工程比例绘制。文中保留作者与团队原有的数字口径。书中的 1、2、3、30、31、32 页为编者制作的封面、导读、索引、印制说明和封底。

## 核对说明

本书将不同来源按研究问题编排，未逐段翻译原文。正文页边编号指向主要出处，页脚补充其他参考资料。索引内标“延伸”的条目没有对应的正文引文。原团队的实验、成本、并发量和长期表现均未独立复测。

构建时核对阅读版页数、内部目标、正文页可提取的来源编号和链接地址。A4 文件的每个半页按拼版表与 A5 渲染结果比较。线上资料可能迁移，印机留边、套准和实际扫码效果应先打样。
''')
with open('source/map.csv','w',encoding='utf-8-sig',newline='') as outfile:
 wt=csv.writer(outfile,lineterminator='\n');wt.writerow(['书页','标题','编号','图表或工作单','A4文件面','位置'])
 for p in range(1,33):
  g=pages.get(p,{});pos=next((i+1,('左','右')[pair.index(p)]) for i,pair in enumerate(order) if p in pair)
  wt.writerow([p,g.get('t') or {1:full,2:'写在前面',3:'阅读地图',30:'查证索引',31:'印制说明',32:'封底'}[p],' '.join(map(rid,g.get('refs',[]))) if p!=30 else ' '.join(rid(ch['src'][0]) for ch in chap[3:10]),'、'.join(g.get('diagram',[''])[1:] or g.get('form',[])),*pos])
save('press/工单.txt',f'''《{full}》
简体中文第一版  /  2026-12-17

成品 148 × 210 mm，左开，骑马订。共 32 面，封面 4 面，内芯 28 面。先打样 1 册，印量另定。
cover.pdf 为双面整封。第 1 面从左至右为封四、封一，第 2 面为封二、封三。
整封净尺寸 296 × 210 mm，四边各 3 mm 出血，文件 302 × 216 mm。正中折线距文件左边 151 mm。骑马订无独立书脊，脊宽 0 mm。
body.pdf 为内芯单页顺序，自书页 3 至 30。白底，无贴边图。内芯 14 叶，建议 80 g/m² 双胶纸，封面建议 160 g/m² 哑粉纸。由印厂按纸厚补偿爬移并拼版。
文件为 RGB，双面彩色。请按设备色彩配置打样。核对深蓝底、橙色、黑字清晰度、二维码、封二后接第 3 页、末页后接封三。顺序确认后再批量生产。
''')
for doc in (reader,duplex,'press/cover.pdf','press/body.pdf'):
 pdf=PdfReader(doc)
 for page in pdf.pages:
  for font in page['/Resources']['/Font'].get_object().values():
   f=font.get_object()
   if '/DescendantFonts' in f:f=f['/DescendantFonts'][0].get_object()
   assert any(tag in f['/FontDescriptor'] for tag in ('/FontFile','/FontFile2','/FontFile3'))
for file in [P('README.md'),*P('wiki').glob('*.md'),P('source/README.md')]:
 for path in re.findall(r'\]\(([^)]+)\)',file.read_text('utf8')):
  if not path.startswith('https://'):assert (file.parent/path).exists(),(file,path)
print('Local links and font embedding verified')

