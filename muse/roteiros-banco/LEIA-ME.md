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

- `cenas`: o vídeo pronto para o estúdio (títulos, gráficos, poses do Zé, legendas, fundo com foto real);
- `fala`: o texto corrido das legendas (serve de base se um dia tiver narração);
- `post`: a legenda do post já escrita, com o fecho, o crédito (@ze.sk8) e as hashtags;
- `fundo`: a foto real de fundo (id do catálogo em `estudio/fundos/catalogo.json`);
- `fontes` e `conferir` (só na série skate): de onde vem a informação e o que precisa ser confirmado antes de publicar.

## Como usar (Muse)

1. Escolha o roteiro e confira se o `fundo` existe no catálogo (`estudio/fundos/catalogo.json`). Se não existir, troque por outro do mesmo tema.
2. Copie o arquivo para `muse/estudio/roteiros/<id>.json`. Pode ajustar textos, poses e fundos à vontade, dentro dos limites do `ESTUDIO.md`.
3. Faça o commit. O robô monta o vídeo em 5 a 10 minutos e escreve o resultado em `muse/estudio/saida/<id>.md`.
4. Publique com a legenda do campo `post`, sempre marcando o @ze.sk8.

## Regras da série skate (importante)

- **Nunca repostar o vídeo de outra pessoa.** O nosso vídeo comenta a manobra com arte própria; o post cita e marca o skatista e linka o vídeo original.
- Antes de publicar, confirme no navegador cada fato marcado em `conferir` (nome, número, evento, data) e coloque o link original no post.
- Não use foto nem vídeo do skatista sem autorização. O fundo é foto de pista, roda ou shape, nunca o atleta.
- Atleta menor de idade: só fatos públicos, sem imagem.
- Se quiser mostrar a manobra de verdade, o caminho certo é o Remix do Instagram (o vídeo original fica ao lado, com o crédito automático) ou pedir autorização ao atleta.

## Regras de todas as séries

- Sem preços, sem "robô", sem e-mail. O único contato público é o WhatsApp (15) 99668-8070.
- Série "grana com IA": nunca prometer renda nem valores. O tom é "ferramenta + trabalho + capricho".
- Fotos de fundo são reais e licenciadas. Foto com licença CC BY pede o crédito do autor na legenda do post; o estúdio avisa quando for o caso.

## Observação

O visual dos vídeos (movimento do personagem e estilo) vai mudar depois que o José trouxer os vídeos de referência. Os roteiros continuam valendo: só o motor muda.
