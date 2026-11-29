from base import *
def L(n,h=8): return ''.join(f'<div class="ln" style="height:{h}mm"></div>' for _ in range(n))
P=[cover("BÔNUS 3","Ficha do <span>personagem</span><br>+ planner de 30 dias","Defina a identidade do seu canal e organize ideia, roteiro, produção e publicação em um só lugar.")]
P.append(page("""<div class="k">Como usar</div><h2>Identidade e <span>constância</span></h2><div class="bar"></div>
<ol>
<li><b>Preencha a ficha do personagem.</b> Com ela, o seu personagem fica igual em todos os vídeos.</li>
<li><b>Preencha a ficha do canal.</b> Defina o tipo de história, o tom e a assinatura do final.</li>
<li><b>Use o roteiro modelo</b> para cada vídeo novo.</li>
<li><b>Organize 30 dias</b> no planner, no ritmo que couber na sua rotina.</li>
</ol>
<div class="box">Não precisa postar todo dia. Escolha um ritmo que você consiga manter (por exemplo, 3 vídeos por semana) e marque no planner.</div>
<p class="small">Este material organiza o seu trabalho e não garante visualizações, seguidores ou ganhos.</p>"""))
P.append(page("""<div class="k">Ficha 1</div><h2>Ficha do <span>personagem</span></h2><div class="bar"></div>
<table>
<tr><td style="width:46mm"><b>Nome</b></td><td style="height:9mm"></td></tr>
<tr><td><b>Personalidade (3 palavras)</b></td><td style="height:9mm"></td></tr>
<tr><td><b>Cor de pele e cabelo</b></td><td style="height:9mm"></td></tr>
<tr><td><b>Roupa e cores principais</b></td><td style="height:9mm"></td></tr>
<tr><td><b>Acessório marcante</b> (boné, óculos...)</td><td style="height:9mm"></td></tr>
<tr><td><b>Expressão padrão</b></td><td style="height:9mm"></td></tr>
<tr><td><b>Jeito de andar e gestos</b></td><td style="height:9mm"></td></tr>
<tr><td><b>Bordão ou frase de efeito</b></td><td style="height:9mm"></td></tr>
<tr><td><b>O que ele nunca faz</b></td><td style="height:9mm"></td></tr>
</table>
<h3>Pedido do personagem (preencha e cole no Claude)</h3>
<div class="copy"><b>Modelo</b>Cria o personagem do meu canal em 3D, no mesmo estilo da skill, seguindo a imagem de referência. Nome: ______. Cor de pele e cabelo: ______. Roupa: ______. Acessório: ______. Expressão padrão: ______. Mostra ele de frente, de lado e de costas.</div>
<p class="small"><span class="chk"></span>Conferi a imagem de frente, de lado e de costas.</p>"""))
P.append(page("""<div class="k">Ficha 2</div><h2>Ficha do <span>canal</span></h2><div class="bar"></div>
<table>
<tr><td style="width:46mm"><b>Nome do canal</b></td><td style="height:9mm"></td></tr>
<tr><td><b>Tipo de história</b> (curiosidades, história, tecnologia...)</td><td style="height:11mm"></td></tr>
<tr><td><b>Tom</b> (engraçado, irônico, misterioso...)</td><td style="height:9mm"></td></tr>
<tr><td><b>Quem é o público</b></td><td style="height:11mm"></td></tr>
<tr><td><b>Meu ritmo de vídeos</b> (por semana)</td><td style="height:9mm"></td></tr>
<tr><td><b>Dias e horários de produzir</b></td><td style="height:9mm"></td></tr>
<tr><td><b>Assinatura do final</b> (frase que se repete)</td><td style="height:11mm"></td></tr>
<tr><td><b>Hashtags fixas</b></td><td style="height:9mm"></td></tr>
<tr><td><b>Estilo de título</b></td><td style="height:11mm"></td></tr>
</table>
<h3>Minhas regras de qualidade</h3>
<p class="small">Escreva 3 regras que todo vídeo precisa cumprir antes de ser publicado (por exemplo: fato conferido, texto legível, final irônico).</p>"""+L(3)))
P.append(page("""<div class="k">Modelo</div><h2>Roteiro de <span>um Short</span></h2><div class="bar"></div>
<p class="small">Copie esta página para cada vídeo novo. Duração alvo: cerca de 20 segundos.</p>
<h3>Tema / fato de referência (com fonte)</h3>"""+L(2)+"""
<h3>1. Frase absurda (1º segundo)</h3>"""+L(2)+"""
<h3>2. Alguém ri (dúvida)</h3>"""+L(2)+"""
<h3>3. A virada (o fato)</h3>"""+L(3)+"""
<h3>4. Final irônico</h3>"""+L(2)+"""
<p class="small" style="margin-top:3mm"><span class="chk"></span>Fato conferido &nbsp; <span class="chk"></span>Cenas revisadas &nbsp; <span class="chk"></span>Texto legível &nbsp; <span class="chk"></span>~20s</p>"""))
rows=''.join(f'<tr><td style="width:10mm;text-align:center"><b>{d}</b></td><td style="height:9.2mm"></td><td style="width:15mm"></td><td style="width:17mm"></td><td style="width:16mm"></td><td style="width:18mm"></td></tr>' for d in range(1,16))
rows2=''.join(f'<tr><td style="width:10mm;text-align:center"><b>{d}</b></td><td style="height:9.2mm"></td><td style="width:15mm"></td><td style="width:17mm"></td><td style="width:16mm"></td><td style="width:18mm"></td></tr>' for d in range(16,31))
head='<tr><th>Dia</th><th>Ideia / gancho</th><th>Roteiro</th><th>Produzido</th><th>Revisado</th><th>Publicado</th></tr>'
P.append(page(f'<div class="k">Planner</div><h2>30 dias · <span>dias 1 a 15</span></h2><div class="bar"></div><table>{head}{rows}</table><p class="small" style="margin-top:3mm">Marque ✓ em cada etapa. Você escolhe o ritmo: não precisa preencher todos os dias.</p>'))
P.append(page(f'<div class="k">Planner</div><h2>30 dias · <span>dias 16 a 30</span></h2><div class="bar"></div><table>{head}{rows2}</table>'))
P.append(page("""<div class="k">Balanço</div><h2>Revisão das <span>4 semanas</span></h2><div class="bar"></div>
<table><tr><th style="width:24mm">Semana</th><th>O que funcionou</th><th>O que ajustar</th></tr>
"""+''.join(f'<tr><td style="height:30mm"><b>Semana {i}</b></td><td></td><td></td></tr>' for i in range(1,5))+"""</table>
<h3>Meu próximo passo</h3>"""+L(3)))
build("Bonus-3-Ficha-do-Personagem-e-Planner",P)
