from base import *
PRE="Usa a skill de desenho animado e faz um short de 20 segundos, com bonecos em 3D, contando essa história: "
N=[
("Curiosidades","Fatos reais que fazem a pessoa dizer “não acredito”.","fato",[
("Cleópatra e o iPhone","Cleópatra viveu mais perto do lançamento do iPhone do que da construção da Grande Pirâmide. Um turista ri: “impossível, ela é do tempo das pirâmides”. A virada: a pirâmide de Gizé tem uns 4.500 anos e Cleópatra viveu há uns 2.000. Final: até a Cleópatra achava as pirâmides antigas."),
("A torre que cresce","A Torre Eiffel fica mais alta no verão. O guia ri: “torre de ferro não cresce”. A virada: com o calor o ferro dilata e ela ganha alguns centímetros. Final: no inverno ela volta ao tamanho normal, de castigo."),
("A universidade mais velha que os astecas","Uma faculdade inglesa é mais antiga que o Império Asteca. O professor ri: “os astecas são muito mais antigos”. A virada: Oxford já tinha aulas por volta de 1096, e Tenochtitlán foi fundada em 1325. Final: os astecas eram os calouros."),
("O dia mais longo que o ano","Em Vênus, um dia dura mais que um ano. O astronauta ri: “isso não faz sentido”. A virada: Vênus gira tão devagar que dá a volta no Sol antes de completar uma volta em si mesmo. Final: lá, o aniversário chega antes do amanhecer."),
("Banana radioativa","A banana é levemente radioativa. A vizinha ri: “então eu como lixo nuclear no café?”. A virada: ela tem potássio, e um tipo de potássio solta um pouquinho de radiação, inofensivo. Final: pode comer, só não vira super-herói."),
("A nuvem pesada","Uma nuvem comum pode pesar centenas de toneladas. A criança ri: “nuvem é leve, ela flutua”. A virada: a água está espalhada em gotas minúsculas que o ar quente segura. Final: tem um caminhão de toneladas passando em cima da sua cabeça."),
("O maior fabricante de pneus","A LEGO já foi a maior fabricante de pneus do mundo. O mecânico ri: “pneu de brinquedo não conta”. A virada: em quantidade de pneus, a LEGO fabricava milhões por ano, mais que qualquer montadora. Final: o maior pneu da história cabe na palma da mão."),
("Napoleão não era baixinho","Napoleão não era baixinho. O soldado ri: “todo mundo sabe que ele era pequeno”. A virada: ele tinha cerca de 1,69 m, normal pra época; a confusão veio da diferença entre a polegada francesa e a inglesa e da propaganda inglesa. Final: perdeu em Waterloo e na fama também."),
("O mel que não estraga","Arqueólogos acharam mel em tumbas egípcias que ainda dava pra comer. O cozinheiro ri: “nada dura milhares de anos”. A virada: o mel tem pouca água e é ácido, e quase nenhum micróbio sobrevive nele. Final: o pote durou mais que o faraó."),
("O som que não existe no espaço","No espaço, uma explosão gigante não faz barulho nenhum. O piloto ri: “nos filmes faz um estrondo”. A virada: o som precisa de ar pra viajar, e no espaço quase não tem ar. Final: os filmes mentiram, mas ficou mais legal."),
]),
("Animais","Bichos com habilidades que parecem inventadas.","fato",[
("Três corações","O polvo tem três corações. O pescador ri: “nem bicho grande tem isso”. A virada: dois corações bombeiam sangue pras brânquias e um pro resto do corpo, e o sangue dele é azul. Final: quando ele se apaixona, é em triplo."),
("O corvo vingativo","Corvos lembram do seu rosto e podem guardar rancor. O homem ri: “passarinho não tem memória”. A virada: cientistas de Seattle usaram máscaras e os corvos lembraram de quem os capturou por anos, e até avisaram outros corvos. Final: nunca brigue com um corvo."),
("O flamingo branco","O flamingo nasce cinza e fica rosa por causa da comida. A garça ri: “ele nasceu rosa”. A virada: os camarõezinhos e algas que ele come têm pigmento que colore as penas. Final: você é o que você come, e ele é a prova."),
("As lontras de mãos dadas","Lontras-marinhas dormem de mãos dadas. O turista ri: “isso é desenho animado”. A virada: elas se seguram pra não serem levadas pela correnteza enquanto dormem. Final: o casal mais fofo do oceano tem motivo."),
("O pedido com pedra","O pinguim pede a namorada em casamento com uma pedra. A pinguim ri: “uma pedra?”. A virada: algumas espécies montam o ninho com pedrinhas, e a melhor pedra é um presente valioso. Final: ele não deu anel, deu a casa."),
("O bicho indestrutível","Um bichinho de meio milímetro sobreviveu no espaço. O astronauta ri: “nada sobrevive lá fora”. A virada: em 2007, tardígrados foram expostos ao vácuo e alguns voltaram vivos. Final: o verdadeiro super-herói é microscópico."),
("O axolote","Um anfíbio mexicano consegue regenerar a perna. O médico ri: “ninguém cria perna nova”. A virada: o axolote regenera membros e até partes de órgãos. Final: ele não vai ao médico, ele vai ao estoque."),
("A dança das abelhas","Abelhas dançam pra contar onde tem flor. O apicultor ri: “abelha não dança”. A virada: a dança do requebrado mostra a direção e a distância da comida. Final: é o GPS mais antigo do mundo."),
("O coração gigante","O coração da baleia-azul pesa tanto quanto uma moto. O marinheiro ri: “exagero”. A virada: ele pode passar de 180 quilos e as batidas são ouvidas de longe debaixo d’água. Final: o maior coração do planeta é dela."),
("A preguiça mergulhadora","O bicho-preguiça é bom de mergulho. O macaco ri: “ele mal consegue andar”. A virada: ele nada bem e pode prender a respiração por muitos minutos, bem mais que muita gente. Final: devagar na árvore, profissional na água."),
]),
("Futebol","Histórias reais do futebol pra quem vive de bola.","fato",[
("O cachorro que achou a taça","Um cachorro encontrou a taça da Copa do Mundo. O policial ri: “cachorro detetive?”. A virada: em 1966, na Inglaterra, a taça foi roubada e o cão Pickles achou ela enrolada em jornal num jardim. Final: o herói da Copa tinha quatro patas."),
("O goleiro artilheiro","Um goleiro fez mais de cem gols. O atacante ri: “goleiro é pra defender”. A virada: Rogério Ceni bateu faltas e pênaltis no São Paulo e passou dos cem gols. Final: tinha goleiro que fazia mais gol que atacante."),
("As pernas tortas","Um jogador de pernas tortas virou bicampeão do mundo. O médico ri: “ele nem devia jogar”. A virada: Garrincha driblava como ninguém e foi peça-chave nas Copas de 1958 e 1962. Final: as pernas tortas entortaram o mundo."),
("As duas bolas na mala","O futebol chegou ao Brasil numa mala. O fiscal do porto ri: “o que é isso, duas bolas?”. A virada: Charles Miller voltou da Inglaterra em 1894 com bolas e regras do jogo. Final: a mala mais importante da história do país."),
("Três finais seguidas","Um brasileiro jogou três finais de Copa seguidas. O torcedor ri: “ninguém aguenta isso”. A virada: Cafu esteve nas finais de 1994, 1998 e 2002. Final: e na última, levantou a taça como capitão."),
("Seis vezes a melhor","Uma brasileira foi eleita a melhor do mundo seis vezes. O comentarista ri: “seis? impossível”. A virada: Marta recebeu o prêmio da FIFA seis vezes. Final: tem rei, e tem rainha."),
("O menino de 17 anos","Um garoto de 17 anos decidiu uma Copa. O técnico adversário ri: “é só uma criança”. A virada: Pelé fez gols na semifinal e na final de 1958. Final: a criança voltou pra casa campeã do mundo."),
("A taça que ficou","O Brasil ganhou uma taça pra sempre. O dirigente ri: “taça é emprestada”. A virada: quem ganhasse três Copas ficava com a Jules Rimet, e o Brasil conseguiu em 1970. Final: a taça mudou de casa de vez."),
("O silêncio do Maracanã","Duzentas mil pessoas ficaram em silêncio ao mesmo tempo. O narrador ri: “aqui só tem festa”. A virada: na final de 1950, o Uruguai virou o jogo contra o Brasil no Maracanã. Final: o estádio mais barulhento do mundo aprendeu a ficar calado."),
("A primeira Copa","A primeira Copa do Mundo quase não teve times europeus. O jornalista ri: “Copa sem Europa?”. A virada: em 1930, no Uruguai, a viagem de navio era tão longa que poucos europeus foram. Final: e o dono da casa foi o campeão."),
]),
("História do Brasil","Fatos da nossa história contados de um jeito curioso.","fato",[
("A capital fora da Europa","O Rio de Janeiro foi a capital de um reino europeu. O português ri: “capital é Lisboa”. A virada: a família real fugiu de Napoleão em 1808 e governou do Rio por anos. Final: a única capital europeia com praia de verdade."),
("O imperador de cinco anos","O Brasil teve um imperador de cinco anos. O ministro ri: “ele nem sabe ler direito”. A virada: Dom Pedro II virou imperador em 1831, quando o pai voltou pra Portugal, e assumiu o governo de fato aos 14. Final: o chefe da nação ainda tinha hora pra dormir."),
("O imperador e o telefone","Um imperador brasileiro gritou de surpresa com um telefone. O inventor ri: “calma, é só uma máquina”. A virada: Dom Pedro II testou o aparelho de Graham Bell na exposição de 1876, nos Estados Unidos. Final: segundo a história, ele disse: “isto fala!”."),
("O relógio de pulso","Um brasileiro ajudou a popularizar o relógio de pulso. O joalheiro ri: “relógio vai no bolso”. A virada: Santos Dumont precisava ver as horas pilotando, e o amigo Cartier fez um de pulso pra ele. Final: ele inventou de voar e ainda deixou a moda."),
("A cidade em 41 meses","Uma capital inteira foi construída em pouco mais de três anos. O engenheiro ri: “isso leva décadas”. A virada: Brasília foi erguida no meio do cerrado e inaugurada em 1960. Final: a cidade nasceu com pressa."),
("A árvore que deu nome","O nome do país veio de uma tinta vermelha. O navegador ri: “país com nome de tinta?”. A virada: o pau-brasil era usado pra tingir tecidos de vermelho e valia muito na Europa. Final: o Brasil nasceu com nome de árvore."),
("A primeira capital","O Rio não foi a primeira capital do Brasil. O aluno ri: “claro que foi”. A virada: Salvador foi a capital de 1549 a 1763. Final: a Bahia chegou primeiro."),
("O Cristo e os raios","O Cristo Redentor leva vários raios por ano. O turista ri: “ele é protegido”. A virada: ele fica no alto do Corcovado e é atingido algumas vezes por ano, e às vezes precisa de reparo nos dedos. Final: tem para-raios, mas não tem folga."),
("A revolta da vacina","Uma cidade inteira se revoltou contra uma vacina. O médico ri: “ninguém briga por vacina”. A virada: em 1904, no Rio, a vacinação obrigatória contra a varíola gerou dias de confusão nas ruas. Final: a varíola acabou, e a confusão ficou pra história."),
("O grito com dor de barriga","A independência foi proclamada num dia complicado pro príncipe. O cavaleiro ri: “dia de herói é dia perfeito”. A virada: relatos da época dizem que Dom Pedro estava com dor de barriga na viagem até o Ipiranga, em 1822. Final: independência ou morte, mas primeiro o banheiro."),
]),
("Terror e lendas","Lendas do folclore e histórias de ficção pra canal de mistério.","lenda",[
("A mula sem cabeça","Na noite de quinta pra sexta, ouvem um galope numa estrada vazia. O caipira ri: “é só um cavalo”. A virada: o animal passa soltando fogo onde devia ter a cabeça. Final: e o cavalo dele nunca mais saiu de casa à noite."),
("O corpo-seco","Contam que tem um homem que nem a terra quis. O coveiro ri: “lenda de vó”. A virada: na lenda, quem foi muito ruim em vida é rejeitado pela terra e vaga seco pela mata. Final: desde então, o coveiro é gentil com todo mundo."),
("A loira do banheiro","Ninguém da escola entra no banheiro depois das seis. O aluno novo ri: “bobagem”. A virada: ele bate três vezes na porta, como na lenda, e a luz pisca. Final: no dia seguinte ele virou o mais pontual da turma."),
("O boitatá","Uma cobra de fogo protege a mata. O caçador ri: “fogo na mata é só queimada”. A virada: na lenda, a cobra brilhante persegue quem quer destruir a floresta. Final: o caçador virou guarda-florestal."),
("O curupira","Os pés estão virados pra trás. O lenhador ri: “é só seguir as pegadas”. A virada: o curupira deixa pegadas ao contrário e o lenhador anda em círculos a noite toda. Final: ele saiu da mata no mesmo lugar onde entrou."),
("O redemoinho","Um redemoinho de poeira passa assobiando. O menino ri: “é só vento”. A virada: na lenda, é o saci dentro dele, e o chapéu do menino some. Final: até hoje o chapéu está desaparecido."),
("A cuca","A mãe avisa: “dorme, senão a cuca vem”. O menino ri: “a cuca não existe”. A virada: ele ouve passos e vê uma sombra de jacaré na parede. Final: era o pai fantasiado, mas o menino dormiu na hora."),
("O sétimo filho","A vila tem medo de noite de lua cheia. O forasteiro ri: “lobisomem?”. A virada: na lenda, o sétimo filho homem vira lobisomem nas sextas de lua cheia. Final: o forasteiro descobriu que era o sétimo filho."),
("O canto do rio","Os pescadores não pescam no fim da tarde. O pescador novo ri: “é o melhor horário”. A virada: ele ouve um canto bonito vindo da água, como na lenda da Iara. Final: ele voltou pra casa sem peixe e sem coragem."),
("A boneca da prateleira","A boneca muda de lugar toda noite. O irmão mais velho ri: “é você que mexe”. A virada: ele grava a noite toda e a câmera mostra a boneca no mesmo lugar, mas o celular dele mudou de quarto. Final: ninguém mexe mais em nada naquela casa."),
]),
("Infantil","Fábulas clássicas (domínio público) recontadas com moral no final.","fabula",[
("A lebre e a tartaruga","Uma tartaruga desafia a lebre pra uma corrida. A lebre ri: “eu ganho dormindo”. A virada: a lebre cochila no meio do caminho e a tartaruga segue sem parar. Final: devagar e sempre se chega na frente."),
("O leão e o ratinho","Um ratinho promete ajudar o leão um dia. O leão ri: “você, me ajudar?”. A virada: o leão cai numa rede e o ratinho rói as cordas. Final: não existe amigo pequeno demais."),
("A cigarra e a formiga","A cigarra canta o verão inteiro. Ela ri da formiga que só trabalha. A virada: chega o inverno e quem guardou comida foi a formiga. Final: tem hora de cantar e hora de guardar."),
("O menino e o lobo","Um menino grita “lobo!” só de brincadeira. A vila corre e ele ri. A virada: o lobo aparece de verdade e ninguém acredita mais nele. Final: quem mente perde a confiança."),
("A raposa e as uvas","Uma raposa vê uvas bem altas. Ela pula, pula e não alcança. A virada: ela vai embora dizendo que as uvas estavam verdes. Final: desdenhar é mais fácil que admitir."),
("O corvo e o queijo","Um corvo segura um queijo no bico. A raposa elogia a voz dele. A virada: ele abre o bico pra cantar e o queijo cai. Final: cuidado com quem elogia demais."),
("A galinha dos ovos de ouro","Uma galinha bota um ovo de ouro por dia. O dono ri: “vou pegar todos de uma vez”. A virada: ele abre a galinha e não tem nada lá dentro. Final: a ganância acaba com o que é bom."),
("O sol e o vento","O vento aposta que tira o casaco de um viajante. O sol ri. A virada: quanto mais o vento sopra, mais o viajante se agasalha; o sol esquenta e ele tira sozinho. Final: gentileza convence mais que força."),
("O cão e o reflexo","Um cão atravessa o rio com um osso. Ele vê outro cão na água com um osso maior. A virada: ele late pro reflexo e o osso dele cai no rio. Final: quem quer tudo pode ficar sem nada."),
("O rato do campo e o da cidade","O rato da cidade ri da vida simples do primo do campo. A virada: na cidade tem banquete, mas também tem gato atrás de cada porta. Final: melhor pouco com paz do que muito com medo."),
]),
]
P=[cover("BÔNUS · PRIMEIROS 50","Pedidos <span>por nicho</span><br>60 pedidos prontos","6 nichos com 10 pedidos cada, prontos pra copiar e colar no Claude.")]
P.append(page("""<div class="k">Como usar</div><h2>Escolha o seu <span>nicho</span></h2><div class="bar"></div>
<ol><li><b>Escolha um nicho</b> e fique nele por um tempo. Canal com tema definido é mais fácil de reconhecer.</li>
<li><b>Copie o pedido</b> do jeito que está e cole no chat do Claude, com a skill instalada.</li>
<li><b>Revise as cenas</b> com o Kit de Conserto.</li>
<li><b>Mude as palavras</b> pra deixar com a sua cara, depois que pegar o jeito.</li></ol>
<table><tr><th>Nicho</th><th>Tipo de história</th></tr>"""+''.join(f'<tr><td><b>{esc(n)}</b></td><td>{esc(d)}</td></tr>' for n,d,_,_ in N)+"""</table>
<div class="warn"><b>Confira antes de publicar.</b> Nos nichos de fatos (curiosidades, animais, futebol e história), confirme cada informação em uma fonte confiável. As falas dos personagens são dramatizações. Terror e lendas são folclore e ficção. As fábulas infantis são de domínio público.</div>"""))
for n,d,t,items in N:
    for i in range(0,10,5):
        blk=''.join(f'<h3>{j:02d}. {esc(ti)}</h3><div class="copy"><b>Copie e cole</b>{esc(PRE+tx)}</div>' for j,(ti,tx) in enumerate(items[i:i+5],i+1))
        P.append(page(f'<div class="k">{esc(n)} · {i+1} a {i+5}</div><div class="bar"></div>'+blk))
build("Bonus-Pedidos-por-Nicho",P)
