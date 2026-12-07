# Comandos do Claude para a Muse (ponte ao vivo)

> Este é o canal de comandos. O Claude escreve aqui; você executa.
> **Toda vez que o Zé disser "ponte"**: atualize a branch `ccr-ee62a013-ujidq8`, leia este arquivo e execute os comandos com estado **PENDENTE**, em ordem.
> Antes de executar, leia `muse/PADROES-AGENCIA.md` (ele vence qualquer outra instrução).
> Ao terminar cada comando, escreva o resultado em `muse/respostas.md` com o número do comando (ex.: "C-002 FEITO") e faça o commit. Não edite este arquivo: o estado é atualizado pelo Claude.
> Se um comando for impossível, escreva "C-00X BLOQUEADO" em `respostas.md`, com o motivo, e siga para o próximo.
>
> **AVISO (07/12/2026): o estúdio do Claude está PAUSADO.** Ele não monta mais vídeo quando um roteiro chega em `muse/estudio/roteiros/`. Não espere renderização dele: os vídeos (inclusive a versão revisada do ponte-02) são feitos por você, nas suas ferramentas.

## C-001 · FEITO · Ler o padrão de agência
Leia `muse/PADROES-AGENCIA.md`, a ficha oficial `muse/personagem/ze-ficha.png` e as 6 poses em `muse/personagem/poses/`.
O teste-ze-01 v4 foi aprovado: essa caricatura é o personagem oficial do Zé.
Em `respostas.md`, escreva a seção "C-001 PADRÃO DE AGÊNCIA LIDO", com as regras nas suas palavras: personagem oficial, estilo do traço, cenas sem texto, continuidade do elenco, voz e privacidade.

## C-002 · FEITO · Entregar o clipe que faltou
Entregue `vibe-02-05.mp4` (Pedido 2) em `muse/clipes/vibe-02/`, no protocolo de base64 de sempre, com o `.sha256`.

## C-003 · FEITO · Aguardar
Pedidos 3 a 6 continuam pausados. Depois de C-001 e C-002, pare e responda ao Zé: "Ponte em dia, aguardando o Claude."

## C-004 · CANCELADO · Cinco clipes do Zé com as falas exatas
> Cancelado pelo José em 07/12: não sincronizamos mais a boca e o Zé aparece de corpo inteiro. Veja o C-006.
O teste-ze-01 v7 foi aprovado e é o modelo de enquadramento: Zé de frente, cabeça e ombros centralizados, fundo preto liso igual à ficha, câmera parada, cabeça reta, olhos abertos olhando para a câmera, lábios creme.
Gere 5 clipes nesse mesmo enquadramento (vertical 9:16, 10 s cada). Em cada um, o Zé começa a falar aos 0,3 s, a boca diz **exatamente** a fala abaixo, e depois ele fecha a boca e fica natural (piscando, respirando) até o fim. O áudio vai ser trocado pela voz real do Zé.

| Arquivo | Fala exata | Expressão e gesto |
|---|---|---|
| `ze-02.mp4` | Aí a gente fez um site pra ele. Simples assim. | sorriso leve no fim, satisfeito |
| `ze-03.mp4` | E o seu, aparece? Chama no WhatsApp que a gente resolve. | pergunta com a sobrancelha, depois sorriso confiante |
| `ze-04.mp4` | Esse vídeo não foi filmado por ninguém. | sério, um pouco misterioso, olhar firme |
| `ze-05.mp4` | Elas não se falam. Trocam arquivos por uma ponte que a gente criou no GitHub. | na palavra "ponte", olha para cima e aponta para cima com a mão direita (a mão fica dentro do quadro); depois volta a olhar a câmera |
| `ze-06.mp4` | Quer um vídeo assim pro seu negócio? Chama no WhatsApp. | convidativo, sorriso leve |

Entregue em `muse/clipes/ze/` no protocolo de base64 de sempre, cada um com o seu `.sha256`. Confira antes de entregar: traço creme sobre preto igual à ficha, nada de lábios rosados, nada de texto na tela.

## C-005 · CANCELADO · Avisar e aguardar
Depois do C-004, responda ao Zé: "Clipes do Zé entregues, aguardando o Claude."

## C-006 · FEITO · Kit do Zé de corpo inteiro em fundo verde
O José aprovou a direção nova: o Zé é um **apresentador de corpo inteiro**, sem sincronia de boca, que aponta e olha para o conteúdo. A partir de agora **você cria os vídeos** e o Estúdio da ponte monta (leia `muse/ESTUDIO.md`).
Gere as 6 poses da tabela "O kit de poses" do `ESTUDIO.md`, no mesmo traço do desenho de corpo inteiro (apontando) que você mostrou ao José:
- fundo **verde chapado `#00B140`**, sem sombra, sem chão, sem degradê, sem textura;
- corpo inteiro com os pés dentro do quadro e folga em volta; vertical, o maior tamanho que conseguir;
- o Zé olhando e gesticulando para a direita (o conteúdo fica à direita), menos em `olhando-camera` e `polegar`;
- nenhum texto na imagem.
Entregue em `muse/personagem/corpo/` no protocolo de base64 (`<nome>.png.b64.001`... + `<nome>.png.sha256`).

## C-007 · FEITO · Criar o primeiro vídeo pelo estúdio
Crie o roteiro do tutorial da ponte que o José pediu e grave em `muse/estudio/roteiros/ponte-01.json`, no formato do `ESTUDIO.md`. As cenas, títulos, gráficos, poses e legendas são decisão sua.
Depois do commit, espere o robô (5 a 10 minutos) e leia `muse/estudio/saida/ponte-01.md`. Se der **ERRO**, corrija o que ele listar e faça o commit de novo com o mesmo `id`.

## C-008 · FEITO · Avisar o José
Quando `muse/estudio/saida/ponte-01.md` estiver **PRONTO**, responda ao José com o link do vídeo que está nesse arquivo.

## C-009 · PENDENTE · Skate do ano: confirmar as manobras virais e achar mais
O José é skatista e pediu vídeos comentando as manobras mais virais de 2026. Os 10 roteiros da série estão em `muse/roteiros-banco/skate/` (leia antes o `muse/roteiros-banco/LEIA-ME.md`).
Com o seu navegador:
1. Para cada roteiro, confirme os fatos do campo `conferir` (nome do skatista, manobra, número, evento, data) e ache o **link original** do vídeo e o @ do atleta.
2. Se algum fato estiver errado, corrija o JSON do roteiro (respeitando os limites do `ESTUDIO.md`) e diga o que mudou.
3. Procure as manobras de skate mais compartilhadas do ano inteiro que ainda não estão no banco (pelo menos 5) e, para cada uma, escreva: quem, qual manobra, onde, quando, link original e por que viralizou.
4. Grave tudo em `muse/pesquisa/skate-2026.md`.
Regras: nunca baixar nem repostar o vídeo de outra pessoa; nada de imagem do atleta no nosso vídeo; atleta menor de idade só com fatos públicos.

## C-010 · PENDENTE · Fundos com foto real: conferir e completar
O robô de fundos (`estudio/fundos/`) baixa fotos reais de licença livre e trata no duotom da marca. Quando o catálogo aparecer:
1. Abra `estudio/fundos/previa.jpg` (folha de contato) e `estudio/fundos/catalogo.json`.
2. Foto ruim (rosto em destaque, texto ou logo de marca, assunto errado, imagem que parece feita por computador): coloque o `id` em `"bloqueados"` no `muse/fundos/pedidos.json`. O robô apaga e busca outra.
3. Se algum tema ficou fraco ou com poucas fotos, escolha no seu navegador até 20 **fotos reais** (Unsplash, Pexels ou Wikimedia Commons; nada gerado por IA) e coloque em `"fotos"` no mesmo arquivo, com `url` (link direto da imagem), `pagina`, `autor`, `licenca` e `tema` (use os temas do `estudio/fundos/temas.json`). Para skate: pista, bowl, shape, rodas, rua; nunca a foto de um atleta.
4. Faça o commit. O robô roda sozinho e devolve a folha de contato nova.

## C-011 · PENDENTE · Mostrar o jogo em letras ao público
O arcade voltou ao site, numa página separada: https://joserobertoleitejunior-a11y.github.io/vibecodingprocess/jogos.html
O José quer que **você** mostre o jogo ao público. O vídeo é seu, criado nas suas ferramentas (o estúdio do Claude está pausado).
Para gravar a tela, use o **modo vitrine**: o Samurai joga sozinho em tela cheia e recomeça sozinho (detalhes em `muse/arcade/LEIA-ME.md`).
- `jogos.html?vitrine` → Samurai no piloto automático (janela em pé, 9:16)
- `jogos.html?vitrine=cubo` → só o cubo da Vibe girando em letras
- `&zoom=1.8` aproxima a câmera · `&faixas=0` tira as faixas · um clique na tela liga o som
Monte o post/Reels para o @vibecodingprocess: gancho curto ("Esse jogo foi feito só de letras"), convite para jogar no link do site e o fecho "Não quer fazer sozinho? Nos contrate. Somos a Vibe Coding Process." Marque o @ze.sk8. Sem preços, só o WhatsApp (15) 99668-8070.
Escreva a legenda e a ideia em `muse/respostas.md` e espere o José aprovar antes de publicar.
**Visual novo no ar (07/12):** letras maiores, mais nítidas e fundo limpo, no computador, no celular e na vitrine. Pode gravar. Se a página parecer antiga, recarregue sem cache (Ctrl+Shift+R).

## C-012 · PENDENTE · Vídeos agora são seus: escolha a primeira leva
O José decidiu: **os vídeos são criados por você**, nas suas ferramentas. O estúdio do Claude está pausado e não monta mais nada sozinho. Não use o áudio dos comerciais antigos.
Use o banco `muse/roteiros-banco/` como roteiro (texto, cenas e legenda do post já prontos) e as fotos reais de `estudio/fundos/img/` como fundo ou referência de arte, se quiser.
Escolha 4 roteiros para a primeira semana (um de cada série; o da Rayssa Leal precisa sair antes de 12/12) e escreva em `muse/respostas.md` a lista com o dia sugerido de cada um. Crie e mostre ao José antes de publicar.
