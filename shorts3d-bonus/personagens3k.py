import random
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
TIPOS=[("menino","m"),("menina","f"),("vovô","m"),("vovó","f"),("robô","m"),("cachorro","m"),("gata","f"),("alienígena","m"),("pirata","f"),("astronauta","m"),
("cientista","f"),("bombeiro","m"),("chef de cozinha","f"),("jogador de futebol","m"),("detetive","f"),("mago","m"),("dinossauro","m"),("coruja","f"),("pinguim","m"),("ninja","f"),
("caubói","m"),("princesa","f"),("rei","m"),("palhaça","f"),("fantasminha","m"),("super-heroína","f"),("professor","m"),("entregadora de moto","f"),("tubarão","m"),("fazendeira","f")]
PERS=[("curioso","curiosa","pergunta tudo e mexe em tudo","olhos arregalados e sobrancelha levantada","E se a gente tentasse?"),
("atrapalhado","atrapalhada","tropeça, derruba coisas e sempre se dá bem no fim","sorriso sem graça e bochecha corada","Foi sem querer!"),
("corajoso","corajosa","encara qualquer desafio, mesmo morrendo de medo","queixo pra cima e olhar firme","Deixa comigo!"),
("preguiçoso","preguiçosa","faz tudo do jeito mais fácil possível","olhos meio fechados e bocejo","Depois eu vejo isso."),
("nervoso","nervosa","se preocupa com tudo e fala rápido","olhos arregalados e suor na testa","E se der errado?"),
("esperto","esperta","sempre acha um atalho genial","sorriso de canto e piscadinha","Eu tenho um plano."),
("brincalhão","brincalhona","transforma tudo em piada","sorrisão aberto","Sério, escuta essa!"),
("mal-humorado","mal-humorada","reclama de tudo, mas tem bom coração","testa franzida e braços cruzados","Hunf. Tá bom, vai."),
("sonhador","sonhadora","vive imaginando coisas impossíveis","olhar pro alto e sorriso leve","Imagina se..."),
("exagerado","exagerada","faz drama com qualquer coisa","boca aberta de espanto e mãos na cabeça","Isso é o fim do mundo!")]
VIS=["boné vermelho e camiseta verde com número 10","macacão azul com bolsos e tênis amarelo","jaqueta amarela e calça jeans","capa roxa e botas pretas","suéter listrado azul e branco",
"colete laranja e bermuda cáqui","óculos redondos grandes e camisa xadrez","chapéu de palha e lenço vermelho no pescoço","moletom verde com capuz e tênis brancos","camisa havaiana colorida e chinelo"]
SIL=["Bo","Ju","Ti","Pa","Lu","Mi","Ze","Ka","Fi","Do","Nu","Ra","Be","Gu","To","Li","Ma","Pe","Su","Vi"]
SUF={"m":["co","nho","lão","to","zinho","quinho","rico","dé","bão","leco","mito","rildo"],"f":["ca","nha","ta","zinha","ninha","rica","lú","bela","teca","lina","quita","rinha"]}
rng=random.Random(7);used=set()
def nome(g):
    while True:
        n=rng.choice(SIL)+rng.choice(SUF[g])
        n=n[0].upper()+n[1:]
        if n not in used or len(used)>380: used.add(n);return n
rows=[]
for t,g in TIPOS:
    for pm,pf,desc,expr,bord in PERS:
        adj=pm if g=="m" else pf
        for v in VIS:
            nm=nome(g)
            pedido=(f"Cria o personagem do meu canal em 3D, no estilo da skill. Nome: {nm}. "
                    f"{('Um' if g=='m' else 'Uma')} {t} {adj}, que {desc}. Visual: {v}. "
                    f"Expressão padrão: {expr}. Mostra o personagem de frente, de lado e de costas.")
            rows.append([nm,t,adj,desc,v,expr,bord,pedido])
rng.shuffle(rows)
assert len(rows)==3000 and len(set(tuple(r[1:5]) for r in rows))==3000
wb=Workbook();ws=wb.active;ws.title="Como usar"
info=["3 MIL PERSONAGENS PRA MODELAR — Shorts 3D Academy","",
"Cada linha da aba “Personagens” traz um personagem diferente: nome, tipo, personalidade, roupa, expressão e bordão.",
"A última coluna já traz o pedido pronto pra colar no Claude e receber o personagem de frente, de lado e de costas.","",
"Como usar:","1. Use os filtros das colunas “Tipo” e “Personalidade” pra achar a cara do seu canal.",
"2. Copie a célula da coluna “Pedido pronto” e cole no chat do Claude, com a skill instalada.",
"3. Mude o nome, a roupa ou as cores pra deixar o personagem só seu.",
"4. Guarde a imagem de frente, lado e costas e use nos próximos vídeos, pra ele ficar igual em todos.","",
"Como os personagens foram montados: 30 tipos × 10 personalidades × 10 visuais, com nomes inventados. Todos são originais e nenhum é de marca, filme ou desenho existente."]
for i,t in enumerate(info,1): ws.cell(i,1,t)
ws["A1"].font=Font(bold=True,size=14);ws.column_dimensions["A"].width=120
h=wb.create_sheet("Personagens")
h.append(["Nº","Nome","Tipo","Personalidade","Jeito","Visual","Expressão padrão","Bordão","Pedido pronto (cole no Claude)"])
for n,r in enumerate(rows,1): h.append([n]+r)
fill=PatternFill("solid",fgColor="1C9A58")
for c in h[1]: c.font=Font(bold=True,color="FFFFFF");c.fill=fill;c.alignment=Alignment(vertical="center",wrap_text=True)
for col,w in zip("ABCDEFGHI",[7,13,20,15,40,42,36,22,100]): h.column_dimensions[col].width=w
h.freeze_panes="A2";h.auto_filter.ref=f"A1:I{len(rows)+1}"
wb.save("Bonus-3-mil-personagens.xlsx");print("ok",len(rows))
