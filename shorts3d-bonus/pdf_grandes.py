from base import *
from openpyxl import load_workbook
import base
base.CSS+="""
.cols{columns:2;column-gap:7mm;column-fill:auto}
.it{break-inside:avoid;font-size:8.3pt;line-height:1.4;margin:0 0 2.2mm;padding-bottom:2.2mm;border-bottom:1px solid #e6e6ee}
.it b.n{color:#a07700;font-size:7.5pt;margin-right:1mm}
.it .p{color:#5b5b70}
.it .nm{font-weight:800}
.sec{break-before:page;margin-bottom:4mm}
.sec h2{margin-bottom:2mm}
"""
PRE="Usa a skill de desenho animado e faz um short de 20 segundos, com bonecos em 3D, contando essa história: "
# ---------- 10 mil histórias
ws=load_workbook('Bonus-10-mil-historias-prontas.xlsx',read_only=True)['Histórias']
rows=[r for r in ws.iter_rows(min_row=2,values_only=True)]
temas=[]
for r in rows:
    if r[1] not in temas: temas.append(r[1])
temas.sort()
P=[cover("BÔNUS","<span>10 mil</span> histórias<br>prontas pra modelar","10 temas · 1.000 histórias em cada · todas na fórmula frase absurda, alguém ri, virada e final irônico.")]
P.append(page(f"""<div class="k">Como usar</div><h2>Nunca mais fique <span>sem ideia</span></h2><div class="bar"></div>
<ol><li><b>Escolha um tema</b> no índice abaixo.</li>
<li><b>Escolha uma história</b> e cole no Claude usando o pedido modelo.</li>
<li><b>Troque o protagonista</b> pelo personagem do seu canal.</li>
<li><b>Revise as cenas</b> com o Kit de Conserto.</li></ol>
<div class="copy"><b>Pedido modelo</b>{esc(PRE)}[cole aqui a história escolhida]</div>
<table><tr><th>Tema</th><th>Histórias</th></tr>{''.join(f'<tr><td>{esc(t)}</td><td>{sum(1 for r in rows if r[1]==t)}</td></tr>' for t in temas)}</table>
<p class="small" style="margin-top:4mm">Como foram montadas: 100 enredos originais em 10 temas, cada um contado com 100 protagonistas diferentes. São histórias de ficção e humor, sem pessoas reais. Use como modelo e mude os detalhes pra deixar com a sua cara. A mesma lista está na planilha que acompanha este bônus, com o pedido completo em cada linha.</p>"""))
n=0
for t in temas:
    its=[]
    for r in rows:
        if r[1]!=t: continue
        n+=1
        _,_,_,a,b,c,e,_=r
        its.append(f'<div class="it"><b class="n">{n:05d}</b>{esc(a)} <span class="p">{esc(b)}</span> <b>Virada:</b> {esc(c[0].lower()+c[1:])} <b>Final:</b> {esc(e[0].lower()+e[1:])}</div>')
    P.append(f'<div class="sec"><div class="k">Tema</div><h2>{esc(t)}</h2><div class="bar"></div></div><div class="cols">{"".join(its)}</div>')
build("Bonus-10-mil-historias-prontas",P)
# ---------- 3 mil personagens
ws=load_workbook('Bonus-3-mil-personagens.xlsx',read_only=True)['Personagens']
rows=[r for r in ws.iter_rows(min_row=2,values_only=True)]
tipos=sorted(set(r[2] for r in rows))
P=[cover("BÔNUS","<span>3 mil</span> personagens<br>pra modelar","30 tipos · 10 personalidades · 10 visuais. Escolha, adapte e peça ao Claude de frente, de lado e de costas.")]
P.append(page(f"""<div class="k">Como usar</div><h2>Ache a cara do <span>seu canal</span></h2><div class="bar"></div>
<ol><li><b>Escolha um tipo</b> de personagem (os tipos estão em ordem alfabética).</li>
<li><b>Escolha a personalidade e o visual</b> que combinam com as suas histórias.</li>
<li><b>Monte o pedido</b> com o modelo abaixo e cole no Claude, com a skill instalada.</li>
<li><b>Guarde as imagens</b> de frente, lado e costas pra o personagem ficar igual em todos os vídeos.</li></ol>
<div class="copy"><b>Pedido modelo</b>Cria o personagem do meu canal em 3D, no estilo da skill. Nome: [nome]. Um(a) [tipo] [personalidade], que [jeito]. Visual: [visual]. Expressão padrão: [expressão]. Mostra o personagem de frente, de lado e de costas.</div>
<table><tr><th>Tipos de personagem</th></tr><tr><td>{esc(', '.join(tipos))}</td></tr></table>
<p class="small" style="margin-top:4mm">Todos os personagens são originais, criados a partir de 30 tipos, 10 personalidades e 10 visuais, com nomes inventados. Nenhum é de marca, filme ou desenho existente. A planilha que acompanha este bônus traz o pedido completo de cada personagem.</p>"""))
n=0
for t in tipos:
    its=[]
    for r in sorted([r for r in rows if r[2]==t],key=lambda r:(r[3],r[5])):
        n+=1
        _,nm,tp,adj,jeito,vis,expr,bord,_=r
        its.append(f'<div class="it"><b class="n">{n:04d}</b><span class="nm">{esc(nm)}</span>, {esc(tp)} {esc(adj)}. <span class="p">{esc(jeito[0].upper()+jeito[1:])}.</span> <b>Visual:</b> {esc(vis)}. <b>Expressão:</b> {esc(expr)}. <b>Bordão:</b> “{esc(bord)}”</div>')
    P.append(f'<div class="sec"><div class="k">Tipo</div><h2>{esc(t)}</h2><div class="bar"></div></div><div class="cols">{"".join(its)}</div>')
build("Bonus-3-mil-personagens",P)
