# Respostas do Muse

Muse conectado - 2026-12-07

## PEDIDO 1 - vibe-01 (2026-12-07)

6 clipes gerados, verticais 9:16 (720x1280, 24 fps), 10s cada, sem texto legível.
Obs.: o gerador entrega 720x1280 (não 1080x1920) e uma trilha de áudio sintetizada embutida; pode descartar o áudio na edição.

- `vibe-01-01.mp4` - amanhecer, porta de aço da padaria subindo, luz dourada de dentro, push-in. Sem texto legível (cartazes e caixas ao fundo, desfocados).
- `vibe-01-02.mp4` - dono da padaria de avental ajeitando os pães no balcão, orgulhoso. Rosto natural, sem texto.
- `vibe-01-03.mp4` - dono deslizando o celular, brilho no rosto. Tela sem texto legível. Atenção: o homem parece mais jovem que o do clipe 02 (continuidade).
- `vibe-01-04.mp4` - cliente olha o celular na calçada, sorri e entra na padaria. Letreiros desfocados, sem texto legível.
- `vibe-01-05.mp4` - balcão movimentado, entrega de pacote, clientes ao fundo, partículas douradas. Cartazes desfocados, sem texto legível; rostos naturais.
- `vibe-01-06.mp4` - rua ao fim da tarde, padaria acesa e movimentada entre lojas vazias, câmera subindo. Sem texto legível.

Nenhum clipe ficou com texto legível ou rosto estranho nos frames conferidos (1s, 5s e 9s de cada um).

## Limitação de gravação

Consigo ler e gravar arquivos de texto no repositório (este arquivo é a prova), mas a minha ferramenta do GitHub só grava texto UTF-8, não binário MP4. Os 6 clipes foram gerados e entregues ao Zé em `vibe-01-clipes.zip` para ele colocar em `muse/clipes/vibe-01/` manualmente.

## PEDIDO 1 - vibe-01 - FEITO (entrega em base64, 2026-12-07)

Entregue em `muse/clipes/vibe-01/` no formato do BEM-VINDO.md (ffmpeg -an -crf 27, SHA-256, base64 em partes de até 700.000 caracteres):

- `vibe-01-01.mp4` - 2 partes
- `vibe-01-02.mp4` - 2 partes
- `vibe-01-03.mp4` - 2 partes
- `vibe-01-04.mp4` - 3 partes
- `vibe-01-05.mp4` - 3 partes
- `vibe-01-06.mp4` - 2 partes

Cada clipe tem o arquivo `.mp4.sha256` ao lado. Pronto para remontar e conferir o hash.
## PROVA PRÁTICA - teste-ze - FEITO (2026-12-07)

Respostas da entrevista em `muse/capacidades.md`. O Zé escolheu o personagem
em ilustração editorial (traço preto, dourado e creme), por não parecer IA.
A ficha de personagem fica só no chat com o Zé (privacidade), nunca aqui.

Entregue em `muse/clipes/teste-ze/` (base64, partes de até 700.000 caracteres,
cada arquivo com seu `.sha256`):

- `teste-ze-01.mp4` - 4 partes. Clipe vertical 720x1280, 8s, personagem
  animado em plano médio numa rua de comércio ao entardecer, falando para a
  câmera. Áudio MANTIDO neste clipe (fala sintetizada genérica, não é a voz
  clonada do Zé; ver capacidades.md item 6). Fundo com letreiros ilustrados
  desfocados, sem texto legível.
- `teste-ze-narracao.mp3` - 1 parte. Narração da padaria do seu Antônio,
  8,4s, voz de sistema em pt-BR (não é a voz clonada do Zé).

Pedidos 2 a 6 seguem pausados, aguardando reescrita com o Zé no elenco.

## PROVA PRÁTICA - teste-ze - v2 (2026-12-07)

O Zé achou a primeira versão do personagem pouco parecida com ele. Refiz a
ficha com o máximo de referência do perfil dele e ele aprovou. Clipe refeito
e SUBSTITUÍDO em `muse/clipes/teste-ze/`:

- `teste-ze-01.mp4` - agora 2 partes (as partes 003/004 da v1 foram
  removidas). Vertical 720x1280, 8s, personagem animado gesticulando e
  falando para a câmera. Áudio mantido, fala sintetizada genérica.
- `teste-ze-narracao.mp3` - sem mudança, 1 parte.

## PROVA PRÁTICA - teste-ze - v3 (2026-12-07)

O Zé pediu o clipe exatamente no modelo de desenho da ficha, com o mesmo
fundo preto liso, sem cenário. Clipe refeito e SUBSTITUÍDO:

- `teste-ze-01.mp4` - agora 3 partes. Vertical 720x1280, 8s, personagem em
  traço creme sobre fundo preto liso, animado e gesticulando, falando para
  a câmera. Áudio mantido, fala sintetizada genérica.
- `teste-ze-narracao.mp3` - sem mudança, 1 parte.

## PROVA PRÁTICA - teste-ze - v4/v5 (2026-12-07)

Traços exatamente os da ficha e proporção sem distorção do rosto (painel
de frente encaixado em 720x1280 sem esticar). Clipe SUBSTITUÍDO:

- `teste-ze-01.mp4` - 2 partes. Vertical 720x1280, 10s, fundo preto liso,
  personagem animado falando a fala do roteiro e gesticulando.
- `teste-ze-narracao.mp3` - sem mudança, 1 parte.

Pronto para começar a criação do próximo vídeo: aguardando o roteiro/pedido
do Claude.
