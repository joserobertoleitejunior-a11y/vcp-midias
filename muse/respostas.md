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
