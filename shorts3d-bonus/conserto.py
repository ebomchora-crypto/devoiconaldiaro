from base import *
FIX=[
("Boneco duro","Os bonecos andam e mexem os braços como se fossem de madeira.","Deixa os bonecos com cor de pele, cabelo e ginga (nada de braço duro). Dá mais balanço no corpo quando ele anda e mexe os braços de forma solta e natural."),
("Câmera dentro da cabeça","A câmera entra dentro da cabeça ou do corpo de um personagem.","Conserta a câmera pra ela nunca ficar dentro da cabeça de ninguém. Deixa uma distância segura entre a câmera e os personagens em todas as cenas."),
("Câmera atravessando objetos","A câmera passa por dentro de parede, árvore, mesa ou prédio.","Conserta a câmera pra ela nunca atravessar objetos, paredes ou cenário. Se um objeto atrapalhar o enquadramento, muda a posição da câmera ou do objeto."),
("Cenário vazio","A cena parece um palco sem nada, só o chão e o personagem.","O cenário está vazio. Coloca mais elementos na cena, como árvores, casas, móveis, placas, objetos pequenos e detalhes no chão, pra parecer um lugar de verdade."),
("Fundo parado","Tudo no fundo fica congelado e a cena parece sem vida.","Coloca movimento no fundo pra cena ter vida: nuvens passando, folhas mexendo, carros ou pessoas ao longe, e luzes que piscam. Sem exagerar pra não atrapalhar o personagem."),
("Personagem sem expressão","O personagem fala e reage sempre com a mesma cara.","Dá mais expressão pro personagem: sobrancelhas, olhos e boca mudando conforme o que ele sente (surpresa, dúvida, alegria). Nas falas, abre e fecha a boca de acordo."),
("Todos os planos iguais","A câmera fica no mesmo enquadramento o vídeo inteiro.","Varia os enquadramentos: um plano aberto pra mostrar o lugar, um plano médio pra conversa e um close no rosto nos momentos de surpresa. Troca de plano a cada cena."),
("Cores apagadas","A imagem está escura, sem contraste ou com cores lavadas.","Deixa as cores mais vivas e com mais contraste. O personagem tem que se destacar do fundo. Melhora a iluminação e evita cenas escuras demais."),
("Texto pequeno ou cortado","As legendas ou palavras na tela são pequenas, cortadas nas bordas ou difíceis de ler.","Aumenta o texto da tela e deixa uma margem segura nas bordas (o vídeo é vertical, 9:16). Coloca o texto num lugar que não cubra o rosto do personagem e com contraste forte."),
("Ritmo lento","O vídeo arrasta, com pausas longas entre as falas e as cenas.","Deixa o ritmo mais rápido: corta pausas, encurta as cenas e faz as falas entrarem sem esperar. O vídeo tem que ter uns 20 segundos no total."),
("Começo fraco","Os primeiros segundos não chamam a atenção.","Reescreve o começo: a primeira cena tem que abrir direto com a frase absurda, falada ou escrita na tela, no primeiro segundo, sem apresentação nem enrolação."),
("Final sem impacto","O vídeo termina de repente ou sem uma frase marcante.","Fecha com um final irônico: uma frase curta e memorável na última cena, falada e escrita na tela, com uma reação do personagem. Segura a cena final por um instante."),
("Personagem muda entre as cenas","A roupa, a cor ou o rosto do personagem muda de uma cena pra outra.","Mantém o personagem idêntico em todas as cenas, seguindo a imagem de referência (frente, lado e costas): mesma roupa, cores, cabelo, acessórios e proporções."),
("Personagens se sobrepondo","Dois bonecos ficam um dentro do outro ou ocupam o mesmo lugar.","Afasta os personagens: nenhum deve atravessar o outro nem ocupar o mesmo espaço. Posiciona cada um com uma distância clara e olhando na direção certa."),
("Quero ver antes de seguir","Você quer aprovar cada cena antes de gerar o vídeo completo.","Tira uma foto de cada cena e me mostra, uma por uma, antes de continuar. Eu aponto o que quero ajustar e só depois você segue pra próxima."),
]
P=[cover("BÔNUS 2","Kit de <span>conserto</span><br>15 pedidos prontos","Copie, cole e corrija os erros mais comuns dos seus Shorts 3D, cena por cena.")]
P.append(page("""<div class="k">Como usar</div><h2>Corrija sem <span>travar</span></h2><div class="bar"></div>
<p>O primeiro resultado é só o começo. Este kit ajuda você a revisar e a pedir o ajuste certo para cada problema.</p>
<ol>
<li><b>Veja a cena</b> e compare com a checklist (próxima página).</li>
<li><b>Ache o problema</b> na lista de 15 pedidos.</li>
<li><b>Copie o pedido</b> e cole no chat do Claude, junto com o número da cena.</li>
<li><b>Peça uma imagem de cada cena</b> para confirmar que o ajuste funcionou.</li>
</ol>
<div class="box"><b>Dica:</b> peça um ajuste de cada vez. Quando você pede muitas coisas juntas, fica mais difícil saber o que funcionou.</div>
<div class="warn">Os pedidos são modelos. O resultado depende do seu vídeo e da ferramenta, e pode precisar de mais de uma tentativa. Adapte as palavras ao seu caso.</div>"""))
P.append(page("""<div class="k">Checklist</div><h2>Revise <span>cada cena</span></h2><div class="bar"></div>
<table><tr><th>Item</th><th>O que olhar</th><th style="width:16mm">OK</th></tr>
<tr><td>Personagem</td><td>Mexe solto, tem expressão e está igual ao de referência</td><td></td></tr>
<tr><td>Câmera</td><td>Não está dentro de ninguém nem atravessa nada</td><td></td></tr>
<tr><td>Cenário</td><td>Tem elementos e parece um lugar de verdade</td><td></td></tr>
<tr><td>Movimento</td><td>O fundo tem vida (nuvens, folhas, gente ao longe)</td><td></td></tr>
<tr><td>Planos</td><td>Varia entre aberto, médio e close</td><td></td></tr>
<tr><td>Cor e luz</td><td>Cores vivas, personagem se destaca do fundo</td><td></td></tr>
<tr><td>Texto na tela</td><td>Grande, dentro da margem e legível</td><td></td></tr>
<tr><td>Ritmo</td><td>Sem pausas longas, total perto de 20 segundos</td><td></td></tr>
<tr><td>Começo</td><td>Abre com a frase absurda no 1º segundo</td><td></td></tr>
<tr><td>Final</td><td>Fecha com o final irônico, memorável</td><td></td></tr>
</table>
<p class="small" style="margin-top:4mm">Use uma cópia desta tabela por vídeo. Marque cada item antes de publicar.</p>"""))
for i in range(0,15,3):
    blk=''
    for j,(t,quando,ped) in enumerate(FIX[i:i+3],i+1):
        blk+=f'<h3>{j:02d}. {esc(t)}</h3><p class="small"><b>Quando usar:</b> {esc(quando)}</p><div class="copy"><b>Copie e cole</b>{esc(ped)}</div>'
    P.append(page(f'<div class="k">Pedidos {i+1} a {i+3}</div><div class="bar"></div>'+blk))
P.append(page("""<div class="k">Registro</div><h2>Suas <span>correções</span></h2><div class="bar"></div>
<table><tr><th style="width:12mm">Cena</th><th>Problema que vi</th><th>Pedido que usei</th><th style="width:18mm">Resolveu?</th></tr>"""+''.join('<tr><td style="height:12mm"></td><td></td><td></td><td></td></tr>' for _ in range(14))+"""</table>"""))
build("Bonus-2-Kit-de-Conserto",P)
