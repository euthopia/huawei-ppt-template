"""Post-save QA for editable slides. Geometry and text fit are estimates."""
import argparse, json, re
from itertools import combinations
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE as ST
from hwppt import text_width_in, wrap_lines, spacing_findings, content_findings, AGENDA_TITLES
from unslop_check import check, report

U=914400
RULES=[
 ('repeat',r'\b([a-z]{2,})\s+\1\b|([\u4e00-\u9fff]{2,5})\2','Remove unintended repeated words'),
 ('punctuation',r'[,，。！？!?；;]{2,}|[ \t]+[,，。；;]|[\u4e00-\u9fff][,;][\u4e00-\u9fff]','Check punctuation and spacing'),
 ('placeholder',r'\b(?:TBD|TODO|FIXME|lorem ipsum|insert text)\b|待补充|待填写|点击添加|示例文字','Replace the placeholder or mark the item explicitly as pending'),
 ('markup',r'\*\*|\[\[|\]\]','Remove visible formatting markers'),
 ('wordy',r'\bin order to\b|\bat this point in time\b|\bdue to the fact that\b|进行进一步|持续不断地','Shorten the phrase and preserve the meaning')]

def objects(shapes,transform=(0,0,1,1)):
    ox,oy,sx,sy=transform
    for s in shapes:
        if any(v is None for v in (s.left,s.top,s.width,s.height)):
            continue
        x,y=ox+s.left*sx/U,oy+s.top*sy/U
        w,h=s.width*sx/U,s.height*sy/U
        if s.shape_type==ST.GROUP:
            t=s._element.grpSpPr.xfrm
            ax=w*U/(t.chExt.cx or 1)
            ay=h*U/(t.chExt.cy or 1)
            yield from objects(s.shapes,(x-t.chOff.x*ax/U,y-t.chOff.y*ay/U,ax,ay))
        elif s.has_table or s.has_chart or s.shape_type==ST.PICTURE or (s.has_text_frame and s.text.strip()):
            yield s,(x,y,x+w,y+h)

def audit(path):
    deck=Presentation(path)
    W,H=deck.slide_width/U,deck.slide_height/U
    findings=[]
    for num,slide in enumerate(deck.slides,1):
        def flag(kind,msg,level='warn'):
            findings.append(dict(slide=num,severity=level,kind=kind,message=msg))
        def inspect(tf,w,h,label,cell=None):
            margin=cell if cell is not None else tf
            width=max(.01,w-((margin.margin_left or 0)+(margin.margin_right or 0))/U)
            height=h-((margin.margin_top or 0)+(margin.margin_bottom or 0))/U
            if not tf.text.strip():
                return
            for left,right in [('(',')'),('（','）'),('[',']'),('“','”')]:
                if tf.text.count(left)!=tf.text.count(right):
                    flag('brackets',f'{label} check unmatched {left}{right}')
            for code,pat,fix in RULES:
                m=re.search(pat,tf.text,re.I)
                if m:
                    flag(code,f'{label} {m.group()!r}. {fix}')
            need=0
            for p in tf.paragraphs:
                size=max([r.font.size.pt for r in p.runs if r.font.size] or [p.font.size.pt if p.font.size else 12])
                bold=any(r.font.bold for r in p.runs)
                if size<8:
                    flag('small',f'{label} {size:g} pt. Check readability')
                if p.line_spacing is None:
                    line=size*1.2
                elif isinstance(p.line_spacing,float):
                    line=size*1.2*p.line_spacing
                else:
                    line=p.line_spacing.pt
                need+=((p.space_before or 0)+(p.space_after or 0))/U
                for part in p.text.split('\v'):
                    if tf.word_wrap is False and text_width_in(part,size,bold)>width+.03:
                        flag('width',f'{label} unwrapped line exceeds available width. Widen or shorten')
                    count=1 if tf.word_wrap is False else wrap_lines(part,width,size,bold)
                    need+=line*count/72
            if need>height+.055:
                flag('cell-overflow' if cell is not None else 'overflow',
                     f'{label} needs about {need:.2f} in, has {height:.2f} in. Reflow or split')
        items=list(objects(slide.shapes))
        def tag(s):
            return f'{s.name} #{s.shape_id}'
        body=[]
        for s,(x,y,r,b) in items:
            name=tag(s)
            if min(x,y,W-r,H-b)<-.035:
                flag('bounds',f'{name} extends beyond slide edges','error')
            if y<.9*H<b and y>.3*H and s.shape_type!=ST.PICTURE:
                flag('footer',f'{name} crosses the footer zone. Move up or split')
            if s.has_table:
                t=s.table
                for i,row in enumerate(t.rows):
                    for j,c in enumerate(row.cells):
                        if c.is_spanned:
                            continue
                        cw=sum(t.columns[k].width for k in range(j,j+c.span_width))/U
                        ch=sum(t.rows[k].height for k in range(i,i+c.span_height))/U
                        inspect(c.text_frame,cw,ch,f'{name} R{i+1}C{j+1}',c)
            elif s.has_text_frame:
                inspect(s.text_frame,r-x,b-y,name)
            if y>=.13*H and y<.90*H:
                body.append((y,min(.9*H,b)))
        # cover, section dividers and the closing page are open by design: no empty-band check
        texts=[o for o,_ in items if o.has_text_frame]
        structural=len(texts)<=3 and not any(o.has_table or o.has_chart for o,_ in items)
        heads={o.text_frame.text.strip().lower() for o,bx in items if o.has_text_frame and bx[1]<.18*H}
        structural=structural or bool(heads & set(AGENDA_TITLES))   # agenda pages are open by design
        if not any(o.shape_type==ST.PICTURE and (bx[2]-bx[0])*(bx[3]-bx[1])>.35*W*H for o,bx in items):
            for level,kind,msg in spacing_findings(slide.shapes,W,H,structural=structural):
                flag(kind,msg,level)
        top=sorted((bx[1],o.text_frame.text.strip()) for o,bx in items if o.has_text_frame and o.text_frame.text.strip() and bx[1]<.18*H and (bx[2]-bx[0])>3)
        for level,kind,msg in content_findings(slide.shapes,W,H,structural=structural,title=top[0][1] if top else ''):
            flag(kind,msg,level)
        for (a,A),(b,B) in combinations(items,2):
            if min(A[1],B[1])>.91*H and a.has_text_frame and b.has_text_frame:
                if any(sh.text.strip().isdigit() for sh in (a,b)) and any(sh.text.strip().lower() in ('confidential','huawei confidential','华为保密') for sh in (a,b)):
                    continue
            dx=min(A[2],B[2])-max(A[0],B[0])
            dy=min(A[3],B[3])-max(A[1],B[1])
            if abs((A[3]-A[1])-(B[3]-B[1]))<.025 and -.8<dx<=0 and .035<abs(A[1]-B[1])<.11:
                flag('alignment',f'{tag(a)} and {tag(b)} have nearly aligned tops. Check the row baseline','note')
            if abs((A[2]-A[0])-(B[2]-B[0]))<.025 and -.65<dy<=0 and .035<abs(A[0]-B[0])<.11:
                flag('alignment',f'{tag(a)} and {tag(b)} have nearly aligned left edges. Check the column','note')
            if min(dx,dy)<=.025:
                continue
            if any(s.shape_type==ST.PICTURE and (box[2]-box[0])*(box[3]-box[1])>.8*W*H for s,box in [(a,A),(b,B)]):
                continue
            flag('overlap',f'{tag(a)} and {tag(b)} intersect by {dx:.2f} × {dy:.2f} in. Inspect layering or move apart',
                 'error' if (a.has_table or b.has_table) and not (a.rotation or b.rotation) else 'warn')
    return findings

def combined(path):
    return audit(path)+check(path)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('deck')
    ap.add_argument('--json',action='store_true')
    ap.add_argument('--strict',action='store_true',help='Fail on warnings as well as errors')
    args=ap.parse_args()
    fs=combined(args.deck)
    print(json.dumps(fs,ensure_ascii=False,indent=2) if args.json else report(fs).replace('unslop:', 'QA:'))
    raise SystemExit(int(any(f['severity']=='error' or (args.strict and f['severity']=='warn') for f in fs)))
