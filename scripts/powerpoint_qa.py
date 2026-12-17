"""Optional desktop PowerPoint render and text-bounds check. Windows + pywin32."""
import argparse
from pathlib import Path
import win32com.client

def render(path,dest):
    if path.suffix.lower()!='.pptx':
        raise ValueError('Use a trusted .pptx file')
    dest.mkdir(parents=True,exist_ok=True)
    app=win32com.client.Dispatch('PowerPoint.Application')
    deck=app.Presentations.Open(str(path.resolve()),True,False,False)
    issues=[]
    try:
        width=deck.PageSetup.SlideWidth
        height=deck.PageSetup.SlideHeight
        def measure(obj,label,cell=False):
            if not obj.HasTextFrame or not obj.TextFrame2.HasText or (not cell and obj.Rotation):
                return
            text=obj.TextFrame2.TextRange
            if text.BoundHeight>obj.Height+1.5 or text.BoundWidth>obj.Width+1.5:
                issues.append(f'{label} text {text.BoundWidth:.1f} × {text.BoundHeight:.1f} pt exceeds {obj.Width:.1f} × {obj.Height:.1f} pt')
        for slide in deck.Slides:
            num=slide.SlideIndex
            slide.Export(str(dest.resolve()/f'slide-{num:02}.png'),'PNG',1440,round(1440*height/width))
            for sh in slide.Shapes:
                name=f'Slide {num} {sh.Name}'
                if sh.HasTable:
                    table=sh.Table
                    for i in range(1,table.Rows.Count+1):
                        for j in range(1,table.Columns.Count+1):
                            measure(table.Cell(i,j).Shape,f'{name} R{i}C{j}',True)
                    if sh.Name=='Review evidence' and sh.Top+sh.Height>height*.9:
                        issues.append(f'{name} enters the footer zone')
                else:
                    measure(sh,name)
        print(f'{deck.Slides.Count} slide(s) rendered. {len(issues)} text or footer finding(s).')
        for item in issues:
            print(item)
        return issues
    finally:
        deck.Close()

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file',type=Path)
    parser.add_argument('directory',type=Path)
    args=parser.parse_args()
    raise SystemExit(int(bool(render(args.file,args.directory))))

