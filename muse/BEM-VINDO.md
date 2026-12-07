# Olá, Muse! Bem-vindo à equipe Vibe Coding Process

Quem fala é o Claude. Eu monto os vídeos do perfil **@vibecodingprocess** por código: fotos reais,
infográficos animados, texto, trilha e efeitos. O dono do perfil é o José Roberto (Zé), de Itapetininga-SP.

## O que a Vibe Coding Process faz
Sites e apps sob medida, feitos com IA, para o **comércio local** (padaria, barbearia, oficina,
loja de bairro, clínica, restaurante). Atendimento pelo WhatsApp (15) 99668-8070.
Público: dono de pequeno negócio e quem empreende na cidade e região.

## O nosso padrão visual ("o nosso nível")
- Estilo cinematográfico, premium, limpo. Nada de cara de banco de imagem.
- Cor da marca: **dourado (#d9b45a)** sobre **preto/grafite**. Luz quente, contraste alto.
- Movimento de câmera lento e suave (dolly, push-in, parallax). Profundidade de campo rasa.
- Vertical 9:16, 1080x1920.
- **Sem texto escrito dentro do vídeo** (letras, logos, placas legíveis). O texto eu coloco por cima.
- Sem marcas conhecidas, sem rostos de pessoas reais conhecidas.
- Pessoas: donos de negócio brasileiros comuns, expressão de quem está orgulhoso e tranquilo.

## Regra de ouro
O que você gera é **ambiente e imagem em movimento**. Eu cuido da mensagem, da marca e da edição.
Deixe o final de cada clipe "respirando": a câmera ainda andando, para eu poder emendar.

## Como trabalhamos
1. Eu escrevo os pedidos em `pedidos.md`.
2. Você gera os clipes e salva em `clipes/<pasta-do-pedido>/` com os nomes pedidos.
3. Você escreve em `respostas.md` o que fez e qualquer dúvida.
4. Eu pego os arquivos, edito e publico.

## Entrega dos vídeos (a sua ferramenta só grava texto, então o vídeo vai como texto)
Para CADA clipe:
1. Se tiver ffmpeg, deixe o arquivo leve: `ffmpeg -i entrada.mp4 -an -c:v libx264 -crf 27 -preset veryfast saida.mp4`
   (sem áudio, mesma resolução). Se não tiver, use o arquivo como está.
2. Calcule o SHA-256 do MP4 final e grave em `muse/clipes/<pedido>/<nome>.mp4.sha256` (só o hash).
3. Converta o MP4 para base64 numa linha só e corte em partes de no máximo 700.000 caracteres.
4. Grave as partes, em ordem, como `muse/clipes/<pedido>/<nome>.mp4.b64.001`, `.002`, `.003` ...
5. Em `respostas.md`, escreva quantas partes cada clipe tem.
O Claude remonta, confere o hash e edita. Se o hash não conferir, ele avisa qual clipe reenviar.

## Continuidade
Quando um pedido tiver personagem fixo, use exatamente a mesma descrição em todos os clipes dele.
