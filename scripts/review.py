"""Measured, editable review tables for the Huawei widescreen master."""
from pptx.util import Inches, Pt
from pptx.oxml.xmlchemy import OxmlElement
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.dml.color import RGBColor
from hwppt import GRID, RED, DARK, WHITE, _font, text_width_in, wrap_lines, has_cjk

def review(deck, title, headers, rows, summary='', decision='', source='', widths=None, notes=''):
    """Widths are relative weights. Plain text only. Validate all rows before adding slides."""
    n=len(headers)
    if not 2<=n<=7 or not rows or not str(title).strip():
        raise ValueError('Supply a title, 2–7 headers and at least one row')
    if any(isinstance(r,str) or len(r)!=n for r in rows):
        raise ValueError('Each row must match the header count')
    data=[[str(v).strip() if v is not None else '' for v in row] for row in [headers,*rows]]
    if any(not h for h in data[0]) or any(not any(r) for r in data[1:]):
        raise ValueError('Remove blank rows and name every column')
    x,w=GRID['left'],GRID['width']
    if widths is None:
        scores=[]
        for col in zip(*data):
            lengths=sorted(text_width_in(t,10.5) for t in col)
            scores.append(max(.85,min(5,lengths[int(.75*(len(col)-1))]),min(3,text_width_in(col[0],11,True))))
        widths=[.8+(w-.8*n)*v/sum(scores) for v in scores]
    if len(widths)!=n or any(v<=0 for v in widths):
        raise ValueError('Use one positive width weight per column')
    widths=[w*v/sum(widths) for v in widths]
    if min(widths)<.65:
        raise ValueError('Widen narrow columns or remove one')
    def lines(t,width,size,bold=False):
        return sum(wrap_lines(part,width,size,bold) for part in t.splitlines() or [''])
    if lines(title,w-.95,24,True)>1:
        raise ValueError('Shorten the review headline to one line, leaving room for page numbers')
    for t in [summary,decision]:
        if lines(t,w-.32,12,True)>2:
            raise ValueError('Limit the summary and decision to two lines each')
    y=1.16
    sh=.04+lines(summary,w-.2,12,True)*.225 if summary else 0
    dh=.18+lines(decision,w-.32,12,True)*.22 if decision else 0
    top=y+sh+(.08 if summary else 0)
    def measure(i):
        pt=10.5 if i else 12
        count=1
        for j,(t,cw) in enumerate(zip(data[i],widths)):
            if len(t)>1500:
                raise ValueError(f'Row {i}, column {j+1} is too long. Split it.')
            bold=not i or not j
            if any(text_width_in(word,pt,bold)>cw-.2 for word in t.split() if not has_cjk(word)):
                raise ValueError(f'Row {i}, column {j+1} has an unbreakable word. Widen or abbreviate.')
            count=max(count,lines(t,cw-.21,pt,bold))
        return max(.36 if i else .4,.125+count*pt*1.32/72)
    heights=[measure(i) for i in range(len(data))]
    available=GRID['bottom']-top-dh-(.11 if decision else 0)-heights[0]
    pages=[[]]
    for i,h in enumerate(heights[1:],1):
        if h>available:
            raise ValueError(f'Row {i} cannot fit. Split the evidence into separate rows.')
        if sum(heights[k] for k in pages[-1])+h>available:
            pages.append([])
        pages[-1].append(i)
    # Balance continuation pages without reordering, dropping or splitting a record.
    for j in range(len(pages)-1,0,-1):
        a,b=pages[j-1],pages[j]
        while len(a)>len(b)+1 and sum(heights[k] for k in b)+heights[a[-1]]<=available:
            b.insert(0,a.pop())
    result=[]
    for page,ids in enumerate(pages,1):
        suffix=f'  ({page}/{len(pages)})' if len(pages)>1 else ''
        s=deck.blank(title+suffix)
        if summary:
            s.text(x,y,w,sh,summary,size=12,bold=True,color=RED,anchor='m')
        extra=min(.085,(available-sum(heights[k] for k in ids))/len(ids))
        hs=[heights[0]]+[heights[k]+extra for k in ids]
        obj=s.slide.shapes.add_table(len(hs),n,Inches(x),Inches(top),Inches(w),Inches(sum(hs)))
        obj.name='Review evidence'
        table=obj.table
        table.first_row=True
        table.horz_banding=False
        for j,cw in enumerate(widths):
            table.columns[j].width=Inches(cw)
        for r,i in enumerate([0]+ids):
            table.rows[r].height=Inches(hs[r])
            for j,t in enumerate(data[i]):
                cell=table.cell(r,j)
                cell.fill.solid()
                bg=RED if not r else ('EDEDED' if not j else ('F5F5F5' if r%2 else WHITE))
                cell.fill.fore_color.rgb=RGBColor.from_string(bg)
                props=cell._tc.get_or_add_tcPr()
                for side in ('B','T','R','L'):
                    border=OxmlElement('a:ln'+side)
                    border.set('w','6350')
                    solid=OxmlElement('a:solidFill')
                    ink=OxmlElement('a:srgbClr')
                    ink.set('val','DDDDDD' if r else 'FFFFFF')
                    solid.append(ink)
                    border.append(solid)
                    props.insert(0,border)
                cell.margin_left=cell.margin_right=Inches(.08)
                cell.margin_top=cell.margin_bottom=Inches(.035)
                cell.vertical_anchor=MSO_ANCHOR.MIDDLE
                cell.text_frame.word_wrap=True
                cell.text=t
                for p in cell.text_frame.paragraphs:
                    p.space_before=p.space_after=Pt(0)
                    p.alignment=PP_ALIGN.LEFT
                    for run in p.runs:
                        _font(run,10.5 if r else 12,not r or not j,WHITE if not r else DARK,latin=deck.font)
        if decision:
            bottom=top+sum(hs)+.11
            s.band(x,bottom,w,dh,style='gray')
            s.text(x+.12,bottom,w-.24,dh,decision,size=12,bold=True,anchor='m')
        if notes:
            s.notes(notes)
        if source:
            s.source(source if source.lower().startswith(('source','来源','数据来源')) else ('来源：' if has_cjk(source) else 'Source: ')+source)
        result.append(s)
    return result
