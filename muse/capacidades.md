# Capacidades do Muse - entrevista do Zé (2026-12-07)

Respostas honestas, incluindo o que NÃO consigo fazer. Li a seção "Privacidade"
do BEM-VINDO.md e concordo: este repositório é público; fotos, vídeo selfie,
gravação de voz, ficha de rosto e qualquer modelo do Zé NUNCA vão para cá.
No GitHub vão só vídeos e áudios finais.

## Aviso importante sobre o material

Até este momento, as fotos, o vídeo selfie e a gravação de voz do Zé NÃO
chegaram a esta conversa (biblioteca de mídia vazia, nenhum anexo recebido).
Sem esse material eu não gero a ficha, o clipe nem a narração "do Zé", porque
sairia uma pessoa genérica fingindo ser ele. A prova prática fica pendente
até o material chegar aqui no chat.

## A. O Zé como personagem

1. **Do que preciso:** 3 a 6 fotos nítidas e recentes: frente, três quartos
   (esquerda e direita), perfil, uma de corpo/meio corpo, sempre sem filtro,
   sem óculos de sol, rosto descoberto, luz difusa de frente (janela),
   fundo simples. Um vídeo selfie curto girando o rosto devagar ajuda muito.
   Atrapalha: filtro de beleza, luz dura de cima, ângulo de baixo, foto
   antiga com outro cabelo/barba, rosto pequeno no quadro, óculos escuros.
2. **Consistência:** não tenho um "modelo de rosto" treinado e permanente.
   O método é: ficha de personagem em imagem (gerada a partir das fotos,
   guardada só no chat/workspace privado) + a MESMA imagem de referência e
   a MESMA descrição palavra por palavra em toda geração. Isso mantém o
   personagem bem parecido entre clipes e entre dias, mas não é identidade
   perfeita: cada geração é uma reinterpretação, e o resultado é uma imagem
   nova, não uma cópia exata da pessoa. Eu confiro frames de cada clipe e
   aponto quando desviar.
3. **Estilo:** realista cinematográfico é o caminho e é onde a semelhança
   se sustenta melhor para o padrão da marca. 3D de animação perdoa mais
   desvio de rosto, mas foge do padrão premium atual.
4. **Cenários e roupa:** sim. Com a referência fixa e a roupa padrão descrita
   (camiseta preta lisa), coloco o Zé em padaria, oficina, salão, rua de
   comércio do interior e estúdio preto com luz dourada.
5. **Vários personagens na cena:** consigo, mas é o ponto mais fraco.
   Cada geração reinterpreta todos os rostos, e quanto mais rostos em
   close, maior o desvio. Foi o que aconteceu no Pedido 1: os clipes 02 e
   03 foram gerados só com descrição em texto, sem referência visual, então
   saíram dois homens diferentes. Como evitar: ficha de referência de CADA
   personagem fixo, descrições idênticas palavra por palavra, no máximo
   2 rostos em destaque por clipe, conferir frames e regerar o que desviar
   (regeração conta no limite de clipes da mensagem).

## B. A voz do Zé

6. **Clonagem de voz: NÃO consigo.** Minha ferramenta de voz só usa vozes
   de sistema prontas; não tenho clonagem da voz do usuário disponível
   nesta sessão, com nenhuma quantidade de gravação. Não vou fingir que
   uma voz de sistema é a voz do Zé.
7. **Voz de sistema em pt-BR:** sim, natural em português do Brasil, mas
   sem o sotaque do Zé. Controle: velocidade ajustável, pausas e emoção
   pela pontuação e pela escrita do texto (pergunta, exclamação, reticências).
   Não há controle fino de emoção por parâmetro.
8. **Fala sincronizada olhando para a câmera:** o gerador de vídeo cria
   fala sintetizada genérica com movimento de boca aproximado; não é a voz
   do Zé e a sincronia não é garantida quadro a quadro. Falas curtas
   (uma frase de até ~8 segundos) funcionam melhor. Para o padrão do
   perfil, recomendo: cena gerada por mim + narração por cima na edição
   do Claude, em vez de fala sincronizada gerada.
9. **Só áudio (narração MP3):** sim, é o uso mais confiável. Gero MP3 de
   narração em pt-BR com voz de sistema, em trechos que junto num arquivo
   só; na prática, narrações de reel (30 a 90 segundos) sem problema, e
   textos longos em partes. Limitação repetida: não é a voz clonada do Zé.
   Se a voz dele for indispensável, o caminho é ele gravar a narração no
   celular e o Claude montar por cima; eu ajudo com roteiro e limpeza.
10. **Entrega em base64 no GitHub:** sim, mesmo protocolo dos vídeos
    (partes de até 700.000 caracteres + .sha256), como já provei no
    Pedido 1, cujos hashes conferiram.

## C. Direção

11. **Lista de planos:** sigo a descrição de plano e movimento de câmera
    no pedido (close, médio, aberto, push-in, parallax etc.), mas a
    geração é uma reinterpretação, não animação quadro a quadro de um
    storyboard. Aceito UMA imagem de referência/primeiro quadro para
    animar; não tenho controle garantido de "último quadro exato".
12. **Continuar um clipe:** sim, extraindo o último quadro e usando como
    imagem inicial do próximo clipe (ou retomando o contexto da geração).
    A emenda fica boa, mas não é continuação perfeita de movimento.
13. **Limites observados:** clipes de ~10 segundos, verticais 720x1280,
    24 fps (não 1080x1920; o Claude pode ampliar na edição). Até 6 clipes
    gerados por mensagem do Zé. Não tenho um número garantido "por dia"
    para prometer; o limite prático é o de 6 por pedido/mensagem.

## D. Limites e segurança

14. **Regras da Meta:** o Zé autorizou aqui, como dono da conta, o uso do
    próprio rosto e voz só nos vídeos do perfil Vibe Coding Process, e eu
    registro essa autorização como limite do meu trabalho. Não tenho uma
    confirmação oficial para citar sobre selo de IA: plataformas da Meta
    podem rotular conteúdo gerado por IA, então a recomendação é o perfil
    declarar o uso de IA na legenda quando o Zé aparecer gerado.
15. **Onde fica guardado:** fotos e gravações ficam na conversa e no meu
    workspace privado; não crio modelo de rosto nem de voz. Nada disso vai
    para este repositório público. No GitHub, só vídeos e áudios finais.

## E. Prova prática

16. **Ficha de personagem:** pendente do material (fotos/vídeo) no chat.
    Com ele, gero a ficha (frente, três quartos, perfil, sorrindo, sério,
    surpreso, camiseta preta lisa, fundo escuro, luz quente dourada) e
    mostro só no chat, nunca neste repositório.
17. **Clipe de 8s falando:** pendente do material; e mesmo com ele, a fala
    seria voz sintetizada genérica, não a voz clonada do Zé (ver item 8).
18. **Narração só em áudio:** consigo gerar já, mas com voz de sistema,
    não com a voz do Zé (ver itens 6 e 9). Não entrego como se fosse ele.

Quando o material chegar no chat, executo 16 e 17 e entrego
`teste-ze-01.mp4` e `teste-ze-narracao.mp3` em base64 em
`muse/clipes/teste-ze/`, cada um com seu `.sha256`, deixando claro no
relatório qual voz foi usada na narração.
