import unittest, tempfile
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from hwppt import Deck
from audit import audit

class ReviewTests(unittest.TestCase):
    def test_pages(self):
        d=Deck()
        rows=[[str(i),'核对试点范围与交付时间','Confirm delivery with the regional lead'] for i in range(23)]
        slides=d.review('Pilot readiness',['ID','核对项','Action'],rows,source='Test fixture')
        self.assertGreater(len(slides),1)
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/'test.pptx'
            d.save(out)
            saved=Presentation(out)
            self.assertTrue(all('Source: Test fixture' in s.notes_slide.notes_text_frame.text for s in saved.slides))
            tables=[x.table for s in saved.slides for x in s.shapes if x.has_table]
            self.assertEqual([r.cells[0].text for t in tables for r in list(t.rows)[1:]],[str(i) for i in range(23)])
            self.assertTrue(all(t.cell(0,0).text=='ID' and len(t.rows)>2 for t in tables))
            self.assertFalse([f for f in audit(out) if f['severity']=='error'])
    def test_invalid(self):
        d=Deck()
        for rows in [[],[['x']], [['x','正文'*3000]]]:
            with self.assertRaises(ValueError):
                d.review('Scope',['A','B'],rows)
        self.assertEqual(len(d.slides),0)
    def test_faults(self):
        p=Presentation()
        s=p.slides.add_slide(p.slide_layouts[6])
        def box(x,y,text):
            sh=s.shapes.add_textbox(Inches(x),Inches(y),Inches(2),Inches(.35))
            sh.text=text
            sh.text_frame.paragraphs[0].runs[0].font.size=Pt(11)
            return sh
        box(1,1,'the the plan??')
        box(2,1,'待补充，，（')
        box(4.2,1.06,'offset')
        box(9,2,'outside')
        box(1,3,'W'*60).text_frame.word_wrap=False
        t=s.shapes.add_table(1,2,Inches(1),Inches(4),Inches(4),Inches(.3))
        t.table.cell(0,0).text='Long text '*30
        box(2,4,'collision')
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/'bad.pptx'
            p.save(out)
            codes={f['kind'] for f in audit(out)}
            self.assertTrue({'brackets','alignment','overlap','bounds','repeat','punctuation','placeholder','width','cell-overflow'}<=codes,codes)
if __name__=='__main__':
    unittest.main()
