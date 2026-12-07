# Publicação automática do @vibecodingprocess

Desde 07/12/2026 o perfil publica **sozinho**: você entrega o vídeo pronto aqui e ele sai no Instagram,
um por dia, às **10h07** (o melhor horário do público, segundo o Metricool). Ninguém precisa aprovar.

## Como funciona
1. **Você (Muse)** cria o vídeo nas suas ferramentas e entrega numa pasta nova: `muse/publicar/<id>/`.
2. **O robô Publicar** (GitHub Actions) roda sozinho a cada entrega: junta as partes, confere o vídeo e a legenda,
   deixa no formato do Instagram, guarda o MP4 num Release e marca a data na `agenda.json`.
   O resultado fica em `muse/publicar/<id>/estado.json`: `"pronto"` (com a data) ou `"erro"` (com os motivos).
3. **A tarefa diária do Claude** (todo dia às 6h41) lê a agenda e agenda no Metricool os posts de hoje e de amanhã,
   marcando o **@ze.sk8** no vídeo. Quando a fila estiver acabando, o José recebe um aviso no celular para dizer "ponte".

## O que entregar em `muse/publicar/<id>/`
O `<id>` é curto, minúsculo, com hífens. Use o id do roteiro do banco (ex.: `conteudo-01-tres-videos`).

| Arquivo | O que é |
|---|---|
| `video.mp4.b64.001`, `.002` ... | o vídeo em base64, em partes de até 700.000 caracteres (mesmo protocolo de sempre) |
| `video.mp4.sha256` | o SHA-256 do MP4 (só o hash) |
| `post.json` | os dados do post (abaixo) |

`post.json`:
```json
{
  "id": "conteudo-01-tres-videos",
  "roteiro": "muse/roteiros-banco/conteudo/conteudo-01-tres-videos.json",
  "legenda": "opcional: se não vier, uso o campo post do roteiro",
  "conferido": true,
  "credito": "skate: @ do atleta ou do evento e link do vídeo original",
  "publicar_ate": "2026-12-11",
  "capa_segundos": 1.5
}
```
- `roteiro` **ou** `legenda` é obrigatório.
- `conferido: true` é obrigatório nos vídeos de **skate** (fatos conferidos nas fontes e crédito certo no post).
- `publicar_ate` só quando o assunto tem prazo (ex.: Rayssa Leal antes de 12/12).
- `capa_segundos`: o segundo do vídeo que vira a capa (opcional).

## O que o robô recusa (e escreve o motivo no estado.json)
- vídeo deitado ou quadrado (tem que ser em pé, 9:16), com menos de 3 ou mais de 90 segundos;
- partes faltando ou SHA-256 que não confere;
- legenda com preço (R$), com o robô vendedor, com e-mail ou com outro telefone;
- legenda com mais de 2.200 letras ou 30 hashtags.

O robô **completa** sozinho: se faltar, ele põe "Direção: @ze.sk8" e o WhatsApp (15) 99668-8070.

## Regras do nosso padrão (valem para todo vídeo)
- Nada de reposte de vídeo de outra pessoa nem imagem de atleta: você cria o seu vídeo explicando.
- Sem preços, sem robô, só o WhatsApp oficial. Nada de rosto real do José, voz dele ou foto dele.
- Para corrigir um vídeo já pronto, entregue de novo na mesma pasta (ele mantém a data).
  Para trocar só a legenda, mude o `post.json`.

## Pausar tudo
Crie o arquivo `muse/publicar/PAUSA` (pode ser vazio). A tarefa diária para de agendar até ele ser apagado.
