import random
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
PRE="Usa a skill de desenho animado e faz um short de 20 segundos, com bonecos em 3D, contando essa história: "
T=[
# Cotidiano
("Cotidiano","{Pc} tentou vender gelo no Polo Norte.","Os pinguins riram: “aqui tem gelo de graça”.","{Ele} começou a vender gelo com sabor, em formato de peixe.","No fim do mês, os pinguins estavam devendo pra {ele}."),
("Cotidiano","{Pc} jurou que ia atravessar a cidade sem encostar no chão.","O vizinho riu: “só se for voando”.","{Ele} foi de banco em banco, de muro em muro, e pegou carona num carrinho de mão.","Chegou do outro lado com o pé limpo e o joelho ralado."),
("Cotidiano","{Pc} perdeu o celular dentro de casa por uma semana.","A família riu: “a casa é pequena”.","O celular estava o tempo todo no bolso da jaqueta {dele}.","{Ele} tinha ligado pro próprio número setenta vezes."),
("Cotidiano","{Pc} decidiu acordar antes do galo.","O galo riu: “ninguém acorda antes de mim”.","{Ele} espalhou nove despertadores pela casa.","Acordou o bairro inteiro, e o galo pediu demissão."),
("Cotidiano","{Pc} prometeu não reclamar de nada por um dia inteiro.","A família riu: “não dura uma hora”.","Choveu, o ônibus atrasou e o café acabou, e {ele} só sorria.","À meia-noite, {ele} reclamou que o dia tinha sido curto."),
("Cotidiano","{Pc} tentou fazer uma pizza do tamanho da cozinha.","O amigo riu: “não cabe no forno”.","{Ele} assou a pizza em pedaços e montou como quebra-cabeça.","Foi a primeira pizza que precisou de manual de instruções."),
("Cotidiano","{Pc} quis ensinar o cachorro a buscar o jornal.","O carteiro riu: “ninguém mais lê jornal”.","O cachorro aprendeu e passou a trazer o jornal da rua inteira.","Agora {ele} devolve jornal de porta em porta."),
("Cotidiano","{Pc} tentou guardar o segredo de uma festa surpresa.","A turma riu: “você conta tudo”.","{Ele} parou de falar com todo mundo por uma semana pra nada escapar.","A festa foi surpresa até pra {ele}, que esqueceu a data."),
("Cotidiano","{Pc} disse que conseguia dormir em qualquer lugar.","O amigo riu: “duvido no meio de um show”.","{Ele} cochilou na frente da caixa de som, no meio do show de rock.","Acordou só quando a música acabou e o silêncio fez barulho."),
("Cotidiano","{Pc} resolveu arrumar a gaveta da bagunça.","A mãe riu: “essa gaveta é eterna”.","{Ele} achou três controles, um pastel antigo e a chave que a família procurava há anos.","A gaveta ficou arrumada por exatos dois dias."),
# Escola
("Escola","{Pc} entregou a prova antes de o professor terminar de distribuir.","A sala riu: “desistiu”.","{Ele} tinha sonhado com as respostas na noite anterior.","Tirou dez e até hoje não sabe explicar como."),
("Escola","{Pc} disse que ia ler um livro por dia nas férias.","A professora riu: “nem um por mês”.","{Ele} escolheu os livros mais finos da biblioteca, de dez páginas.","Leu trinta livros e virou recordista da escola."),
("Escola","{Pc} levou uma galinha pra feira de ciências.","Os colegas riram: “galinha não é experimento”.","A galinha botou um ovo bem na hora da apresentação.","Ganhou o prêmio de melhor demonstração ao vivo."),
("Escola","{Pc} tentou colar na prova escrevendo na mão.","O colega riu: “o professor vai ver”.","{Ele} suou tanto de nervoso que a cola apagou toda.","Teve que estudar de verdade pra recuperação."),
("Escola","{Pc} prometeu chegar cedo na escola o ano inteiro.","O porteiro riu: “isso eu quero ver”.","{Ele} começou a dormir de uniforme e com a mochila nas costas.","Chegou cedo todo dia, inclusive num domingo."),
("Escola","{Pc} montou um vulcão de bicarbonato pra aula.","A turma riu: “vai dar errado”.","{Ele} exagerou no vinagre e o vulcão espirrou até o teto.","Foi a única aula de ciências que ninguém esqueceu."),
("Escola","{Pc} disse que sabia a tabuada de trás pra frente.","O professor riu: “então fala a do nove”.","{Ele} falou certinho, do noventa até o nove.","Mas errou quanto era dois mais dois."),
("Escola","{Pc} trocou de lugar com o professor por um dia.","A sala riu: “vai ser bagunça”.","{Ele} passou tanta lição que a turma implorou pela volta do professor.","O professor voltou e foi aplaudido de pé."),
("Escola","{Pc} esqueceu o trabalho em casa e inventou uma desculpa.","A professora riu: “o cachorro comeu?”.","O cachorro apareceu na porta da escola com o trabalho na boca.","O cachorro ganhou nota e {ele} ficou de castigo."),
("Escola","{Pc} quis ser o primeiro da fila da cantina.","O inspetor riu: “ninguém chega primeiro”.","{Ele} saiu da sala trinta segundos antes do sinal.","Chegou primeiro e a cantina ainda estava fechada."),
# Trabalho
("Trabalho","{Pc} conseguiu um emprego por causa de um erro de leitura.","O colega riu: “impossível”.","O chefe leu “sabe fazer café” como “sabe fazer cálculo” e chamou pra entrevista.","Hoje {ele} faz os dois, e o café é melhor."),
("Trabalho","{Pc} vendeu uma geladeira pra um esquimó.","O gerente riu: “lá já é gelado”.","{Ele} explicou que a geladeira serve pra comida não congelar.","O esquimó levou duas."),
("Trabalho","{Pc} tentou fazer uma reunião de cinco minutos.","A equipe riu: “reunião nunca é curta”.","{Ele} tirou todas as cadeiras e todo mundo ficou de pé.","Durou quatro minutos e foi a melhor reunião do ano."),
("Trabalho","{Pc} levou o gato pro trabalho.","O chefe riu: “escritório não é zoológico”.","O gato pegou o rato que roía os fios havia meses.","O gato foi promovido a segurança."),
("Trabalho","{Pc} abriu uma lojinha no lugar mais vazio da cidade.","Os vizinhos riram: “ninguém passa aí”.","{Ele} colocou a única sombra e o único banheiro da região.","Virou parada obrigatória de quem passava."),
("Trabalho","{Pc} resolveu responder os e-mails do mês num dia só.","O colega riu: “são milhares”.","{Ele} respondeu todos com uma palavra: “resolvido”.","Metade foi resolvida mesmo."),
("Trabalho","{Pc} trabalhou um dia inteiro sem olhar o celular.","A equipe riu: “não dura uma hora”.","{Ele} trancou o celular numa caixa com cadeado.","Terminou o trabalho do mês e esqueceu a senha do cadeado."),
("Trabalho","{Pc} montou um armário sem ler o manual.","O vizinho riu: “vai sobrar parafuso”.","O armário ficou de pé, firme e bonito.","Sobraram só onze parafusos."),
("Trabalho","{Pc} abriu uma barraca de limonada no inverno.","Os amigos riram: “ninguém quer limonada no frio”.","{Ele} trocou pra limonada quente com gengibre.","Vendeu tudo antes do meio-dia."),
("Trabalho","{Pc} aceitou fazer um bolo pra cem pessoas em uma noite.","A família riu: “não vai dar tempo”.","{Ele} usou uma banheira limpa como forma.","O bolo ficou ótimo, mas ninguém quis saber da forma."),
# Família
("Família","{Pc} tentou ensinar a avó a usar o celular.","O primo riu: “ela nunca vai aprender”.","Em uma semana, a avó tinha mais seguidores que a família inteira.","Agora é a avó que dá aula pra {ele}."),
("Família","{Pc} prometeu cozinhar o almoço de domingo.","A família riu: “vai ser miojo”.","{Ele} seguiu a receita da bisavó, guardada num caderno velho.","Foi o melhor almoço do ano e virou tradição."),
("Família","{Pc} disse que ia ganhar uma discussão do pai.","A mãe riu: “ninguém ganha dele”.","{Ele} usou as mesmas frases que o pai falava antigamente.","O pai ficou sem resposta pela primeira vez."),
("Família","{Pc} tentou fazer o irmão mais novo dormir cedo.","A mãe riu: “impossível”.","{Ele} leu o livro mais chato da estante, bem devagar.","O irmão dormiu em cinco minutos, e {ele} em seis."),
("Família","{Pc} adotou uma tartaruga.","O pai riu: “tartaruga é sem graça”.","A tartaruga aprendeu a vir correndo com o barulho do saco de alface.","Virou a pet mais pontual da família."),
("Família","{Pc} organizou um churrasco sem carvão.","O tio riu: “churrasco sem fogo?”.","{Ele} pegou emprestada a churrasqueira elétrica do vizinho.","Foi o primeiro churrasco em que ninguém chorou de fumaça."),
("Família","{Pc} quis montar a árvore genealógica da família.","A avó riu: “vai faltar papel”.","{Ele} descobriu que a família tinha mais de trezentos primos.","A árvore virou uma floresta na parede da sala."),
("Família","{Pc} prometeu não brigar com a irmã por uma semana.","A mãe riu: “nem um dia”.","{Osdois} combinaram de conversar só por bilhetinhos.","No sétimo dia, brigaram por causa da letra feia."),
("Família","{Pc} levou a família inteira pra acampar.","O pai riu: “ninguém sabe montar barraca”.","A barraca caiu três vezes e todo mundo dormiu no carro.","Foi a viagem que a família mais lembra."),
("Família","{Pc} começou a guardar as moedas do troco num cofrinho.","O irmão riu: “moeda não vale nada”.","Em um ano, o cofrinho precisava de duas pessoas pra ser carregado.","Deu pra pagar a viagem de férias."),
# Esporte
("Esporte","{Pc} entrou num campeonato de embaixadinhas sem treinar.","O juiz riu: “vai deixar cair na primeira”.","{Ele} usou uma bola murcha que quase não quicava.","Ganhou porque a bola não tinha força pra fugir."),
("Esporte","{Pc} decidiu correr uma maratona de chinelo.","Os corredores riram: “não passa do primeiro quilômetro”.","O chinelo arrebentou no meio e {ele} seguiu de meia.","Chegou por último, mas com a maior torcida."),
("Esporte","{Pc} desafiou um computador no xadrez.","O público riu: “máquina não erra”.","{Ele} jogou tão sem lógica que o computador travou.","Empatou por falta de energia."),
("Esporte","{Pc} prometeu fazer cem flexões por dia.","O amigo riu: “nem dez”.","{Ele} fazia uma flexão a cada comercial da TV.","No fim do mês, sabia todos os comerciais de cor."),
("Esporte","{Pc} montou um time de futebol só com vizinhos idosos.","O time da rua riu: “vovôs no campo?”.","Eles jogavam parados, mas tocavam a bola sem errar.","Ganharam de três a zero sem suar."),
("Esporte","{Pc} tentou aprender skate em um dia.","A irmã riu: “vai cair muito”.","{Ele} caiu quarenta vezes e levantou quarenta e uma.","No fim do dia, já descia a rua de pé."),
("Esporte","{Pc} desafiou o cachorro pra uma corrida.","O dono do cachorro riu: “não tem chance”.","{Ele} jogou a bolinha pro lado contrário no meio da corrida.","Ganhou a corrida e perdeu a amizade do cachorro."),
("Esporte","{Pc} quis nadar até a boia mais longe da praia.","O salva-vidas riu: “vai cansar no meio”.","{Ele} foi de boia em boia, descansando em cada uma.","Chegou e pediu pra voltar de barco."),
("Esporte","{Pc} virou juiz da pelada do bairro.","Os jogadores riram: “juiz aqui apanha”.","{Ele} apitava com um apito de brinquedo que tocava música.","Ninguém conseguia brigar rindo."),
("Esporte","{Pc} jurou que ia ganhar do tio campeão de pingue-pongue.","O tio riu: “nunca perdi”.","{Ele} treinou um mês inteiro contra a parede da garagem.","Fez um ponto e comemorou como se fosse o título."),
# Aventura
("Aventura","{Pc} tentou dar a volta no quarteirão sem o mapa do celular.","O amigo riu: “vai se perder”.","{Ele} se perdeu e achou uma padaria que ninguém conhecia.","Hoje é a padaria preferida do bairro."),
("Aventura","{Pc} achou um mapa do tesouro no sótão.","A família riu: “é desenho de criança”.","{Ele} seguiu o mapa e cavou embaixo da árvore do quintal.","Achou o brinquedo preferido que tinha enterrado na infância."),
("Aventura","{Pc} resolveu viajar só com o que cabia nos bolsos.","O amigo riu: “nem a escova de dente cabe”.","{Ele} usou uma jaqueta com vinte bolsos.","Voltou da viagem com mais bolsos do que roupa."),
("Aventura","{Pc} quis escalar a montanha mais alta da cidade.","O vizinho riu: “aquilo é um morro”.","{Ele} levou mochila, corda e bandeira.","Chegou ao topo em quinze minutos e fincou a bandeira mesmo assim."),
("Aventura","{Pc} entrou no barco errado nas férias.","O marinheiro riu: “esse barco vai pra outra ilha”.","A outra ilha tinha a praia mais bonita da viagem.","{Ele} nunca mais quis o barco certo."),
("Aventura","{Pc} decidiu acampar no próprio quintal.","A família riu: “isso não é aventura”.","Um ouriço, dois gatos e um temporal visitaram a barraca à noite.","Foi a aventura mais selvagem da vida {dele}."),
("Aventura","{Pc} quis atravessar o lago numa boia de pato.","O pescador riu: “o pato vai afundar”.","O pato aguentou e ainda passou um caiaque.","A boia de pato ganhou lugar de honra na sala."),
("Aventura","{Pc} entrou num labirinto de milho.","Os amigos riram: “é só seguir a parede”.","{Ele} saiu do outro lado três horas depois, com uma espiga em cada mão.","Não achou a saída, mas achou o almoço."),
("Aventura","{Pc} jurou que ia ver o nascer do sol na praia.","A turma riu: “você não acorda cedo”.","{Ele} decidiu passar a noite em claro na areia.","Dormiu cinco minutos antes de o sol nascer."),
("Aventura","{Pc} entrou num trem sem saber o destino.","O cobrador riu: “nem sabe pra onde vai”.","O trem parou numa cidade em pleno festival de doces.","{Ele} voltou com três quilos a mais de felicidade."),
# Mistério
("Mistério","Toda noite, {P} ouvia batidas na parede.","O vizinho riu: “casa velha faz barulho”.","Era um pica-pau que tinha feito ninho do lado de fora.","O pica-pau virou o despertador oficial da casa."),
("Mistério","As meias {doP} sumiam uma de cada vez.","A família riu: “a máquina come meia”.","Embaixo da cama tinha um ninho de meias feito pelo cachorro.","O mistério das meias sem par foi resolvido."),
("Mistério","O bolo {doP} sumiu da geladeira de madrugada.","Todo mundo riu: “não fui eu”.","{Ele} espalhou farinha no chão pra achar as pegadas.","As pegadas eram {dele}: {ele} come dormindo."),
("Mistério","{Pc} recebeu uma carta sem remetente.","O carteiro riu: “deve ser propaganda”.","Era uma carta que {ele} tinha escrito numa cápsula do tempo dez anos antes.","A carta só dizia: “não esquece de regar a planta”."),
("Mistério","A luz do quarto {doP} acendia sozinha.","O eletricista riu: “fantasma não existe”.","Era o gato pisando no interruptor pra pedir comida.","O fantasma tinha bigode e fome."),
("Mistério","{Pc} achou uma porta trancada no porão.","A família riu: “é só um armário”.","{Ele} achou a chave e abriu.","Era só um armário mesmo, cheio de fotos antigas da família."),
("Mistério","{Pc} ouvia alguém cantando no banheiro vazio.","O irmão riu: “é coisa da sua cabeça”.","Era o rádio do vizinho, com o som passando pelo cano.","Agora {ele} canta junto toda manhã."),
("Mistério","O relógio da sala {doP} andava pra trás.","O relojoeiro riu: “isso não existe”.","Alguém tinha pendurado o relógio de cabeça pra baixo.","Foi o único dia em que {ele} chegou cedo em tudo."),
("Mistério","Toda manhã aparecia uma flor na porta {doP}.","A vizinha riu: “é um admirador secreto”.","Era a cabra do vizinho, que comia o jardim e deixava uma flor de presente.","O admirador secreto tinha quatro patas."),
("Mistério","{Pc} achou pegadas gigantes no quintal.","O pai riu: “é um pé-grande”.","Eram as galochas do avô, que tinha ido buscar manga no escuro.","O pé-grande da família usa dentadura."),
# Tecnologia
("Tecnologia","{Pc} tentou ensinar o robô aspirador a dançar.","O irmão riu: “robô não tem ritmo”.","O robô batia nos móveis no ritmo da música.","Virou o dançarino mais famoso da rua."),
("Tecnologia","{Pc} ficou um mês sem internet.","Os amigos riram: “não aguenta dois dias”.","{Ele} aprendeu violão, plantou tomate e fez pão.","Quando a internet voltou, postou tudo."),
("Tecnologia","{Pc} tentou falar com o assistente de voz em outra língua.","A irmã riu: “ele não vai entender”.","O assistente respondeu tocando uma música aleatória.","A música era perfeita pro momento."),
("Tecnologia","{Pc} programou as luzes da casa pra acender sozinhas.","O pai riu: “vai dar errado”.","As luzes passaram a acender a cada espirro.","Agora a família sabe quem está gripado."),
("Tecnologia","{Pc} jurou que ia zerar um jogo em um fim de semana.","O primo riu: “esse jogo leva meses”.","{Ele} zerou no domingo à noite.","E descobriu que era só a primeira parte."),
("Tecnologia","{Pc} quis que um drone entregasse pipoca no sofá.","O pai riu: “vai sujar a casa toda”.","O drone entregou a pipoca, e metade caiu no caminho.","O cachorro amou a tecnologia."),
("Tecnologia","{Pc} tentou tirar a selfie perfeita.","A amiga riu: “nenhuma vai prestar”.","{Ele} tirou trezentas fotos seguidas.","E postou a primeira."),
("Tecnologia","{Pc} deixou o corretor automático escrever uma mensagem pra mãe.","O irmão riu: “vai sair besteira”.","“Te amo” virou “tem amora”.","A mãe apareceu com um pote de amora."),
("Tecnologia","{Pc} montou um computador com peças do lixo eletrônico.","Os colegas riram: “nem liga”.","O computador ligou e rodou tudo.","Só não desligava mais."),
("Tecnologia","{Pc} fez a geladeira avisar quando o leite acaba.","A família riu: “geladeira não fala”.","{Ele} instalou um sensor ligado numa buzina.","A geladeira agora buzina sempre que alguém abre a porta."),
# Bichos
("Bichos","O papagaio {doP} aprendeu a imitar o toque do celular.","A família riu: “é só um papagaio”.","Todo mundo passou a semana atendendo um celular que não tocava.","O papagaio ganhou a discussão."),
("Bichos","{Pc} ensinou o gato a usar o vaso sanitário.","A visita riu: “gato não faz isso”.","O gato aprendeu, e ainda dava descarga.","A conta de água triplicou."),
("Bichos","{Pc} tentou levar o peixinho pra passear.","O vizinho riu: “peixe não passeia”.","{Ele} levou o aquário num carrinho de feira pela praça.","O peixe virou celebridade no bairro."),
("Bichos","O cachorro {doP} fugia toda tarde.","O vizinho riu: “ele foge pra brincar”.","{Ele} seguiu o cachorro e viu que ele levava a vizinha idosa até a padaria.","O cachorro tinha um emprego."),
("Bichos","{Pc} achou que a galinha estava botando menos ovos.","O fazendeiro riu: “galinha não faz greve”.","Era o cachorro que pegava os ovos e escondia no sofá.","O sofá estava chocando."),
("Bichos","{Pc} quis que o hamster gerasse energia correndo na rodinha.","O irmão riu: “não acende nem uma lâmpada”.","O hamster correu a noite toda e carregou o celular em um por cento.","Foi o um por cento mais suado da história."),
("Bichos","Um pombo começou a seguir {P} todo dia.","O amigo riu: “é perseguição”.","{Ele} comia pão de queijo no ponto de ônibus toda manhã.","O pombo era só fã de pão de queijo."),
("Bichos","{Pc} tentou dar banho no gato.","A família riu: “o gato vai vencer”.","O gato fugiu, molhou a casa inteira e voltou seco.","No fim, só {ele} tomou banho."),
("Bichos","{Pc} adotou um cachorro que tinha medo de tudo.","O vizinho riu: “esse aí não serve pra guarda”.","Um ladrão tentou entrar e o cachorro latiu de medo tão alto que o ladrão fugiu.","Medo também protege a casa."),
("Bichos","A vaca {doP} só dava leite ouvindo música.","O fazendeiro riu: “vaca não ouve música”.","{Ele} colocou sertanejo e a produção dobrou.","Agora a vaca tem playlist."),
# Comida
("Comida","{Pc} prometeu comer só salada por uma semana.","A família riu: “nem um dia”.","{Ele} fez salada de batata frita, de pizza e de bolo.","Tecnicamente, foi uma semana de salada."),
("Comida","{Pc} tentou fazer pão pela primeira vez.","O padeiro riu: “vai virar pedra”.","O pão ficou tão duro que serviu de peso de porta.","Na segunda tentativa, ficou perfeito."),
("Comida","{Pc} entrou num concurso de comer pimenta.","Os competidores riram: “você nem gosta de picante”.","{Ele} levou um copo de leite escondido na manga.","Ficou em terceiro e ganhou o prêmio de melhor estratégia."),
("Comida","{Pc} tentou fazer brigadeiro sem chocolate.","A amiga riu: “aí não é brigadeiro”.","{Ele} usou café e chamou de brigadeiro de padaria.","Virou o doce mais pedido da festa."),
("Comida","{Pc} cozinhou feijão sem panela de pressão.","A avó riu: “vai levar o dia todo”.","Levou o dia todo.","Mas foi o feijão mais elogiado da família."),
("Comida","{Pc} montou o maior sanduíche do bairro.","O padeiro riu: “não cabe na boca”.","{Ele} usou um pão de dois metros e chamou os vizinhos.","Cada vizinho comeu um pedaço e virou festa."),
("Comida","{Pc} tentou abrir o pote de pepino que ninguém conseguia.","A família riu: “está colado”.","{Ele} bateu a tampa três vezes na mesa e girou.","Abriu de primeira, e ninguém na casa gosta de pepino."),
("Comida","{Pc} jurou que fazia o melhor café do mundo.","O vizinho riu: “café é tudo igual”.","O vizinho provou e pediu a receita.","O segredo era a xícara da avó."),
("Comida","{Pc} levou marmita de feijoada pra praia.","A turma riu: “feijoada no calor?”.","Na hora do almoço, todo mundo pediu um pouco.","A marmita acabou antes do picolé."),
("Comida","{Pc} fez uma torta alta demais pro forno.","O irmão riu: “vai ficar crua”.","{Ele} assou cada andar separado e montou depois.","A torta precisou de escada pra ser cortada."),
]
assert len(T)==100, len(T)
M_roles=["o padeiro","o professor","o motorista","o vovô","o menino","o taxista","o cozinheiro","o jogador","o mecânico","o pescador"]
F_roles=["a padeira","a professora","a motorista","a vovó","a menina","a taxista","a cozinheira","a jogadora","a mecânica","a pescadora"]
M_names=["Zé","Juca","Tonhão","Beto","Dudu","Caio","Nino","Biel","Lelo","Tião","Rafa","Guto","Téo","Davi","Juninho","Chico","Leleco","Vavá","Bento","Pipo","Toninho","Fred","Edu","Joca","Lipe","Nando","Rui","Sandro","Tito","Vini","Mané","Quinzinho","Lucão","Paulinho","Serginho","Tavinho","Dinho","Renatão","Bira","Otávio","Kiko","Zeca","Murilo","Fabinho","Jorginho","Cadu","Gui","Nico","Mateus","Duda"]
F_names=["Cida","Lurdinha","Bia","Duda","Nina","Malu","Tina","Rosinha","Lia","Carol","Mari","Dona Neusa","Teca","Gabi","Lulu","Preta","Jaque","Bel","Tati","Zuzu","Neide","Fafá","Celinha","Leninha","Vivi","Sol","Clarinha","Joana","Mila","Rita","Glória","Fernandinha","Isa","Kika","Dora","Lia Flor","Mag","Nanda","Olívia","Paulinha","Quel","Rô","Sandrinha","Telma","Úrsula","Valéria","Wanda","Yasmin","Zilda","Aninha"]
P=[]
for i in range(50):
    P.append((f"{M_roles[i%10]} {M_names[i]}","m"))
    P.append((f"{F_roles[i%10]} {F_names[i]}","f"))
assert len(P)==100
def fmt(s,p,g):
    m=g=="m"
    d=dict(P=p,Pc=p[0].upper()+p[1:],doP=("do " if m else "da ")+p[2:],Ele="Ele" if m else "Ela",ele="ele" if m else "ela",dele="dele" if m else "dela",Osdois="Os dois" if m else "As duas")
    return s.format(**d)
def lc(x): return x[0].lower()+x[1:]
rows=[]
for ti,(tema,a,b,c,e) in enumerate(T):
    for pi,(p,g) in enumerate(P):
        parts=[fmt(x,p,g) for x in (a,b,c,e)]
        rows.append((tema,p[2:],*parts))
random.Random(42).shuffle(rows)
assert len(set(r[2:] for r in rows))==10000
wb=Workbook();ws=wb.active;ws.title="Como usar"
info=["10 MIL HISTÓRIAS PRONTAS PRA MODELAR — Shorts 3D Academy","",
"Cada linha da aba “Histórias” é uma história completa na fórmula do método: frase absurda, alguém ri, a virada e o final irônico.",
"A última coluna já traz o pedido pronto pra colar no Claude, com a skill instalada.","",
"Como usar:","1. Vá na aba “Histórias” e use o filtro da coluna “Tema” pra achar o estilo do seu canal.",
"2. Copie a célula da coluna “Pedido pronto” e cole no chat do Claude.",
"3. Troque o protagonista pelo personagem do seu canal, se quiser.",
"4. Revise as cenas com o Kit de Conserto.","",
"Como as histórias foram montadas: 100 enredos originais em 10 temas, cada um contado com 100 protagonistas diferentes. Use como modelo e mude os detalhes pra deixar com a sua cara.",
"As histórias são de ficção e humor. Nenhuma é sobre pessoa real."]
for i,t in enumerate(info,1): ws.cell(i,1,t)
ws["A1"].font=Font(bold=True,size=14);ws.column_dimensions["A"].width=120
h=wb.create_sheet("Histórias")
cols=["Nº","Tema","Protagonista","1. Frase absurda","2. Alguém ri","3. A virada","4. Final irônico","Pedido pronto (cole no Claude)"]
h.append(cols)
for n,r in enumerate(rows,1):
    tema,prot,a,b,c,e=r
    h.append([n,tema,prot,a,b,c,e,PRE+" ".join([a,b,"A virada: "+lc(c),"Final: "+lc(e)])])
fill=PatternFill("solid",fgColor="2F8FE0")
for c in h[1]: c.font=Font(bold=True,color="FFFFFF");c.fill=fill;c.alignment=Alignment(vertical="center",wrap_text=True)
for col,w in zip("ABCDEFGH",[7,13,24,42,34,46,40,90]): h.column_dimensions[col].width=w
h.freeze_panes="A2";h.auto_filter.ref=f"A1:H{len(rows)+1}"
wb.save("Bonus-10-mil-historias-prontas.xlsx");print("ok",len(rows))
