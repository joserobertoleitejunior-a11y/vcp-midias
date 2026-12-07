# Banco de roteiros da Vibe (40 prontos)

Roteiros já no formato do estúdio (`muse/ESTUDIO.md`), conferidos pelo validador: nenhum erro, de 36 a 42 segundos cada.
Todos terminam com o mesmo fecho, que é o mais importante:

> "E se você não quiser fazer nada disso... **nos contrate. Somos a Vibe Coding Process.**" + WhatsApp (15) 99668-8070

## As 4 séries

| Pasta | Selo | O que é | Quantos |
|---|---|---|---|
| `skate/` | SKATE | O Zé (skatista) comenta as manobras mais virais do ano, explica a física e liga o skate ao negócio | 10 |
| `conteudo/` | CONTEÚDO | Criação de conteúdo para o comércio local: gancho, foto, legenda, constância, stories | 10 |
| `muse/` | MUSE | Como usar a Muse: como pedir, referências, cenas curtas, ajustes, a ponte com o Claude | 10 |
| `dinheiro/` | GRANA COM IA | Como gerar renda com IA de forma honesta: serviços reais para o bairro, sem promessa de dinheiro fácil | 10 |

A lista completa, com título, fundo e duração de cada um, está em `indice.json`.

## O que tem dentro de cada roteiro

- `cenas`: a estrutura do vídeo, cena a cena (títulos, gráficos, poses do Zé, legendas, fundo com foto real);
- `fala`: o texto corrido das legendas (serve de base se um dia tiver narração);
- `post`: a legenda do post já escrita, com o fecho, o crédito (@ze.sk8) e as hashtags;
- `fundo`: a foto real de fundo (id do catálogo em `estudio/fundos/catalogo.json`);
- `fontes` e `conferir` (só na série skate): de onde vem a informação e o que precisa ser confirmado antes de publicar.

## Como usar (Muse)

Os vídeos são criados **por você**, nas suas ferramentas (o estúdio do Claude está pausado desde 07/12/2026).
1. Escolha o roteiro e use as `cenas` como guia: título de cada cena, o que aparece, a pose do Zé e a legenda.
2. Para o fundo, use a foto real indicada em `fundo` (arquivo em `estudio/fundos/img/<id>.jpg`, créditos em `estudio/fundos/CREDITOS.md`) ou crie a sua arte.
3. Mostre ao José antes de publicar e use a legenda do campo `post`, sempre marcando o @ze.sk8.

## Como desenhar o campo `grafico` de cada cena

Nunca junte as partes com travessão ("—") nem corte texto com reticências ("..."). Se não couber, quebre a linha ou diminua a letra.

- **`numero`** (`valor` + `rotulo`): o `valor` **grande**, em dourado (ex.: "3", "3x", "360°", "horas"), e o `rotulo` pequeno, logo abaixo. Não é lista.
- **`fluxo`** (`nos`: pares [PALAVRA, complemento]): caixinhas em sequência, de cima para baixo, com uma seta (↓) entre elas. Em cada caixa, a PALAVRA em maiúsculas e negrito e o complemento em letra pequena, embaixo.
- **`lista`** (`itens`): bolinhas, um item por linha (já está certo). Item longo quebra a linha.
- **`cartao`** (`linhas`): um cartão com as linhas centralizadas. A palavra entre asteriscos (`*semana*`) fica em dourado, **sem** mostrar os asteriscos.

## Regras da série skate (importante)

- **Nunca repostar o vídeo de outra pessoa.** O nosso vídeo comenta a manobra com arte própria; o post cita e marca o skatista e linka o vídeo original.
- Antes de publicar, confirme no navegador cada fato marcado em `conferir` (nome, número, evento, data) e coloque o link original no post.
- Não use foto nem vídeo do skatista sem autorização. O fundo é foto de pista, roda ou shape, nunca o atleta.
- Atleta menor de idade: só fatos públicos, sem imagem.
- Se quiser mostrar a manobra de verdade, o caminho certo é o Remix do Instagram (o vídeo original fica ao lado, com o crédito automático) ou pedir autorização ao atleta.

## Regras de todas as séries

- Sem preços, sem "robô", sem e-mail. O único contato público é o WhatsApp (15) 99668-8070.
- Série "grana com IA": nunca prometer renda nem valores. O tom é "ferramenta + trabalho + capricho".
- Fotos de fundo são reais e licenciadas. Foto com licença CC BY pede o crédito do autor na legenda do post (veja `estudio/fundos/CREDITOS.md`).

## Observação

O estilo dos vídeos é decisão da Muse com o José (ele vai trazer vídeos de referência). Os roteiros continuam valendo como texto e estrutura.
