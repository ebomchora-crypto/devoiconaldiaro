import html, os, subprocess
D=os.path.dirname(os.path.abspath(__file__))
CSS="""
@page{size:A4;margin:14mm 14mm 16mm 14mm}
*{box-sizing:border-box}
body{font-family:Helvetica,Arial,sans-serif;color:#15151f;font-size:10.6pt;line-height:1.5;margin:0}
.pg{page-break-after:always}
.cover{background:#07070c;color:#fff;height:262mm;margin:-14mm;padding:26mm 20mm;display:flex;flex-direction:column;justify-content:center;page-break-after:always;position:relative;overflow:hidden}
.cover:before{content:"";position:absolute;right:-60mm;top:-40mm;width:170mm;height:170mm;border-radius:50%;background:radial-gradient(#ffd21f55,transparent 65%)}
.cover .tag{display:inline-block;align-self:flex-start;background:#ffd21f;color:#1a1200;font-weight:800;font-size:9pt;letter-spacing:.14em;text-transform:uppercase;padding:4px 10px;margin-bottom:14mm;transform:rotate(-2deg)}
.cover h1{font-size:34pt;line-height:1.02;font-style:italic;font-weight:900;text-transform:uppercase;margin:0 0 8mm;letter-spacing:-.01em;position:relative}
.cover h1 span{color:#ffd21f}
.cover p{font-size:13pt;color:#c9c9dc;max-width:130mm;position:relative}
.cover .by{position:absolute;left:20mm;bottom:16mm;font-size:9pt;letter-spacing:.14em;text-transform:uppercase;color:#ffd21f;font-weight:700}
h2{font-size:19pt;font-style:italic;font-weight:900;text-transform:uppercase;margin:0 0 4mm;letter-spacing:-.01em}
h2 span{color:#e5a900}
h3{font-size:11.5pt;margin:5mm 0 1.5mm;font-weight:800}
.bar{height:3px;width:30mm;background:#ffd21f;margin:0 0 6mm}
.k{font-size:8.5pt;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#a07700;margin-bottom:1mm}
p{margin:0 0 3mm}
.small{font-size:9pt;color:#5b5b70}
.box{border-left:4px solid #ffd21f;background:#fff9dc;padding:3mm 4mm;margin:3mm 0}
.warn{border-left:4px solid #e11d2e;background:#fdecee;padding:3mm 4mm;margin:3mm 0}
.copy{background:#0e0e17;color:#f4f4f8;border-radius:3mm;padding:3.5mm 4.5mm;margin:2mm 0 3mm;font-size:10pt}
.copy b{color:#ffd21f;font-size:8pt;letter-spacing:.12em;text-transform:uppercase;display:block;margin-bottom:1mm}
ol,ul{margin:0 0 3mm 5mm;padding:0}
li{margin:1mm 0}
.ln{border-bottom:1px solid #b9b9c8;height:8mm}
table{width:100%;border-collapse:collapse;font-size:9.5pt}
th{background:#07070c;color:#ffd21f;text-align:left;padding:2mm 2.5mm;font-size:8.5pt;letter-spacing:.06em;text-transform:uppercase}
td{border:1px solid #cfcfda;padding:2mm 2.5mm;vertical-align:top}
.story{break-inside:avoid;border:1px solid #d9d9e4;border-top:4px solid #ffd21f;border-radius:2mm;padding:3mm 4mm;margin-bottom:4mm}
.story .n{float:right;font-size:20pt;font-weight:900;font-style:italic;color:#e5a900;line-height:1}
.story h3{margin:0 0 2mm;font-size:12pt}
.story p{margin:0 0 1.2mm;font-size:9.7pt}
.story p b{color:#a07700;font-size:8pt;letter-spacing:.1em;text-transform:uppercase;margin-right:1.5mm}
.chk{display:inline-block;width:3.6mm;height:3.6mm;border:1.2px solid #15151f;border-radius:.8mm;vertical-align:-.7mm;margin-right:2mm}
"""
def esc(s): return html.escape(s)
def cover(tag,title,sub):
    return f'<div class="cover"><span class="tag">{tag}</span><h1>{title}</h1><p>{sub}</p><div class="by">Shorts 3D Academy · Método Junin do Grau</div></div>'
def page(inner): return f'<div class="pg">{inner}</div>'
def build(name,parts):
    h=os.path.join(D,name+'.html');p=os.path.join(D,name+'.pdf')
    open(h,'w',encoding='utf-8').write(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(parts)}</body></html>')
    subprocess.run(['node',os.path.join(D,'..','devocional-365','pdf.js'),h,p],check=True);print(p)
