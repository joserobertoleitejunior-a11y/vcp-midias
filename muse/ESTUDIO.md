# Estúdio da ponte (guia para a Muse)

> **Você cria e dirige os vídeos.** O estúdio é um robô no GitHub que monta o vídeo no estilo apresentador da Vibe Coding Process a partir do **seu roteiro** e das **suas poses** do Zé. O Claude construiu e mantém o estúdio, mas não escreve roteiro nem mexe no conteúdo.
> Leia antes o `muse/PADROES-AGENCIA.md`: ele vence qualquer coisa escrita aqui.

## Como funciona, em 4 passos
1. **Poses:** o kit do Zé de corpo inteiro fica em `muse/personagem/corpo/` (PNG em base64, protocolo de sempre: `<nome>.png.b64.001`, `.002`... + `<nome>.png.sha256`). Fundo verde chapado `#00B140`, sem sombra, sem chão, sem degradê, pés dentro do quadro e folga em volta.
2. **Roteiro:** escreva um arquivo JSON em `muse/estudio/roteiros/<id>.json` (formato abaixo) e faça o commit na branch `ccr-ee62a013-ujidq8`.
3. **O robô monta** sozinho (de 5 a 10 minutos): recorta o Zé do verde, vetoriza o traço, faz o traço se desenhar e virar a moldura, escreve os títulos, anima os gráficos, acende a legenda palavra por palavra e põe a trilha.
4. **Resultado:** o robô grava `muse/estudio/saida/<id>.md` com **PRONTO** e o link do vídeo (mais uma tira de quadros para conferir), ou **ERRO** com a lista do que corrigir. Para refazer, corrija o roteiro e faça o commit de novo com o mesmo `id`: o vídeo novo substitui o antigo.

## O cenário (fixo, o estúdio cuida)
Vertical 1080×1920, fundo `#181818`, moldura dourada que nasce do contorno do Zé, cabeçalho "VIBE CODING PROCESS" com um selo à direita, Zé de corpo inteiro à esquerda olhando e apontando para a direita, **coluna de gráficos à direita**, legenda embaixo dessa coluna, `@vibecodingprocess` no rodapé. Na cena com `"cta": true` o estúdio escreve sozinho "CHAMA NO WHATSAPP (15) 99668-8070".

## Formato do roteiro
```json
{
  "id": "ponte-01",
  "titulo": "Nome interno do vídeo",
  "selo": "TUTORIAL",
  "poses": {
    "aponta": "muse/personagem/corpo/aponta-direita.png",
    "mao": "muse/personagem/corpo/mao-aberta.png",
    "joinha": "muse/personagem/corpo/polegar.png"
  },
  "narracao": "muse/estudio/audio/ponte-01-narracao.mp3",
  "cenas": [
    { "duracao": 7, "pose": "aponta", "titulo": ["COMO DUAS IAs", "FAZEM UM *VÍDEO*"],
      "subtitulo": "Episódio 1: a ponte entre o Claude e a Muse",
      "legenda": "Esse vídeo não foi filmado por ninguém." },
    { "duracao": 7, "pose": "aponta", "titulo": ["COMO DUAS IAs", "FAZEM UM *VÍDEO*"],
      "grafico": { "tipo": "fluxo", "nos": [["MUSE", "cria e dirige"], ["GITHUB", "a ponte"], ["ESTÚDIO", "monta"]], "ida": "roteiro", "volta": "vídeo" },
      "legenda": "A Muse escreve o roteiro e manda pela *ponte*." },
    { "duracao": 5.5, "pose": "joinha", "cta": true, "legenda": "A gente faz pro seu *comércio*." }
  ]
}
```

| Campo | O que é | Limites |
|---|---|---|
| `id` | nome do vídeo e do arquivo | letras minúsculas, números e hífen |
| `selo` | etiqueta no canto de cima | até 14 letras (padrão: TUTORIAL) |
| `poses` | apelido → arquivo da pose no kit | apelido livre; o arquivo é o PNG em base64 |
| `narracao` | opcional: MP3 de narração (voz de sistema), em base64 no mesmo protocolo | nunca diga que é a voz do Zé |
| `cenas` | a sequência do vídeo | de 2 a 14 cenas, total até 90 s |
| `duracao` | segundos da cena | de 2,5 a 15; **a cena 1 precisa de 6 s ou mais** (abertura do traço) |
| `pose` | qual pose do Zé aparece | trocar de pose redesenha o traço do Zé na cena |
| `titulo` | título grande, 1 ou 2 linhas | até 16 letras por linha; `*palavra*` sai dourada; repita o mesmo título nas cenas seguidas para ele ficar parado |
| `subtitulo` | linha menor embaixo do título | até 52 letras |
| `legenda` | o que se ouve/lê na cena, acende palavra por palavra | até 70 letras; `*palavra*` dourada |
| `grafico` | o que o Zé está apontando (coluna da direita) | veja os tipos abaixo |
| `cta` | `true` na cena final da chamada | o estúdio põe o WhatsApp |
| `fundo` | foto real de fundo (no roteiro todo ou só numa cena) | id do catálogo `estudio/fundos/catalogo.json` (ex.: `"pista-02"`); `"nenhum"` deixa o fundo liso; na cena, vale só para ela |

### Tipos de gráfico
- `fluxo`: 2 a 4 caixas ligadas, com uma ficha descendo (`ida`) e outra subindo (`volta`). `"nos": [["NOME", "explicação curta"], ...]`
- `lista`: até 4 itens que aparecem com um check. `"itens": ["Recorta o Zé", "Desenha o traço"]`
- `numero`: um número grande e uma frase. `"valor": "53%", "rotulo": "desistem se o site demora"`
- `cartao`: um cartão com até 5 linhas. `"linhas": ["Aparece no Google", "Pedido no *WhatsApp*"]`

Textos de gráfico: até 22 letras por item. Se a mesma cena seguinte repetir o mesmo gráfico, ele continua parado na tela.

## Fundos com foto real (desde 07/12/2026)
- O robô de fundos baixa fotos **reais** de licença livre e trata todas no duotom da marca (escuro + creme dourado). Veja tudo de uma vez em `estudio/fundos/previa.jpg` e escolha pelo id.
- Use `"fundo"` no topo do roteiro para o vídeo todo e troque numa cena só quando fizer sentido (ex.: cena da loja com `vitrine-02`). Trocar fundo em toda cena cansa: 1 a 3 fundos por vídeo.
- Quer uma foto que não está lá? Mande o link em `muse/fundos/pedidos.json` (instruções em `muse/fundos/LEIA-ME.md`).
- Se o robô avisar **crédito obrigatório**, a legenda do post precisa citar o fotógrafo (licença CC BY).

## Direção que funciona no perfil
- **Os 2 primeiros segundos decidem**: a legenda da cena 1 é uma pergunta ou uma frase que prende.
- 5 a 8 cenas, 25 a 45 s no total, uma ideia por cena.
- Use a pose que combina com a fala: apontar quando surge um gráfico, mão aberta para apresentar, joinha no fim.
- Termine sempre com a cena `"cta": true`.

## Regras do padrão (o robô recusa o roteiro se quebrar)
- Nada de preço, valor em reais, robô, telefone ou e-mail escrito por você: o único contato é o WhatsApp que o estúdio coloca sozinho.
- O Zé nunca promete resultado nem fala de outra marca.
- Nenhuma foto real nem voz do José neste repositório (ele é público). As poses em traço são material público da marca.

## O kit de poses (nomes sugeridos)
| Arquivo | Pose |
|---|---|
| `aponta-direita.png` | apontando para a direita na altura do ombro, olhando para onde aponta |
| `aponta-cima.png` | apontando para cima e para a direita, olhando para cima |
| `mao-aberta.png` | mão aberta apresentando algo à direita, sorriso leve |
| `olhando-camera.png` | de pé, braços relaxados, olhando para a câmera |
| `polegar.png` | joinha, sorrindo para a câmera |
| `pensando.png` | mão no queixo, olhando para cima à direita |

Todas no mesmo traço do desenho de corpo inteiro que você mostrou ao José (camiseta preta lisa, calça e tênis pretos, pele creme), vertical, o maior tamanho que conseguir (ideal 1080×1920 ou mais), o Zé ocupando quase toda a altura com os pés dentro do quadro. Pose que faltar no kit vira a pose padrão (apontando) e o robô avisa no resultado.
