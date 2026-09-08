#!/usr/bin/env python3
"""Build the local CV PDF from the same JSON records used by Jekyll.

Install: python3 -m pip install -r requirements-pdf.txt
Run:     python3 scripts/build_cv.py
"""
from pathlib import Path
from html import escape
import json
from datetime import datetime
import re
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether
from reportlab.lib.pagesizes import letter

ROOT = Path(__file__).resolve().parents[1]
CV = json.loads((ROOT / '_data/cv.json').read_text())
updated = datetime.fromisoformat(CV['updated'])
UPDATE_DATE = f"{updated:%B} {updated.day}, {updated.year}"
PUBS = json.loads((ROOT / '_data/publications.json').read_text())
MEDIA = json.loads((ROOT / '_data/media.json').read_text())
OUT = ROOT / 'assets/pdf/daniel_acuna_CV.pdf'
GREEN = colors.HexColor('#064f46')
MUTED = colors.HexColor('#51675c')
# Embed the same Archivo family used by the website. Static instances of the
# official variable fonts are checked in, so builds need no font download.
FONT_DIR = ROOT / 'assets/fonts/pdf'
for name, filename in [('CVBody','Archivo-Regular.ttf'),('CVBold','Archivo-Bold.ttf'),('CVItalic','Archivo-Italic.ttf')]:
    pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / filename)))
pdfmetrics.registerFontFamily('CVBody',normal='CVBody',bold='CVBold',italic='CVItalic',boldItalic='CVBold')
styles = {
 'title': ParagraphStyle('title', fontName='CVBold',fontSize=25,leading=30,textColor=GREEN,spaceAfter=7),
 'subtitle': ParagraphStyle('subtitle',fontName='CVBody',fontSize=9.2,leading=14,textColor=MUTED,spaceAfter=14),
 'section': ParagraphStyle('section',fontName='CVBold',fontSize=13.5,leading=18,textColor=GREEN,spaceBefore=20,spaceAfter=10,keepWithNext=True),
 'subhead': ParagraphStyle('subhead',fontName='CVBold',fontSize=10.5,leading=15,textColor=GREEN,spaceBefore=13,spaceAfter=7,keepWithNext=True),
 'body': ParagraphStyle('body',fontName='CVBody',fontSize=9,leading=13.4,textColor=colors.HexColor('#20382f'),spaceAfter=8,allowWidows=0,allowOrphans=0),
 'entry': ParagraphStyle('entry',fontName='CVBody',fontSize=9,leading=13.4,textColor=colors.HexColor('#20382f'),spaceAfter=11,allowWidows=0,allowOrphans=0),
 'citation': ParagraphStyle('citation',fontName='CVBody',fontSize=8.5,leading=12.8,textColor=colors.HexColor('#20382f'),spaceAfter=10,allowWidows=0,allowOrphans=0),
 'note': ParagraphStyle('note',fontName='CVBody',fontSize=8,leading=11.5,textColor=MUTED,spaceBefore=9,spaceAfter=6),
}
def clean(value):
    # Normalize typographical ligatures, apostrophes, and dashes without changing words.
    return str(value).replace('ﬁ','fi').replace('ﬂ','fl').replace('–','-').replace('—','-').replace('‑','-').replace('ˈ',"'")
def esc(value): return escape(clean(value),quote=True)
def link(url,label): return f'<a href="{esc(url)}" color="#064f46">{esc(label)}</a>'
def paragraph(value,kind='body'): return Paragraph(value,styles[kind])
story = []
def heading(title): story.append(paragraph(esc(title),'section'))
def records(key):
    for item in CV[key]:
        title=link(item['url'],item['title']) if item.get('url') else esc(item['title'])
        body=f'<b>{title}</b>'
        if item.get('dates'): body=f'<font color="#51675c">{esc(item["dates"])}</font><br/>'+body
        if item.get('institution'): body += '<br/>'+esc(item['institution']) + (' | '+esc(item['location']) if item.get('location') else '')
        if item.get('detail'): body += '<br/>'+esc(item['detail'])
        story.append(KeepTogether([paragraph(body,'entry')]))
def items(key):
    for item in CV[key]: story.append(paragraph(esc(item),'entry'))

def draw_page(canvas,doc):
    width,height=letter
    canvas.saveState()
    if doc.page>1:
        canvas.setFont('CVBold',8)
        canvas.setFillColor(GREEN)
        canvas.drawString(doc.leftMargin,height-35,'Daniel Ernesto Acuña')
        canvas.setFont('CVBody',8)
        canvas.drawRightString(width-doc.rightMargin,height-35,'Curriculum vitae')
        canvas.setStrokeColor(colors.HexColor('#cad3c6')); canvas.line(doc.leftMargin,height-43,width-doc.rightMargin,height-43)
    canvas.setStrokeColor(colors.HexColor('#cad3c6'));canvas.line(doc.leftMargin,42,width-doc.rightMargin,42)
    canvas.setFont('CVBody',7.2);canvas.setFillColor(MUTED)
    canvas.drawString(doc.leftMargin,29,f'acuna.io | Publications updated {UPDATE_DATE}')
    canvas.drawRightString(width-doc.rightMargin,29,str(doc.page))
    canvas.restoreState()

story.append(paragraph(esc(CV['name']),'title'))
story.append(paragraph('Associate Professor of Computer Science | University of Colorado Boulder<br/>'
    'Publishes as Daniel E. Acuna<br/>'+link('mailto:'+CV['email'],CV['email'])+' | '+link(CV['website'],'acuna.io')+' | '+link(CV['lab_url'],'scienceofscience.org'),'subtitle'))
heading('Academic appointments');records('appointments')
heading('Education');records('education')
heading('Teaching');records('teaching')
heading('Honors and awards');records('honors')
heading('Research funding');records('funding')
heading('Publications')
story.append(paragraph('Journal articles, proceedings, and preprints are listed chronologically. Preprints, abstracts, and workshop descriptions are labeled explicitly. Earlier versions are consolidated with published articles. Full author lists and BibTeX are available at '+link(CV['website']+'/publications/','acuna.io/publications/')+'.','note'))
year=None
for pub in PUBS:
    if pub['year']!=year:
        year=pub['year'];new_year=True
    else: new_year=False
    authors=pub['authors_short']
    title=link(pub['source_url'],pub['title']) if pub.get('source_url') else esc(pub['title'])
    body=f'{esc(authors)} ({pub["year"]}). <b>{title}</b>. <i>{esc(pub["citation_venue"])}</i>.'
    if pub.get('status'):body+=' <font color="#51675c">['+esc(pub['status'])+']</font>'
    if pub.get('doi'):body+='<br/><font size="7.3" color="#51675c">DOI: '+link('https://doi.org/'+pub['doi'],pub['doi'])+'</font>'
    coverage = [entry for entry in MEDIA if entry.get('paper_id') == pub['id']]
    if coverage:
        outlets = [entry['outlet'] for entry in coverage]
        links = []
        for entry in coverage:
            label = entry['outlet']
            if outlets.count(label) > 1: label += f' ({entry["year"]})'
            links.append('<u>'+link(entry['url'],label)+'</u>')
        body += '<br/><font size="8">Media: '+' · '.join(links)+'</font>'
    parts=([paragraph(str(year),'subhead')] if new_year else []) + [paragraph(body,'citation')]
    story.append(KeepTogether(parts))
heading('Keynotes and invited talks');items('talks')
heading('Patent applications');items('patents')
heading('Academic service');items('academic_service')
for key,title in [('boulder_service','University of Colorado Boulder'),('syracuse_service','Syracuse University')]:
    story.append(paragraph(title,'subhead'));items(key)
heading('Students and committees')
for group in CV['mentoring']:
    story.append(paragraph(esc(group['title']),'subhead'))
    # Short paragraphs make the long advising lists readable and allow clean pagination.
    details=re.split(r';\s*',group['detail'])
    for detail in details:story.append(paragraph(esc(detail),'body'))
heading('Media')
for entry in MEDIA:
    body = f'<b>{esc(entry["outlet"])}</b> ({entry["year"]})'
    if entry['kind'] != 'Reporting': body += ' · '+esc(entry['kind'])
    if entry.get('language'): body += ' · '+esc(entry['language'])
    body += '<br/><u>'+link(entry['url'],entry['title'])+'</u>'
    story.append(paragraph(body,'entry'))
heading('Software tools')
for tool in CV['software']:
    title=link(tool['url'],tool['name']) if tool.get('url') else esc(tool['name'])
    story.append(paragraph('<b>'+title+'</b><br/>'+esc(tool['description']),'entry'))
story.append(paragraph('Academic record: CV dated '+esc(CV['source_version'])+'. Publications and teaching updated '+UPDATE_DATE+'. Earlier appointments, service, mentoring, and patent entries retain their reported dates. Sources and current record: '+link(CV['website']+'/cv/','acuna.io/cv/')+'.','note'))
OUT.parent.mkdir(parents=True,exist_ok=True)
doc=SimpleDocTemplate(str(OUT),pagesize=letter,rightMargin=52,leftMargin=52,topMargin=57,bottomMargin=57,title='Daniel Ernesto Acuña - Curriculum Vitae',author=CV['name'],subject=f'Academic curriculum vitae; publications updated {UPDATE_DATE}',pageCompression=1)
doc.build(story,onFirstPage=draw_page,onLaterPages=draw_page)
print(f'Generated {OUT} from {len(PUBS)} publication records.')
