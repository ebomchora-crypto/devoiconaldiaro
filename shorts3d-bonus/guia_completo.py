from base import *
import base
base.CSS+="""
.tool{break-inside:avoid;border:1px solid #d9d9e4;border-left:4px solid #2f8fe0;border-radius:2mm;padding:3mm 4mm;margin:0 0 4mm}
.tool h3{margin:0 0 1mm;font-size:12.5pt}
.tool .fr{display:inline-block;font-size:8pt;font-weight:800;background:#1c9a58;color:#fff;padding:.6mm 2mm;border-radius:1mm;margin-bottom:1.5mm}
.tool p{font-size:9.6pt;margin:0 0 1.5mm}
.tool ol{font-size:9.6pt;margin-bottom:1mm}
.tool .lim{font-size:8.8pt;color:#5b5b70}
.story{border-top-color:#2f8fe0}
.etapa{font-size:8.5pt;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#1f6fb8}
"""
def tool(nome,grat,oque,passos,lim):
    return f'<div class="tool"><h3>{nome}</h3><span class="fr">GRÁTIS: {grat}</span><p>{oque}</p><ol>{"".join(f"<li>{p}</li>" for p in passos)}</ol><p class="lim">{lim}</p></div>'
P=[cover("GUIA COMPLETO","Shorts animados<br>em <span>3D</span>","Método Junin do Grau com o Claude + a rota grátis: as ferramentas gratuitas do mercado, com tutorial de cada uma.")]
P.append(page("""<div class="k">Sumário</div><h2>O que tem <span>neste guia</span></h2><div class="bar"></div>
<table><tr><th>Parte</th><th>Conteúdo</th></tr>
<tr><td><b>1. Método com o Claude</b></td><td>O caminho mais rápido: a skill faz o Short inteiro a partir de um pedido. Passo a passo, fórmula, 3 histórias e personagem.</td></tr>
<tr><td><b>2. Rota grátis</b></td><td>Como fazer sem pagar nada, juntando ferramentas gratuitas: roteiro, personagem, cenas animadas, voz e edição.</td></tr>
<tr><td><b>3. Ferramentas grátis</b></td><td>20 ferramentas com o que cada uma faz, o limite grátis e o tutorial.</td></tr>
<tr><td><b>4. Antes de postar</b></td><td>Checklist, erros pra evitar e cuidados com regras das plataformas.</td></tr></table>
<h3>Qual caminho escolher?</h3>
<table><tr><th></th><th>Com o Claude</th><th>Rota grátis</th></tr>
<tr><td><b>Custo</b></td><td>Assinatura do Claude, à parte</td><td>R$ 0 (com limites diários)</td></tr>
<tr><td><b>Como funciona</b></td><td>Um pedido gera o Short inteiro</td><td>Você gera cena por cena e monta no editor</td></tr>
<tr><td><b>Tempo por vídeo</b></td><td>Menor</td><td>Maior, depende dos créditos do dia</td></tr>
<tr><td><b>Personagem igual</b></td><td>A skill mantém o padrão</td><td>Usa sempre a mesma imagem de referência</td></tr>
<tr><td><b>Pra quem</b></td><td>Quem quer escala e rapidez</td><td>Quem quer começar sem gastar</td></tr></table>
<div class="box">Dá pra começar pela rota grátis, ver se você gosta de produzir e, depois, passar pro Claude quando quiser fazer mais vídeos por semana.</div>"""))
# PARTE 1
P.append(page("""<div class="etapa">Parte 1 · Método com o Claude</div><h2>4 passos para <span>produzir</span></h2><div class="bar"></div>
<p>Você precisa do Claude Code e de um plano do Claude com acesso à ferramenta (assinatura contratada por você, direto com a Anthropic).</p>
<h3>1. Instale a skill</h3><p>Baixe o arquivo da skill e anexe no chat do Claude Code. Depois, envie o comando abaixo junto com o arquivo anexado.</p>
<div class="copy"><b>Cole no Claude Code</b>Instale essa skill anexada no chat</div>
<h3>2. Escreva a história</h3><p>Use a fórmula de quatro partes (próximas páginas) ou pegue uma história pronta dos bônus.</p>
<h3>3. Cole o pedido</h3><p>Troque a história do exemplo pela sua. O Claude divide em cenas, monta o cenário e cria os bonecos.</p>
<div class="copy"><b>O pedido pronto</b>Usa a skill de desenho animado e faz um short de 20 segundos, com bonecos em 3D, contando essa história: Um cara trocou um clipe de papel vermelho por uma casa. Todo mundo duvidou. Ele fez 14 trocas em um ano, até conseguir uma casa de verdade no Canadá.</div>
<h3>4. Confira e conserte</h3><p>O primeiro resultado é só o começo. Não aceite bonecos duros, câmeras atravessando objetos ou cenários vazios. Peça correções e confira uma imagem de cada cena.</p>
<div class="copy"><b>O pedido de conserto</b>Deixa os bonecos com cor de pele, cabelo e ginga (nada de braço duro), conserta a câmera pra ela nunca ficar dentro da cabeça de ninguém e coloca movimento no fundo pra cena ter vida. Depois tira uma foto de cada cena e me mostra.</div>"""))
P.append(page("""<div class="etapa">Parte 1 · Método com o Claude</div><h2>A fórmula da <span>história</span></h2><div class="bar"></div>
<p>Use esta ordem pra construir histórias curtas com gancho, conflito e virada. Ela vale pros dois caminhos, com o Claude e na rota grátis.</p>
<table><tr><th style="width:36mm">Parte</th><th>O que fazer</th><th>Exemplo</th></tr>
<tr><td><b>01 Frase absurda</b></td><td>No primeiro segundo, provoque curiosidade.</td><td>“Um cara trocou um clipe por uma casa.”</td></tr>
<tr><td><b>02 Alguém ri</b></td><td>Alguém duvida do protagonista.</td><td>“Ninguém troca uma casa por um clipe.”</td></tr>
<tr><td><b>03 A virada</b></td><td>O acontecimento surpreendente muda a história.</td><td>Mostre como a troca aconteceu.</td></tr>
<tr><td><b>04 Final irônico</b></td><td>Feche com uma frase memorável.</td><td>“Tudo começou com um clipe.”</td></tr></table>
<h3>Crie seu próprio personagem</h3><p>Mantenha uma identidade visual reconhecível em todos os vídeos.</p>
<div class="copy"><b>Pedido do personagem</b>Cria o personagem do meu canal em 3D, no mesmo estilo da skill, seguindo a imagem de referência do Junin do Grau. Mostra ele de frente, de lado e de costas.</div>
<div class="box"><b>Consumo do plano:</b> no relato do guia original, a primeira produção usou 15 a 20% do limite semanal e as seguintes cerca de 8%. O consumo real varia conforme o plano, o vídeo e as correções.</div>"""))
H=[("O clipe de papel que virou uma casa","Um cara trocou um clipe de papel vermelho por uma casa.","Todo mundo ri: “ninguém troca uma casa por um clipe”.","Em 2005, Kyle MacDonald começou a trocar o clipe por algo um pouco melhor: uma caneta, uma maçaneta, um fogão, um gerador... Foram 14 trocas em um ano.","A última troca foi uma casa de verdade, numa cidadezinha do Canadá. Começou com um clipe.","Kyle MacDonald, 2005–2006, casa em Kipling, Canadá."),
("A ponte que caiu com os soldados marchando","Uma ponte caiu porque os soldados andaram no ritmo certo.","O sargento ri: “ponte não cai com gente andando”.","Em 1831, na Inglaterra, uma tropa marchou em passo certo pela ponte Broughton. Todos os pés batendo juntos fizeram a ponte balançar até quebrar.","Desde então, soldados saem do passo antes de atravessar certas pontes.","Ponte Broughton, perto de Manchester, 12 de abril de 1831."),
("O refrigerante que era vendido como remédio","O refrigerante mais famoso do mundo começou numa farmácia.","O cliente ri: “remédio com gás?”.","Em 1886, em Atlanta, John Pemberton criou um xarope vendido como tônico, servido no balcão de uma farmácia.","Hoje está no mundo inteiro, e ninguém toma por causa da dor de cabeça.","Coca-Cola, John Pemberton, Jacobs’ Pharmacy, Atlanta, 1886.")]
blk=''.join(f'<div class="story"><h3>{i}. {esc(t)}</h3><p><b>Frase absurda</b>{esc(a)}</p><p><b>Alguém ri</b>{esc(b)}</p><p><b>A virada</b>{esc(c)}</p><p><b>Final irônico</b>{esc(d)}</p><p class="small">Fato de referência: {esc(f)}</p></div>' for i,(t,a,b,c,d,f) in enumerate(H,1))
P.append(page('<div class="etapa">Parte 1 · Método com o Claude</div><h2>3 histórias <span>prontas</span></h2><div class="bar"></div>'+blk+'<p class="small">As falas são dramatizações. Cole a história no lugar do exemplo do pedido.</p>'))
# PARTE 2
P.append(page("""<div class="etapa">Parte 2 · Rota grátis</div><h2>O Short inteiro <span>sem pagar</span></h2><div class="bar"></div>
<p>Sem o Claude, você monta o Short em etapas. Cada etapa usa uma ferramenta grátis (lista completa na Parte 3). Um Short de 20 segundos são 4 cenas de uns 5 segundos.</p>
<table><tr><th style="width:10mm">#</th><th>Etapa</th><th>Ferramentas grátis sugeridas</th></tr>
<tr><td>1</td><td><b>Roteiro</b> na fórmula de 4 partes, dividido em 4 cenas</td><td>ChatGPT, Gemini ou Claude (plano grátis)</td></tr>
<tr><td>2</td><td><b>Personagem</b>: folha de frente, lado e costas</td><td>Gemini, Leonardo, Ideogram</td></tr>
<tr><td>3</td><td><b>Imagem de cada cena</b>, com o personagem no cenário, em 9:16</td><td>Gemini, Leonardo, Bing Image Creator</td></tr>
<tr><td>4</td><td><b>Animar cada cena</b> (imagem para vídeo, 5 s)</td><td>Google Flow, Dreamina, PixVerse, Kling</td></tr>
<tr><td>5</td><td><b>Voz</b> do narrador</td><td>Sua voz, CapCut, Fliki</td></tr>
<tr><td>6</td><td><b>Montar e legendar</b></td><td>CapCut, DaVinci Resolve, editor do YouTube</td></tr></table>
<div class="box"><b>Segredo da consistência:</b> crie o personagem uma vez e use sempre a mesma imagem de referência pra gerar todas as cenas. É isso que faz o boneco parecer o mesmo em todo vídeo.</div>
<div class="warn">Os limites grátis mudam com frequência. As informações deste guia foram pesquisadas em novembro de 2026. Confira sempre o plano atual no site de cada ferramenta.</div>"""))
P.append(page("""<div class="etapa">Parte 2 · Rota grátis</div><h2>Pedidos <span>prontos</span> pra cada etapa</h2><div class="bar"></div>
<h3>1. Roteiro (ChatGPT, Gemini ou Claude grátis)</h3>
<div class="copy"><b>Copie e cole</b>Escreve uma história curta pra um Short de 20 segundos, na fórmula: frase absurda, alguém ri, a virada e final irônico. Tema: [seu tema]. Divide em 4 cenas de 5 segundos. Pra cada cena, escreve: o que aparece na imagem, o que o personagem faz e a fala do narrador.</div>
<h3>2. Personagem (folha de frente, lado e costas)</h3>
<div class="copy"><b>Copie e cole</b>Personagem 3D estilo animação de desenho, corpo inteiro: [descreva: tipo, cor de pele, cabelo, roupa, cores, acessório]. Folha de personagem com três vistas lado a lado: frente, lado e costas. Fundo liso claro, iluminação suave, cores vivas.</div>
<h3>3. Imagem de cada cena</h3>
<div class="copy"><b>Copie e cole</b>Use o personagem da imagem de referência, com a mesma roupa, cores e proporções. Cena: [o que acontece] em [lugar]. Estilo animação 3D de desenho, formato vertical 9:16, cenário cheio de detalhes, cores vivas.</div>
<h3>4. Animar a cena (imagem para vídeo)</h3>
<div class="copy"><b>Copie e cole</b>[Personagem] [uma ação simples, ex.: olha surpreso e aponta pra frente]. Câmera [parada / aproximando devagar]. Movimento suave e natural, fundo com movimento leve, estilo animação 3D. 5 segundos.</div>
<ul><li><b>Uma ação por cena.</b> Pedidos com muita coisa acontecendo saem bagunçados.</li>
<li><b>Sempre a mesma imagem de referência</b> do personagem.</li>
<li><b>Gere 2 versões</b> quando sobrar crédito e fique com a melhor.</li></ul>"""))
# PARTE 3
R=[("Roteiro",[
tool("ChatGPT","plano gratuito com limite de mensagens","Escreve e ajusta o roteiro na fórmula de 4 partes.",["Acesse chatgpt.com e entre com sua conta.","Cole o pedido de roteiro da página anterior.","Peça ajustes: “deixa a frase absurda mais curta”, “troca o final”."],"Também gera imagens no plano grátis, com limite diário."),
tool("Gemini","plano gratuito","Escreve o roteiro e também gera imagens (ver próxima seção).",["Acesse gemini.google.com com sua conta Google.","Cole o pedido de roteiro.","Peça as 4 cenas em lista pra usar nas próximas etapas."],"Os limites do plano grátis variam ao longo do dia."),
tool("Claude (plano grátis)","plano gratuito com limite de mensagens","Ótimo pra escrever histórias. A skill de vídeo do Método Junin exige o plano pago, mas o roteiro dá pra fazer no grátis.",["Acesse claude.ai e crie a conta.","Cole o pedido de roteiro.","Peça 10 ideias de uma vez e escolha a melhor."],"O limite de mensagens grátis renova de tempos em tempos.")]),
("Personagem e imagens das cenas",[
tool("Gemini (Nano Banana)","grátis no app, com limite que renova a cada poucas horas","O mais forte de graça pra manter o personagem igual: aceita imagens de referência.",["Abra o Gemini e escolha a opção de criar imagem.","Cole o pedido da folha de personagem.","Pra cada cena, anexe a folha do personagem e cole o pedido da cena.","Baixe as imagens."],"Bom pra consistência. Se o limite acabar, espere renovar."),
tool("Leonardo.Ai","créditos diários grátis (cerca de 100 a 150 por dia, segundo comparativos)","Gera imagens de personagem e tem recurso de referência de personagem.",["Crie a conta em leonardo.ai.","Vá em Image Generation e escolha um modelo de estilo 3D/cartoon.","Use a opção de referência de personagem com a sua folha.","Escolha o formato 9:16 e gere."],"Imagens do plano grátis podem ficar públicas na plataforma."),
tool("Ideogram","plano gratuito com créditos limitados","Bom com texto dentro da imagem e tem o recurso Character a partir de uma foto de referência.",["Crie a conta em ideogram.ai.","Envie a imagem do personagem no recurso Character.","Descreva a cena e escolha o formato vertical."],"Confira os créditos grátis atuais no site."),
tool("Bing Image Creator","grátis com conta Microsoft","Gera imagens rápido e sem pagar. Não tem recurso de consistência, então use pra cenários e objetos.",["Acesse bing.com/create com uma conta Microsoft.","Descreva o cenário da cena.","Baixe e use como fundo ou referência."],"Tem gerações rápidas por dia e depois fica mais lento."),
tool("ChatGPT (imagens)","limite diário no plano grátis","Gera a folha de personagem e cenas a partir de uma imagem enviada.",["No chatgpt.com, anexe a imagem do personagem.","Peça a cena usando o pedido da página de pedidos.","Peça formato vertical."],"A consistência pode variar entre conversas. Use sempre a mesma imagem de referência.")]),
("Animar as cenas (imagem para vídeo)",[
tool("Google Flow (Veo)","cerca de 50 créditos por dia pra quem não assina","A melhor qualidade entre as opções grátis. Anima a imagem da cena e, nos modelos que suportam, gera áudio junto.",["Acesse o Google Flow com sua conta Google.","Crie um projeto e escolha gerar vídeo a partir de imagem.","Envie a imagem da cena e cole o pedido de animação.","Baixe o clipe e repita pras outras cenas."],"Os modelos mais avançados gastam mais créditos. No grátis, a resolução costuma ser menor."),
tool("Dreamina (CapCut)","créditos diários grátis (variam por país)","Anima imagens e gera vídeo a partir de texto. É da mesma empresa do CapCut.",["Acesse dreamina.capcut.com e entre.","Escolha gerar vídeo e envie a imagem da cena.","Cole o pedido de animação e gere."],"Vídeos do plano grátis costumam sair com marca d'água."),
tool("PixVerse","créditos no cadastro + créditos que renovam por dia","Opção diária estável pra animar imagens.",["Crie a conta em pixverse.ai.","Escolha imagem para vídeo e envie a cena.","Cole o pedido e gere."],"Resolução menor no plano grátis (cerca de 540p, segundo comparativos)."),
tool("Kling","créditos de cadastro e promoções","Muito bom em movimento de personagem.",["Crie a conta em klingai.com.","Vá em imagem para vídeo e envie a cena.","Cole o pedido e gere."],"Os créditos grátis variam. Confira no site quanto você tem."),
tool("Hailuo (MiniMax)","créditos únicos no cadastro","Bom movimento, útil pra testar.",["Crie a conta em hailuoai.video.","Envie a imagem e descreva o movimento.","Gere e baixe."],"Plano grátis com marca d'água."),
tool("Runway","125 créditos únicos no cadastro","Gera e edita vídeo. Bom pra testar antes de decidir.",["Crie a conta em runwayml.com.","Escolha imagem para vídeo.","Envie a cena e gere."],"Os créditos grátis não renovam.")]),
("Voz do narrador",[
tool("Sua própria voz","grátis","A opção que mais gera conexão com o público. Grave no celular, num lugar silencioso.",["Leia o roteiro em voz alta, com energia.","Grave direto no CapCut (botão de gravar áudio) ou no gravador do celular.","Corte as pausas no editor."],"Use fone com microfone pra melhorar o som."),
tool("CapCut (texto para fala)","incluso no plano grátis, com limites","Transforma o texto da legenda em voz, com vozes em português.",["No CapCut, adicione o texto do roteiro.","Toque no texto e escolha Texto para fala.","Escolha uma voz em português e aplique."],"Algumas vozes e recursos podem ser exclusivos do plano pago."),
tool("Fliki","plano grátis com vozes em português do Brasil","Gera narração com vozes brasileiras.",["Crie a conta em fliki.ai.","Cole o texto e escolha uma voz brasileira.","Baixe o áudio e leve pro editor."],"Confira no site o limite de minutos do plano grátis.")]),
("Montar e legendar",[
tool("CapCut","plano grátis","Junta as cenas, coloca voz, música e legenda automática.",["Crie um projeto 9:16 e importe os 4 clipes na ordem.","Adicione a narração e ajuste o tempo de cada cena.","Use Legendas automáticas e deixe o texto grande, dentro da área segura.","Exporte em 1080p."],"Legenda automática tem limite de minutos no grátis, suficiente pra Shorts. Recursos Pro podem colocar marca d'água."),
tool("DaVinci Resolve","versão gratuita completa (computador)","Editor profissional e grátis, pra quem quer mais controle.",["Baixe no site da Blackmagic Design.","Crie a linha do tempo vertical (1080x1920).","Monte as cenas, a voz e exporte."],"Precisa de um computador razoável."),
tool("Editor do YouTube Shorts / TikTok","grátis no app","Monta rápido direto no celular, na hora de postar.",["No app, toque em criar e escolha os clipes.","Adicione texto e narração.","Publique."],"Menos controle que o CapCut, mas é o caminho mais rápido.")])]
for sec,tools in R:
    for i in range(0,len(tools),3):
        P.append(page(f'<div class="etapa">Parte 3 · Ferramentas grátis</div><h2>{esc(sec)}</h2><div class="bar"></div>'+''.join(tools[i:i+3])))
P.append(page("""<div class="etapa">Parte 3 · Ferramentas grátis</div><h2>Rotina com <span>créditos grátis</span></h2><div class="bar"></div>
<p>Com os limites diários, o jeito é dividir o trabalho. Um exemplo de semana:</p>
<table><tr><th>Dia</th><th>O que fazer</th></tr>
<tr><td>Segunda</td><td>Escreva 5 roteiros e crie (ou revise) o personagem.</td></tr>
<tr><td>Terça e quarta</td><td>Gere as imagens das cenas dos 5 roteiros.</td></tr>
<tr><td>Quinta e sexta</td><td>Anime as cenas, usando os créditos de mais de uma ferramenta.</td></tr>
<tr><td>Sábado</td><td>Grave as vozes, monte e legende.</td></tr>
<tr><td>Domingo</td><td>Revise e agende as postagens da semana.</td></tr></table>
<div class="box"><b>Dica:</b> distribua as cenas entre ferramentas (por exemplo, o Google Flow pras cenas mais importantes e o PixVerse pras mais simples) pra render mais com os créditos do dia.</div>"""))
P.append(page("""<div class="etapa">Parte 4 · Antes de postar</div><h2>O que fazer e o que <span>evitar</span></h2><div class="bar"></div>
<table><tr><th>Na hora de postar</th><th>Erros pra evitar</th></tr>
<tr><td>Vertical, entre 20 e 60 segundos.</td><td>Começar devagar.</td></tr>
<tr><td>Frase absurda no primeiro segundo, sem apresentação.</td><td>Contar uma história sem virada.</td></tr>
<tr><td>Texto grande e dentro da área segura da tela.</td><td>Bonecos duros, sem movimento.</td></tr>
<tr><td>Publique com regularidade.</td><td>Personagem mudando de cara entre as cenas.</td></tr></table>
<h3>Cuidados importantes</h3>
<ul><li><b>Termos de uso:</b> antes de monetizar, confira se o plano grátis de cada ferramenta permite uso comercial.</li>
<li><b>Marca d'água:</b> alguns planos grátis colocam marca no vídeo. Prefira as ferramentas sem marca pras cenas principais.</li>
<li><b>Conteúdo de IA:</b> o YouTube e o TikTok pedem pra sinalizar conteúdo gerado por IA quando ele parece real. Desenho animado claramente fictício costuma ser diferente, mas confira as regras de cada plataforma.</li>
<li><b>Fatos:</b> em histórias reais, confira a informação numa fonte confiável antes de publicar.</li></ul>
<div class="box"><b>Agora é a sua vez de criar!</b> Escolha o caminho, crie o seu personagem e dê vida às suas histórias.</div>
<p class="small">Produto independente, sem vínculo com as empresas citadas. Os nomes das ferramentas são marcas de seus donos. Limites e preços pesquisados em novembro de 2026 e sujeitos a mudança. Percentuais de uso são relatos, não garantias.</p>"""))
build("Guia-Completo-Shorts-3D",P)
