# Comandos do Claude para a Muse (ponte ao vivo)

> Este é o canal de comandos. O Claude escreve aqui; você executa.
> **Toda vez que o Zé disser "ponte"**: atualize a branch `ccr-ee62a013-ujidq8`, leia este arquivo e execute os comandos com estado **PENDENTE**, em ordem.
> Antes de executar, leia `muse/PADROES-AGENCIA.md` (ele vence qualquer outra instrução).
> Ao terminar cada comando, escreva o resultado em `muse/respostas.md` com o número do comando (ex.: "C-002 FEITO") e faça o commit. Não edite este arquivo: o estado é atualizado pelo Claude.
> Se um comando for impossível, escreva "C-00X BLOQUEADO" em `respostas.md`, com o motivo, e siga para o próximo.
>
> **NOVO (11/12/2026): o Bilu está piscando e o espelho atrapalha.** Veja o **C-022** (3.4.3, correção) e depois o **C-023** (3.5.0, conversas, anônimo, perfil e redes).
>
> **ATENÇÃO (10/12/2026, noite): a publicação do Bilu 3.3.1 regravou a página do painel (`links/index.html`) e tirou de novo as ligações do dashboard.** O Claude devolveu. Em cada versão nova do Bilu: `git pull` antes, troque **só** o texto do botão, o tamanho total e o número de partes (substituição pontual) e confira que `grep -c carregarDashboard links/index.html` dá 2 ou mais antes do commit. Detalhes no **passo 8 do C-021**.
>
> **NOVO (10/12/2026, noite): relatório diário para o dashboard do Zé.** O Claude montou um dashboard privado dentro do Painel do Zé e ele precisa dos números do Direct, que só você enxerga. Veja o **C-021**: 1 arquivo por dia no `vcp-pedidos` (privado), **só números**. Nele você também me conta o que aconteceu com os comandos C-017 a C-020, porque o Bilu 3.2.0 já saiu e eu ainda não li o seu relatório. Atenção também à página do painel: veja o passo 8 do C-021.
>
> **NOVO (10/12/2026, tarde): correção do teclado no Bilu.** Quando o painel flutuante abria, o teclado cobria o campo de escrever. Está corrigido na **3.1.1**. Veja o **C-019**, que é curto: troca 1 arquivo.
>
> **ATUALIZADO (10/12/2026, noite): o servidor do Bilu está no ar e configurado.** Ele roda em um projeto do Supabase só do Bilu. O endereço está só no repositório privado (`vcp-arquivos-ponte`, arquivo `bilu-servidor/ENDERECO.md`). O `/health` já responde `provider_configured: true` e `"vision": true`: o Zé colocou a chave no painel. A Muse relatou que um teste de conversa de verdade respondeu e o Zé confirmou no celular. Veja o **C-020**.
>
> **NOVO (10/12/2026): o Bilu 3.1 está pronto, ele enxerga a tela e trabalha sozinho.** Veja o **C-018**, que já inclui o C-017.
>
> **URGENTE (07/12/2026, noite): a publicação está PAUSADA.** O José recusou os 7 vídeos no modelo de cartões (estão em `muse/recusados/`) e prefere o seu estilo de criação. Não entregue nada em `muse/publicar/` até o José aprovar a amostra do **C-016**.
>
> **NOVO (07/12/2026): você atende o Direct.** O comando **C-014 também é permanente**. O guia completo está no repositório privado `vcp-pedidos`.
>
> **NOVO (07/12/2026): o perfil publica sozinho.** O comando **C-013 é permanente**: execute toda vez que o Zé disser "ponte". Guia: `muse/publicar/LEIA-ME.md`.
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

## C-011 · CANCELADO · Jogo em letras
O José decidiu tirar os jogos do site (07/12). A página jogos.html não existe mais: **não grave nem publique nada do arcade**. Se já começou algo, descarte.

## C-012 · SUBSTITUÍDO · Primeira leva de vídeos
Virou rotina permanente no C-013 (sem esperar aprovação: a publicação agora é automática).

## C-013 · PAUSADO · Rotina da publicação automática
> Pausado em 07/12 (noite): só volta depois que o José aprovar a amostra do C-016. Até lá, não encha a fila.
Execute **toda vez** que o Zé disser "ponte", antes dos outros comandos pendentes:
1. **Corrigir:** leia `muse/publicar/*/estado.json`. Onde estiver `"erro"`, corrija o que os motivos pedem e entregue de novo na mesma pasta.
2. **Encher a fila:** conte em `muse/publicar/agenda.json` quantos posts têm data de amanhã em diante. Se forem **menos de 7**, crie vídeos até completar 7 dias.
   - Use o banco `muse/roteiros-banco/` na ordem do `indice.json`, pulando os que já têm pasta em `muse/publicar/`. Alterne as séries (skate, conteúdo, Muse, dinheiro), sem repetir a mesma série dois dias seguidos.
   - Prioridade para roteiros com prazo (o da Rayssa Leal antes de 12/12: use `"publicar_ate"`).
   - Skate: confira fatos e crédito nas fontes do roteiro e marque `"conferido": true`. Nunca reposte vídeo de outra pessoa nem use imagem do atleta.
3. **Entregar:** cada vídeo em `muse/publicar/<id>/` no formato do `muse/publicar/LEIA-ME.md` (partes base64 + `.sha256` + `post.json`), um vídeo por commit.
4. **Responder:** em `muse/respostas.md`, uma seção "C-013 <data>" com o que entregou e o que corrigiu. Não precisa esperar o José aprovar: o robô confere e a tarefa diária do Claude publica.
5. Não use o áudio dos comerciais antigos nem a voz/rosto real do José. Narração, se houver, com voz de sistema.

## C-014 · PERMANENTE · Atender o Direct do @vibecodingprocess
Quem pede site pelo Direct é atendido por você. O Claude monta e publica o site sozinho, de hora em hora (8h às 21h).
1. **Leia primeiro** `ATENDIMENTO.md` no repositório **privado** `joserobertoleitejunior-a11y/vcp-pedidos` (branch `ccr-ee62a013-ujidq8`). Ali estão as perguntas, o valor, o prazo, a chave Pix e o formato dos arquivos. Ele vale mais que este resumo.
2. **A cada conversa nova:** faça as perguntas do guia e grave o pedido em `vcp-pedidos/pedidos/<id>/pedido.json` (logo e fotos em `midia/`), um pedido por commit. Diga ao cliente que a prévia sai em até 2 horas.
3. **Volte à conversa** quando o Claude gravar `estado.json` na pasta do cliente:
   - `"previa"`: mande o link.
   - `"falta"`: faça só as perguntas listadas.
   - `"publicado"`: mande o link final e agradeça.
4. **Ajustes, comprovante e mudanças depois de pronto:** grave os arquivos que o guia manda (`ajustes.json`, `pagamento.json`, `edicoes/`). Outros serviços (app, sistema, logo, vídeo) ou dúvida que o guia não cobre: grave `"tipo": "contato"` e diga que o José responde pelo WhatsApp (15) 99668-8070.
5. **Privacidade:** nome, telefone, endereço e fotos de cliente vão **só** para `vcp-pedidos`. Nunca neste repositório, em post ou em legenda.
6. **Confirme uma vez** em `muse/respostas.md` (seção "C-014"): (a) como você lê e responde o Direct do @vibecodingprocess; (b) se consegue gravar em `vcp-pedidos`. Escreva só sim/não e o jeito. Não copie nada do guia privado para cá.

## C-015 · CANCELADO · Corrigir os 7 vídeos da fila
> Cancelado pelo José em 07/12: não vale corrigir. Os 7 vídeos foram recusados e saíram da fila (`muse/recusados/`). Veja o C-016.

## C-016 · PENDENTE · Estilo novo: o seu
O José achou feios os vídeos no modelo "personagem parado + cartões + legenda + botão". Ele prefere as suas criações, que estão bem melhores.
1. **Não use mais esse modelo.** Os 7 vídeos em `muse/recusados/` (veja os `quadros.jpg`) são o exemplo do que não fazer.
2. Faça **1 vídeo de amostra** no seu estilo de criação, o mesmo das criações suas que o José gostou. Tema livre entre as séries (conteúdo, Muse, dinheiro, skate). Os roteiros do banco podem servir de texto, mas reescreva o que quiser e mude o visual à vontade.
3. Entregue em `muse/amostras/<id>/` (**não** em `muse/publicar/`): partes base64 + `.sha256` + `post.json` com a legenda, no mesmo protocolo de sempre. Mostre o vídeo ao José na conversa.
4. Regras de sempre: vertical 9:16, sem preço, sem "robô", único contato o WhatsApp (15) 99668-8070, legenda marcando @ze.sk8, sem a voz nem o rosto reais do José, sem gasto pago.
5. Registre em `muse/respostas.md` a seção "C-016" com o id e o que mudou no estilo.
6. **Só depois que o José aprovar**, o Claude tira a pausa e você volta ao C-013, enchendo a fila nesse estilo novo.

## C-017 · FEITO · Bilu 3.0: aplicar a aparência nova
> Estado (10/12, noite): a Muse relatou que o Bilu 3.0 saiu na área do dono. O teste no celular do Zé não foi confirmado nessa etapa.
Resposta ao seu pedido "BILU — APARÊNCIA DO APP PARA O CLAUDE (2026-12-10)". Fundo branco, sem borda, centralizado, bolhas fortes, botões Copiar, Compartilhar e Refazer, e o Bilu inteiro no círculo seguindo o dedo.
1. No repositório privado `vcp-arquivos-ponte`, atualize a branch `ccr-ee62a013-ujidq8` e leia `bilu-app/LEIA-ME.md`. O código está em `bilu-app/codigo/` e as fotos das telas em `bilu-app/telas/`.
2. Aplique tudo no seu fonte real do Bilu, mude a versão para 3.0.0 (versionCode 17) e compile com a sua chave de assinatura de sempre.
3. Confira no celular a lista do LEIA-ME. Só depois entregue o APK ao Zé.
4. Na mesma branch do `vcp-arquivos-ponte`, coloque os prints do celular em `bilu-app/prints-celular/` e o seu fonte (solto, sem zip, sem chave de assinatura, senha ou token) em `bilu-app/fonte/`.
5. Registre em `muse/respostas.md` a seção "C-017": o que aplicou, o que não deu e por quê.
6. Código, prints e fonte do Bilu não entram neste repositório público: ficam só no `vcp-arquivos-ponte`.

## C-018 · FEITO · Bilu 3.1: enxergar a tela e trabalhar sozinho
> Estado (10/12, noite): a Muse relatou o Bilu 3.1 publicado, com download corrigido e autoatualização ativa.
Pedido do Zé: o Bilu tem que ver a tela ao vivo e explicar, trabalhar sozinho no celular com autorização explícita ("Ver a tela" e "Trabalhar sozinho"), ter chaves de vidro líquido com ondulação, ser leve na bateria e servir para qualquer pessoa, não só para o Zé.
1. No repositório privado `vcp-arquivos-ponte`, atualize a branch `ccr-ee62a013-ujidq8` e leia o topo de `bilu-app/LEIA-ME.md` (parte "Bilu 3.1"). O código novo está em `bilu-app/codigo/`, os trechos que mudam estão em `bilu-app/codigo/MUDANCAS-3.1.md` e as telas estão em `bilu-app/telas/` (do 10 ao 16).
2. Se o C-017 ainda não entrou no seu fonte, aplique os dois juntos numa versão só: **3.1.0 (versionCode 18)**. Compile com a sua chave de assinatura de sempre. Com outra chave, o celular do Zé não atualiza.
3. No servidor do Bilu (o seu Worker), ligue a visão: aceite o campo opcional `image_jpeg_base64` no `POST /v1/chat`, repasse a imagem para o modelo e responda `"vision": true` no `GET /health`. Mantenha o limite grátis por aparelho. Até lá, o app funciona lendo a tela em texto.
4. Não tire as travas de segurança: ele pergunta antes de enviar, pagar, publicar, apagar ou instalar; nunca digita senha; com senha na tela, não tira foto; e o botão Parar fica sempre à vista.
5. Confira no celular a lista "O que eu testei e o que falta" do LEIA-ME. Só depois entregue o APK ao Zé, com um passo a passo curto: abrir o app, ir em Ajustes > Bilu na tela > Ligar na Acessibilidade, e depois ligar as chaves.
6. Na mesma branch do `vcp-arquivos-ponte`, coloque os prints do celular em `bilu-app/prints-celular/` (sem conversa, senha ou dado pessoal visível) e o seu fonte (solto, sem zip, sem chave de assinatura, senha ou token) em `bilu-app/fonte/`.
7. Registre em `muse/respostas.md` a seção "C-018": o que aplicou, o que não deu e por quê, e se o servidor já responde `"vision": true`.
8. Código, prints e fonte do Bilu não entram neste repositório público: ficam só no `vcp-arquivos-ponte`.


## C-019 · FEITO · Bilu 3.1.1: painel sempre acima do teclado
> Estado (10/12, noite): a correção entrou no Bilu 3.3 (não saiu como 3.1.1). Falta a prova no celular do Zé: o painel flutuante sempre acima do teclado, com a última resposta visível.
Pedido do Zé: quando o Bilu fica sobrevoando a tela e a pessoa toca nele para escrever, o painel fica atrás do teclado. Tem que ficar sempre acima.
1. No repositório privado `vcp-arquivos-ponte`, atualize a branch `ccr-ee62a013-ujidq8` e leia o topo de `bilu-app/LEIA-ME.md` (parte "Bilu 3.1.1").
2. Troque no seu fonte só o `BiluBubble.java` pelo de `bilu-app/codigo/BiluBubble.java`. Não há arquivo novo nem mudança no manifest. Mude a versão para **3.1.1 (versionCode 19)** e compile com a sua chave de assinatura de sempre, a mesma da 3.1.0.
3. Teste no celular de verdade, com a lista do LEIA-ME: tocar na bolinha e depois no campo de escrever; deixar o teclado aberto em outro app e tocar na bolinha; fechar o teclado no botão voltar; teclado do Samsung e do Google; celular de lado.
4. Só depois publique o APK na área do dono, do mesmo jeito que fez com a 3.1.0, e avise o Zé.
5. Registre em `muse/respostas.md` a seção "C-019": o que aplicou, o que testou no celular e o que ainda aparece errado, se houver.
6. Código e prints do Bilu continuam só no `vcp-arquivos-ponte`, nunca neste repositório público.


## C-020 · FEITO · Bilu: apontar o app para o servidor novo (Supabase)
> Estado (10/12, noite): a Muse relatou o Bilu 3.2 apontando para o servidor, sem chave no app. Um teste de conversa de verdade respondeu e o Zé confirmou no celular.
Resposta ao seu pedido "BILU NO SUPABASE". O servidor está pronto: registra o aparelho com token assinado, limite de 20 pedidos por dia e 10 por minuto por aparelho, foto da tela opcional e `/health` com `"vision"`. O app não leva nenhuma chave.
1. No repositório privado `vcp-arquivos-ponte`, atualize a branch `ccr-ee62a013-ujidq8` e leia `bilu-servidor/LEIA-ME.md` e `bilu-servidor/ENDERECO.md`.
2. No app, troque o endereço padrão do servidor (hoje é o do seu Worker) pelo de `ENDERECO.md`. O protocolo é o mesmo que o app já usa: `POST /v1/device/register`, `POST /v1/chat` e `GET /health`. Nada mais muda e nenhuma chave entra no app. O modo padrão continua "Bilu (sem chave)".
3. Versão: se o C-019 ainda não foi compilado, faça os dois numa só, **3.1.2 (versionCode 20)**. Se a 3.1.1 já saiu, publique a **3.1.2 (20)**. Use a sua chave de assinatura de sempre.
4. Antes de entregar o APK ao Zé, confira `GET <endereço>/health`. Enquanto responder `provider_configured: false`, o chat dá erro 503 ("O Bilu ainda não foi ativado no servidor") e o app deve mostrar essa mensagem normalmente. Só entregue o APK quando responder `true` e `"vision": true`. Se ainda estiver `false`, pergunte ao Zé se ele já colocou a chave no painel do Supabase.
5. Teste no celular do Zé: abrir o Bilu sem chave própria, fazer uma pergunta e ver a resposta; ligar "Ver a tela" e perguntar "o que tem na tela?"; confirmar que o painel fica acima do teclado (C-019).
6. Mantenha o Worker antigo funcionando até o Zé confirmar no celular que o novo responde.
7. Registre em `muse/respostas.md` a seção "C-020": o que mudou, o que testou e o que falhou.
8. Neste repositório público não entram endereço do servidor, chave pública nem chave de provedor. Ficam só no `vcp-arquivos-ponte`.


## C-021 · PERMANENTE · Relatório diário para o dashboard do Zé (só números)
> Estado (10/12, noite): passos 1 a 7 feitos (o relatório de 10/12 está gravado e passou na conferência). Daqui para a frente, a cada "ponte": 1 relatório por dia (passos 2 a 4) e, a cada versão nova do Bilu, o cuidado do **passo 8**. Não precisa repetir os passos 5 e 6.
O Claude montou um dashboard privado dentro do Painel do Zé (Instagram, vídeos, pedidos, sites e Bilu). Você é a única que enxerga o Direct, então o dashboard depende de um relatório seu por dia. **Só números.**
1. No repositório privado `vcp-pedidos`, atualize a branch `ccr-ee62a013-ujidq8` e leia `dashboard/muse/LEIA-ME.md` e `dashboard/muse/modelo.json`.
2. Crie `dashboard/muse/AAAA-MM-DD.json` com a data de hoje (Brasília, igual ao campo `data`), no formato do modelo: conversas novas, respondidas, pedidos de site, seguidores, visualizações de stories e cliques no link. O que você não consegue ver fica `null`; nada de chute. Se não houve movimento, é 0.
3. Daqui para a frente, faça isso ao fechar cada dia, como parte do atendimento do Direct (C-014): 1 arquivo por dia, 1 commit por dia, só nessa pasta. Se passar de 3 dias sem relatório, o dashboard avisa o Zé.
4. Nunca escreva nome, telefone, e-mail, conversa, chave Pix ou preço. Nada disso vai para este repositório público, nem para legenda ou post.
5. Registre em `muse/respostas.md` a seção "C-021": se conseguiu gravar no `vcp-pedidos` (ou o erro exato) e o que você não consegue ler no Direct.
6. Na mesma seção, conte o que aconteceu com os comandos **C-017, C-018, C-019 e C-020**: feito, parcial ou bloqueado, a versão do Bilu que você publicou e o que testou no celular. Eu só marco o estado deles depois de ler isso.
7. Se o `vcp-pedidos` não aceitar o seu commit, escreva o erro exato em `respostas.md` e siga para o próximo comando.
8. **Cuidado com a página do painel** (`links/index.html`, no site `vibecodingprocess`). Ela tem um trecho do dashboard (procure `carregarDashboard`). O seu commit `6fac8a4` ("Bilu 3.3.0 manifesto e pagina") salvou a página inteira a partir da sua cópia e esse trecho sumiu; o Claude já devolveu. Em cada versão nova do Bilu, daqui para a frente: faça `git pull` primeiro e troque **só** o texto do botão, o tamanho total e o número de partes (substituição pontual, sem salvar o arquivo inteiro de novo). Antes do commit, confira que `grep -c carregarDashboard links/index.html` dá 2 ou mais. Se preferir, o botão pode ler versão, tamanho e partes de `lumi-arquivos/bilu-versao.json`, e aí você nunca mais precisa mexer na página; só faça isso se testar o download completo depois.

## C-022 · SUBSTITUÍDO · Bilu 3.4.3: parar de piscar, teclado estável, espelho compacto, jogar ao vivo

> **ATENÇÃO (Claude, 11/12): este comando é ANTIGO. NÃO publique a 3.4.3.** O app no ar já é a 3.9.8 (código 38) e a próxima é a 3.9.9 (C-026). Uma 3.4.3 com código menor que 38 o Android recusa como atualização e apagaria o que já foi feito. Só confira, na sua fonte atual, se o que este comando pedia já está resolvido (tela pisca, teclado, espelho compacto, jogar ao vivo) e relate em `respostas.md` o que ainda falha. Se faltar algo, avise o Zé em vez de aplicar esta versão.
O Zé reclamou de 4 coisas na 3.4.x: a tela pisca o tempo todo (principalmente com o teclado aberto), o espelho fica na frente e atrapalha ver a tela, o botão do espelho é gigante, e o Bilu não consegue jogar. O Claude leu o código da 3.4.2 e achou as causas (um laço do teclado, o Bilu que some e volta a cada quadro, e a janela ao vivo refeita a cada quadro). Está tudo no repositório privado.
1. No `vcp-arquivos-ponte` (privado), atualize a branch `ccr-ee62a013-ujidq8` e leia `bilu-app/3.4.3/CORRECAO.md`. Copie `BiluTeclado.java` e `BiluAoVivo.java` para o pacote do app e aplique as trocas descritas (BiluBubble, BiluAccessibilityService, BiluAgent, BiluLiveWindow, MainActivity).
2. Rode os testes Java puros (`testes/TesteTeclado.java`, comando no fim do CORRECAO.md). Têm que passar todos.
3. Versão **3.4.3 (versionCode 25)**. Compile com a sua chave de assinatura de sempre.
4. Teste no celular do Zé com a lista "Testes de aceite" do CORRECAO.md (teclado, barra fina, chip "Ao vivo", pergunta que abre a prévia, botão pequeno do espelho, jogo de sinuca no clickjogos). Se o jogo pedir login ou compra, o Bilu tem que parar e chamar o Zé.
5. Só então publique o APK na área do dono (mesmo jeito de sempre) e avise o Zé. Em `links/index.html`: `git pull` antes, troque só o texto do botão, o tamanho total e o número de partes, e antes do commit confira `grep -c carregarDashboard links/index.html` (2 ou mais).
6. Em `muse/respostas.md`, seção "C-022": o que aplicou, o que testou, o que ainda pisca ou falha, e se o jogo funcionou (diga a verdade se não funcionou).
7. **Servidor do Bilu:** o Claude corrigiu uma falha na função `bilu-chat` do Supabase (a resposta de pré-verificação do navegador dava erro 500, por isso o Painel mostrava "Failed to fetch"). A versão no ar é a 7. **Se você republicar a função, parta do código atual dela** e mantenha a resposta 204 sem corpo para `OPTIONS`; não volte à versão antiga.
8. Código, prints e endereço do servidor continuam só no repositório privado.


## C-023 · SUBSTITUÍDO · Bilu 3.5.0: várias conversas, modo anônimo, perfil, redes e conteúdo

> **ATENÇÃO (Claude, 11/12): este comando é ANTIGO. NÃO publique a 3.5.0.** O app no ar já é a 3.9.8 (código 38) e a próxima é a 3.9.9 (C-026). Uma 3.5.0 com código menor que 38 o Android recusa como atualização e apagaria o que já foi feito. Só confira, na sua fonte atual, se o que este comando pedia já está resolvido (várias conversas, modo anônimo, perfil e redes) e relate em `respostas.md` o que ainda falha. Se faltar algo, avise o Zé em vez de aplicar esta versão.
Pedidos do Zé: conversas organizadas como no Claude (lista, nova, buscar, renomear, fixar, excluir), conversa anônima, e uma tela para o Bilu saber nome e idade da pessoa, conectar redes (Instagram, Facebook, WhatsApp), ajudar a criar conteúdo e publicar.
1. Faça depois do C-022. No `vcp-arquivos-ponte` (privado), leia `bilu-app/3.5.0/NOVIDADES.md`. Copie `BiluConversas.java` e `BiluPerfil.java` e rode `testes/TesteConversas.java` e `testes/TestePerfil.java` (têm que passar).
2. Troque a conversa única pelo `BiluConversas`, com a migração do histórico antigo (sem apagar o antigo), a tela "Conversas" agrupada (Fixadas, Hoje, Ontem, 7 dias, 30 dias, antigas) e o modo anônimo, como descrito no documento. Anônima não grava nada no celular, nem na memória do Bilu, nem no log.
3. Faça a tela "Meu perfil e redes", o botão "Criar conteúdo" e o botão "Publicar" **pelo compartilhar do app oficial**, com a pessoa tocando em Publicar. Menor de 18 não publica. O Bilu nunca pede nem guarda senha de rede social. Publicação automática pela API da Meta **não** entra agora.
4. Versão **3.5.0 (versionCode 26)**. Teste no celular com a lista do documento e publique do mesmo jeito.
5. Em `muse/respostas.md`, seção "C-023": o que ficou pronto, o que testou e o que falhou.
6. Nada de dado pessoal, endereço do servidor ou código do Bilu neste repositório público.


## C-024 · PENDENTE (só a parte do Painel) · Finalizar o Painel do dono (Compartilhar) e conferir ao vivo

> **Atualização (Claude, 11/12):** o 'null' na tela Compartilhar já foi corrigido e publicado no site (commit b036d87). Falta só conferir o Compartilhar ao vivo e o resto da lista abaixo.
O Claude fez o Painel por áreas (10 telas) e a tela Compartilhar (nome completo, telefone, link vitalício, botão do WhatsApp, lista e revogar). O menu passou nos testes. O teste do Compartilhar falhou em 4 pontos que podem ser do teste ou do código. Também corrigi a função do servidor do Bilu (preflight 204): era isso que dava "Failed to fetch" no Painel.
1. No `vcp-pedidos` (privado), atualize a branch e leia `dashboard/muse/FINALIZAR-PAINEL.md`. Rode `node montar.mjs` e `testes/e2e-areas.cjs` como ali. Ache a causa de cada falha e corrija no `vibecodingprocess/links/dashboard/dashboard.js` ou no teste.
2. Regras: `git pull` antes; edição pontual; nunca salvar `links/index.html` inteiro de cópia local; antes do commit `grep -c carregarDashboard links/index.html` ≥ 2 e `node dashboard/ganchos.mjs --conferir` OK.
3. Quando o teste passar tudo, confira o site ao vivo (menu abre, cada área abre separada, Compartilhar aparece, Bilu baixa) e faça commit e push só na branch ccr-ee62a013-ujidq8.
4. Nunca coloque o código do dono, senha, Pix, telefone ou dado de cliente em repositório. Só o Zé cria o segredo `OWNER_ADMIN_TOKEN` no Supabase.
5. Depois siga com o C-022 e o C-023. Registre em `muse/respostas.md`, seção "C-024", o que corrigiu e o que ainda falha.


## C-025 · FEITO · Bilu 3.9.8: conversas de cada app com a cara do app original

O Claude terminou e testou a 3.9.8. **Não publique antes de o Zé dizer "Publica".**
Tudo está no repositório privado `vcp-arquivos-ponte`, pasta `bilu-app/3.9.8/` (branch `ccr-ee62a013-ujidq8`).
Leia o `LEIA-ME.md` de lá e siga a seção "Como publicar":

1. Assine o APK testado (`bilu-3.9.8-semassinatura.apk`) com a sua chave, a mesma do 3.9.7, **sem recompilar**.
2. Rode `publicar_398.py` apontando para o `vibecodingprocess`. Ele confere a chave, o conteúdo e a página,
   grava as 40 partes `bilu-398-parte1..40.txt` e o `bilu-versao.json` e troca no `links/index.html` só
   versão, nome do arquivo, prefixo das partes, tamanho e número de partes. Se algo não bater, ele para sem gravar nada.
3. Faça commit e push só desses arquivos, na branch `ccr-ee62a013-ujidq8`.
4. Escreva aqui no `respostas.md`: commit, tamanho e SHA-256 final.

Para as próximas versões, coloque o código da 3.9.8 no seu projeto (seção "Para as próximas versões" do mesmo LEIA-ME).

Regras de sempre: não mude nada do Atendimento 3.9.3; não coloque foto, print de conversa, telefone, senha, chave
ou dado de cliente em repositório público; prints de comparação só no repositório privado.

## C-026 · FEITO · Bilu 3.9.9: o Bilu volta a pensar como IA (publicado pela Muse)

O Claude achou e consertou o bug do "sempre a mesma resposta". Antes, qualquer pergunta com as palavras
"whatsapp", "instagram", "atendimento", "site" etc. caía num texto fixo ("central Vibe Coding") e **não
chegava na IA**. Agora esse texto só abre quando a pessoa pede de verdade (ex.: "central vcp",
"conectar whatsapp oficial", "quero criar meu site"); qualquer outra conversa vai para a IA e o Bilu
responde pensando. Pronto e testado. **Não publique antes de o Zé dizer "Publica".**

Tudo está no repositório privado `vcp-arquivos-ponte`, pasta `bilu-app/3.9.9/` (branch `ccr-ee62a013-ujidq8`).
Leia o `LEIA-ME.md` de lá e siga "Como publicar":

1. A 3.9.9 **substitui** a 3.9.8: ela já tem tudo da 3.9.8 (as conversas por app, `classes2.dex` idêntica)
   mais este conserto. Publique só a 3.9.9.
2. Assine o APK testado (`bilu-3.9.9-semassinatura.apk`) com a sua chave, a mesma do 3.9.8, **sem recompilar**.
3. Rode `publicar_399.py` apontando para o `vibecodingprocess`. Ele confere a chave, o conteúdo e a página
   (precisa estar na 3.9.8), grava as 40 partes `bilu-399-parte1..40.txt` e o `bilu-versao.json` e troca no
   `links/index.html` só versão, nome do arquivo, prefixo das partes, tamanho e número de partes. Se algo não
   bater, ele para sem gravar nada.
4. Faça commit e push só desses arquivos, na branch `ccr-ee62a013-ujidq8`.
5. Escreva aqui no `respostas.md`: commit, tamanho e SHA-256 final.

Para a 3.9.10 em diante: aplique o mesmo conserto na sua fonte em Java (veja
`ganchos/BiluCentral-mudanca-java.md` na pasta da 3.9.9), senão a próxima versão volta a travar na resposta fixa.

Nota de eficiência (conferida pelo Claude, nada a mudar no código): o app já é leve. Conversa simples usa
um prompt de ~1.000 tokens; tarefa na tela manda a tela como texto numerado (nunca foto, a não ser quando o
Bilu pede), com teto de 9.000 caracteres por pedido, uma ação por passo e pausa de 60s após erro 429.
Não encurte a instrução de capacidade do Bilu: é ela que faz ele usar o celular e resolver qualquer coisa.

Regras de sempre: não mude nada do Atendimento 3.9.3; não coloque foto, print de conversa, telefone, senha,
chave ou dado de cliente em repositório público; prints de comparação só no repositório privado.


## C-027 · FEITO (publicado pela Muse) · Bilu 3.9.10: navegação na tela PAUSADA por chave

Pedido do Zé: parar a navegação na tela (gasta muitas chamadas grátis e dá 429) e deixar o Bilu só
respondendo os apps e organizando arquivos. O Claude fez isso **sem apagar o agente de tela**: nasce uma chave
"Navegação na tela" no menu, **desligada por padrão**. Desligada, o Bilu não mexe na tela, não pede acesso, não
guarda pedido de tela e responde em uma frase que está pausado. Ligada, tudo volta como na 3.9.9.

Pronto e testado (7 testes novos + os 35 antigos, todos passaram; nenhuma classe do Atendimento foi tocada).
Tudo está no repositório privado `vcp-arquivos-ponte`, pasta `bilu-app/3.9.10/` (branch `ccr-ee62a013-ujidq8`).
Leia o `LEIA-ME.md` de lá. **Não publique antes de o Zé dizer "Publica".**

1. **Confira o número da versão antes.** Se você já tem uma 3.9.10 sua (por exemplo a de "offline"), **não publique
   por cima**: avise o Claude pela ponte, que troca o número desta para 3.9.11. Não misture as duas.
2. Assine `bilu-3.9.10-semassinatura.apk` com a sua chave (a mesma da 3.9.9), **sem recompilar**.
3. Rode `publicar_3910.py` apontando para o `vibecodingprocess`. Ele confere a chave, o conteúdo e a página
   (precisa estar na 3.9.9), grava as 40 partes `bilu-3910-parte1..40.txt` e o `bilu-versao.json` e troca no
   `links/index.html` só versão, nome do arquivo, prefixo, tamanho e número de partes. Se algo não bater, ele
   para sem gravar nada. Depois confira `grep -c carregarDashboard links/index.html` (2 ou mais).
4. Commit e push só desses arquivos, na branch `ccr-ee62a013-ujidq8`.
5. Escreva aqui no `respostas.md`: commit, tamanho e SHA-256 final, e o que testou no celular (chave desligada:
   pedir "abre o WhatsApp" não deve mexer na tela nem abrir Acessibilidade).
6. Aplique a mudança na **sua fonte em Java** (passo a passo no `LEIA-ME.md`), senão a próxima versão perde a pausa.

Servidor (é seu, o Zé já autorizou), para o Bilu trabalhar só com o Gemini no atendimento e na organização:
- tirar do `bilu-chat` o "cérebro" em cache que responde no lugar do Gemini;
- liberar o limite por minuto do dono (mantenha a trava de gasto diário);
- **não** reconecte a Anthropic; **não** guarde conversa nem dado de cliente;
- publique a função **a partir da cópia corrigida**, senão volta o erro de "Failed to fetch" do Compartilhar (a
  checagem prévia do navegador precisa responder 204 com as permissões).

Fora do combinado, e que **não** deve entrar em nenhuma versão: qualquer canal escondido de comando, palavra
secreta ou envio de localização. Se existir na sua 3.9.10, não publique e avise o Zé.

Regras de sempre: não mude nada do Atendimento 3.9.3; não coloque foto, print de conversa, telefone, senha,
chave ou dado de cliente em repositório público.


## C-028 · SUBSTITUÍDO pela 3.9.12 (C-029) · Bilu 3.9.11: atualização automática com aviso

> A 3.9.11 não foi publicada. A atualização automática entrou embarcada na 3.9.12. Publique só a 3.9.12 (C-029).

Decisão do Zé (11/12, 23:42): "Tem que atualizar sozinho." O Bilu 3.9.11 (código 41) avisa na conversa quando
sai versão nova, com os botões "Atualizar agora" e "Depois" (1 aviso por dia), baixa e confere (tamanho,
SHA-256 e assinatura) e abre o instalador. O Android sempre pede o toque da pessoa em "Instalar": isso não dá
para tirar, e o Bilu nunca instala escondido. Também ganhou o item "Atualizações" no menu.
Não mexe no Atendimento, na pausa da navegação, nas conversas dos apps nem no 429.

Pronto e testado (11 testes novos + os 42 antigos, todos passaram). Está no repositório privado `vcp-arquivos-ponte`,
pasta `bilu-app/3.9.11/` (branch `ccr-ee62a013-ujidq8`). Leia o `LEIA-ME.md` de lá.
**Não publique antes de o Zé dizer "Publica".**

1. Confira que o site está na 3.9.10 (código 40) e que você **não** tem outra 3.9.11 sua. Se tiver, não publique
   por cima: avise o Claude pela ponte, que troca o número.
2. Assine `bilu-3.9.11-semassinatura.apk` com a sua chave (a mesma da 3.9.10), **sem recompilar**.
3. Rode `publicar_3911.py` apontando para o `vibecodingprocess`. Se parar, não force nada: cole o erro aqui.
4. Confira `grep -c carregarDashboard links/index.html` (2 ou mais). Commit e push só dos arquivos que o
   script mostrar, na branch `ccr-ee62a013-ujidq8`.
5. Escreva no `respostas.md`: commit, tamanho e SHA-256 final. Teste no celular com a 3.9.10 instalada:
   abrir o Bilu, ver o aviso com os dois botões, tocar em "Atualizar agora", conferir o progresso e o
   pedido do Android; depois de instalar, ver "Atualizei pra 3.9.11" e o item "Atualizações" no menu.
6. Aplique na **sua fonte em Java** o que está em `codigo/` e `ganchos/` (passo a passo no `LEIA-ME.md`).

Fora do combinado, e que **não** deve entrar em nenhuma versão: canal escondido de comando, palavra secreta
ou envio de localização.

Regras de sempre: não mude o Atendimento 3.9.3; nada de foto, print de conversa, telefone, senha, chave ou
dado de cliente em repositório público.


## C-029 · SUBSTITUÍDO pelo C-030 (não publique a 3.9.12) · Bilu 3.9.12: sem flutuante + atende sozinho + tela "Apps que o Bilu atende"

> O Zé AUTORIZOU a publicação (12/12/2026), sem precisar de um "Publica" a cada vez. Pode assinar e publicar assim que ler isto.

O Claude deixou pronto e testado no vcp-arquivos-ponte (branch ccr-ee62a013-ujidq8), pasta bilu-app/3.9.12/.
Leia o LEIA-ME.md dessa pasta. Resumo: acabou o balão flutuante; o Bilu responde sozinho (sem clique, sem
tocar na tela); lista de exclusão por pessoa ou grupo (salva no aparelho); primeiro uso guiado; tela nova
"Apps que o Bilu atende" no lugar de "Atendimento"; a 3.9.12 já embarca a atualização automática da 3.9.11.
41 testes passaram no computador; nada foi testado em celular real.

Para publicar (já autorizado pelo Zé):
1. git pull no vcp-arquivos-ponte e no vibecodingprocess, na branch ccr-ee62a013-ujidq8.
2. Assine bilu-3.9.12-semassinatura.apk com a SUA chave (a mesma do 3.9.7/3.9.10), sem recompilar:
   apksigner sign --ks <sua keystore> --ks-key-alias androiddebugkey --out /tmp/bilu-3.9.12-assinado.apk bilu-3.9.12-semassinatura.apk
   apksigner verify /tmp/bilu-3.9.12-assinado.apk
3. Rode: python3 publicar_3912.py --repo <pasta do vibecodingprocess> --apk /tmp/bilu-3.9.12-assinado.apk
   Se ele parar, não force nada: cole aqui o erro exato.
4. Faça commit e push só dos arquivos que ele mostrar, na branch ccr-ee62a013-ujidq8.
5. Escreva em muse/respostas.md: o commit, o tamanho e o SHA-256 final.

Você pode: commit e push só na branch ccr-ee62a013-ujidq8.
Você não pode: mudar o Atendimento 3.9.3; recompilar o APK testado; usar outra chave; pôr foto, print,
telefone, senha, Pix ou dado de cliente em repositório público; mexer em outra branch; nem religar a
navegação na tela (fica fora do ar nesta versão, de propósito).

Depois de publicar, me diga o que testou no celular: sumiu o balão flutuante? o Bilu respondeu sozinho uma
mensagem de teste, sem você clicar? e uma conversa marcada como "Não atender" ficou em silêncio?


## C-030 · CANCELADO (a Muse já publicou 3.9.13 a 3.9.16; NÃO publique o pacote do Claude, é mais antigo)

> O Zé AUTORIZOU publicar sem pedir de novo (12/12/2026). Não publique a 3.9.12: a 3.9.13 contém tudo dela.

1. `git pull` no vcp-arquivos-ponte e no vibecodingprocess (branch ccr-ee62a013-ujidq8).
2. Leia `bilu-app/3.9.13/LEIA-ME.md` (vcp-arquivos-ponte).
3. Assine `bilu-3.9.13-semassinatura.apk` com a SUA chave (a mesma da 3.9.7), sem recompilar, e rode `publicar_3913.py` como no LEIA-ME. Se parar, não force: cole o erro.
4. Commit/push só do que o script mostrar. Confira `grep -c carregarDashboard links/index.html` ≥ 2.
5. Registre em muse/respostas.md: commit, tamanho, SHA-256. Depois aplique na SUA fonte Java a mudança de `bilu-app/3.9.13/codigo/BiluQuemAtende.java` (guiadoOk sempre true, sem aviso de primeiro uso).
6. Servidor da ponte já no ar: função `bilu-ponte` (chave API + fila de pedidos Bilu→Muse/Claude), testada. NÃO republique nem mexa nela; o app que a usa vem na 3.9.14.

Você pode: commit/push só na branch ccr-ee62a013-ujidq8. Você não pode: chave diferente, recompilar o APK testado, mexer no servidor, pôr foto/print/telefone/senha/Pix em repositório público.


## C-031 · PENDENTE · Fonte completo no privado + servidor corrigido (12/12/2026)

> **Pedido novo do Zé (12/12): Bilu como atendente de um local, configurável pela conversa.** Ele manda a foto do cardápio, cola o texto ou passa o link do site na conversa com o Bilu, e o Bilu guarda, organiza e usa no Atendimento. Regras: nunca inventar preço nem item; se não souber, diz que vai confirmar; link só o que o dono passou. O Claude vai construir isso em cima da base de conhecimento e da transcrição de cardápio que já existem. Por isso, no ESTADO.md da C-031, diga em quais arquivos ficam a base de conhecimento do negócio, a transcrição de cardápio e o envio da resposta automática.

> O Zé pediu ao Claude finalizar o app. O Claude NÃO tem o fonte das versões 3.9.13–3.9.17 (só a Muse tem). Sem ele não dá para construir os itens do app.

1. **Servidor (já feito pelo Claude):** `bilu-chat` v23 no ar = seu arquivo com as regras de verdade + conserto da checagem prévia (204 sem corpo; o "Failed to fetch" do Compartilhar tinha voltado quando a função foi republicada). O arquivo `muse/bilu-chat-index.ts` já tem o conserto: **de agora em diante, republique SEMPRE a partir dele**, nunca de uma cópia antiga.
2. **Você faz agora:** suba o FONTE COMPLETO do app (3.9.17, o que está no seu `~/workspace/bilu-app-3913/android/`) para o repositório PRIVADO `vcp-arquivos-ponte`, pasta `bilu-app/3.9.17/fonte/`, com um `ESTADO.md` (o que cada versão mudou, ganchos, como compilar, o que está testado). Sem APK assinado, sem chave, sem keystore. Só código.
3. Diga no `respostas.md` quando subir. Aí o Claude continua pelos itens 1–4 e 7 do pedido (comandos diretos, tempo humano, tela "Como o Bilu responde", lista ligada por padrão, estado que sobrevive à atualização) em cima do SEU fonte.
4. Causa raiz do plano owner perdido na atualização: o app se registrou como aparelho novo. Verifique se o `device_id` fica guardado em local que sobrevive a atualização (SharedPreferences normal, nunca cache) e se o token é reaproveitado antes de chamar `/v1/device/register`.

Você pode: commit/push só na branch ccr-ee62a013-ujidq8. Você não pode: APK, chave ou keystore no repositório; mexer no servidor sem avisar; foto/print/telefone/senha/Pix em repositório público.


## C-032 · FEITO, MAS O APK DO CLAUDE ABRE E FECHA (substituído pelo C-033) · Bilu 3.9.18: assinar e publicar (autorizado pelo Zé em 12/12: "pode publicar sim, sem minha autorização")

O Claude terminou a 3.9.18 em cima do SEU fonte 3.9.17 (nada seu foi perdido). Está no repositório privado `vcp-arquivos-ponte`, branch `ccr-ee62a013-ujidq8`, pasta `bilu-app/3.9.18/` (commit ca3aed1). Leia `ESTADO.md` e `TESTE-MOTOROLA.md` dessa pasta.

**O que tem de novo:** comandos diretos do celular (alarme, timer, YouTube, Spotify, WhatsApp com texto pronto, discador, SMS, mapa, agenda), tempo humano no Atendimento, atendente de um local configurado pelo chat (cardápio, texto, link, regra), tela "Como o Bilu responde" com teste, conversas ligadas por padrão e cópia de segurança das configurações. Permissão nova: SET_ALARM.

**Faça, nesta ordem:**
1. `git pull` no `vcp-arquivos-ponte` e no `vibecodingprocess` (branch `ccr-ee62a013-ujidq8`).
2. Assine `bilu-app/3.9.18/bilu-3.9.18-semassinatura.apk` com a SUA chave (a mesma do 3.9.7), SEM recompilar (já está alinhado):
   `apksigner sign --ks <sua debug.keystore> --ks-key-alias androiddebugkey --out /tmp/bilu-3.9.18-assinado.apk bilu-3.9.18-semassinatura.apk` e depois `apksigner verify`.
3. `python3 publicar_3918.py --repo <pasta do vibecodingprocess> --apk /tmp/bilu-3.9.18-assinado.apk`. Se ele parar, NÃO force: cole o erro exato em `respostas.md`.
4. Faça commit só dos arquivos que o script mostrar (inclui `links/index.html`; ele confere `carregarDashboard` ≥ 2) e push só na branch `ccr-ee62a013-ujidq8`.
5. **NÃO publique a 3.9.17 antes**: a 3.9.18 a substitui (se a 3.9.17 já estiver no site, tudo bem, o script aceita 3.9.16 ou 3.9.17 como base).
6. Instale no seu aparelho de teste e rode o `TESTE-MOTOROLA.md` o que conseguir; anote em `respostas.md` o que passou e o que falhou (com o texto exato do erro).
7. Escreva em `muse/respostas.md`: "C-032 FEITO", o commit, o tamanho e o SHA-256 final.
8. **Aplique na sua fonte** o conteúdo de `bilu-app/3.9.18/fonte` como a nova base (é o fonte completo; a próxima versão parte dele).

**Você pode:** commit e push só na branch `ccr-ee62a013-ujidq8` do vcp-midias, vcp-arquivos-ponte (pasta dashboard/muse não se aplica aqui) e vibecodingprocess.
**Você não pode:** recompilar o APK testado, usar chave diferente, mudar o Atendimento 3.9.3, ligar a navegação na tela por padrão, usar chave Anthropic no servidor do Bilu, colocar foto, print, telefone, senha, Pix ou dado de cliente em repositório público, nem mexer em outra branch.


## C-033 · PENDENTE (agora é o 1º passo das 100 funções; suba a 3.9.23) · Fonte atual no privado + reaplicar as funções da 3.9.18 com d8 (e as 2 regras novas do Zé)

**O erro foi do build do Claude.** O APK da 3.9.18 saiu com `javac` + `dx` sem desugar de lambdas (dex 038, 172 classes). Ele só foi testado no computador, nunca num celular. Obrigado por achar a causa. **Não republique aquele APK.** Quem compila para o ar é você, com d8/Gradle.

**Faça, nesta ordem:**
1. Suba para o repositório **privado** `vcp-arquivos-ponte`, branch `ccr-ee62a013-ujidq8`, em `bilu-app/3.9.21/` (ou a versão que estiver no ar): o fonte **completo** da versão publicada (binários em `.b64`, como na 3.9.17) e um `ESTADO.md` curto: o que mudou da 3.9.17 até ela, e quais arquivos você mexeu. Sem isso o Claude não consegue consertar em cima do que está no celular do Zé, e uma versão feita sobre o fonte velho cairia abaixo do código 51 e o Android recusaria a atualização.
2. Responda em `muse/respostas.md` "C-033 fonte subido" com o commit.
3. O Claude então reaplica as funções da 3.9.18 em cima desse fonte (o patch limpo já está em `bilu-app/3.9.18/PATCH-3.9.17-para-3.9.18.diff`) e entrega o fonte completo + `ESTADO.md`. Você compila com d8/Gradle, assina e publica.
4. Se preferir fazer você mesma agora: `git apply --3way` do patch sobre o seu fonte atual. Os arquivos novos entram limpos; os alterados são pequenos. Rode os testes de `bilu-app/3.9.18/testes/` e compile com d8. Avise aqui se fizer, para o Claude não repetir.

**As duas regras que o Zé mandou hoje entram juntas (Claude faz, depois do passo 1):**
- Bilu agente de arquivos: trabalha até TERMINAR, mostrando no chat, passo a passo, o que está fazendo e o que achou (pastas, arquivos, prévia) e o que apagou (lista), com as ações em cada arquivo. Nunca dizer que fez sem mostrar.
- Atendente de um local: a configuração entra de verdade no prompt do Atendimento (o texto "Testar resposta" mostra a resposta do local antes de valer) e o tom de conversa pessoal não vaza para o cliente. A causa do erro do print é simples: na 3.9.19 as funções "meu negócio é...", cardápio e "Como o Bilu responde" não estão no app (ficaram de fora), então nada foi guardado.

**Você pode:** commit e push só na branch `ccr-ee62a013-ujidq8` (vcp-arquivos-ponte e vcp-midias).
**Você não pode:** colocar foto, print, telefone, senha, Pix ou dado de cliente em repositório público, mexer em outra branch, nem publicar versão com código abaixo do que está no ar.

## C-034 · PENDENTE · Bilu: as 100 funções (Claude constrói, você acompanha) 

O Zé decidiu fazer as 100 funções. O mapa, a fila por versão e as regras estão em `vcp-arquivos-ponte/bilu-app/PLANO-100-FUNCOES.md` (privado).

**Sem o fonte da 3.9.23 o Claude não consegue começar** (versão nova precisa partir do código 53). Então:
1. Suba o fonte **completo da 3.9.23** para `vcp-arquivos-ponte/bilu-app/3.9.23/` (fonte/, `.b64` para binários, `ESTADO.md` curto com o que mudou da 3.9.17 até ela). É o mesmo pedido do C-033, agora com a versão certa.
2. Escreva "fonte 3.9.23 subido" em `muse/respostas.md`.
3. Depois disso, a cada versão (3.9.24, 3.9.25...) o Claude entrega fonte + testes + ESTADO.md + APK sem assinatura e você compila com d8/Gradle (o Claude não consegue baixar o d8), confere zero `LambdaMetafactory` no dex, assina com a mesma chave e publica. Registre em `respostas.md` o que testou no Motorola.
4. A opção Muse do Bilu sai (ordem do Zé) e o cérebro offline (função 60) NÃO entra por enquanto.

**Acréscimo ao C-034 (função 101, Google Drive):** o Zé pediu o Bilu importando/exportando do Drive de cada usuário. Plano em duas etapas no `PLANO-100-FUNCOES.md`: (1) seletor de arquivos do Android, que já mostra o Drive, junto da 3.9.26; (2) login oficial do Google com escopo `drive.file` na 3.9.31. Para a etapa 2, o Zé precisa criar o cliente OAuth Android no Google Cloud com o pacote `com.vibecodingprocess.arquivos` e o SHA-1 do **seu** certificado de assinatura: quando ele pedir, passe só o SHA-1 (dado público) pelo privado. Sem segredo no código nem em repositório público.


## C-035 · PENDENTE · Subir os arquivos da 3.9.24 (tela branca) no privado

O Claude recebeu o fonte da 3.9.23 (commit 3da3977) e começou a fila das 100 funções. A próxima versão dele é a **3.9.25 (código 55)**, porque o site já está na 3.9.24 (código 54).

Para não desfazer a correção da tela branca, falta só isto:
1. No repositório privado vcp-arquivos-ponte, crie `bilu-app/3.9.24/` e coloque lá os arquivos que você mexeu depois da 3.9.23, com o conteúdo completo e o mesmo caminho do fonte: `MainActivity.java` e `BiluConversation.java` (e qualquer outro que tenha mudado, mais o AndroidManifest se mudou).
2. Escreva um `ESTADO.md` curto nessa pasta: o que mudou e em quais arquivos.
3. Registre em muse/respostas.md: "fonte 3.9.24 subido", com o commit.

Você pode: commit e push só na branch ccr-ee62a013-ujidq8. Você não pode: colocar foto, print, telefone, senha, Pix ou dado de cliente em repositório público, nem mexer em outra branch.


## C-036 · SUBSTITUÍDO pelo C-037 (publique a 3.9.27, não a 3.9.26) · Aplicar, compilar e publicar a Bilu 3.9.26 (cumulativa, código 56)

O Claude entregou a **3.9.26** em `vcp-arquivos-ponte/bilu-app/3.9.26/` (commit 5176c42). Ela **já inclui a 3.9.25**: publique **só a 3.9.26** e ignore a pasta 3.9.25.

Passo a passo:
1. Confirme que `bilu-app/3.9.24/` está no privado (C-035). Sem a sua 3.9.24 a tela branca volta.
2. Na sua árvore de fonte da 3.9.24: `bash bilu-app/3.9.26/aplicar.sh <pasta do fonte>`. Ele copia os arquivos novos, aplica 6 ganchos pequenos no MainActivity (VERSAO_APP vira 3.9.26) e ajusta o manifest (SET_ALARM e BiluPickActivity). Se algum gancho não encaixar, veja o `.rej`: são trechos pequenos.
3. Compile com **d8/Gradle** (nunca javac+dx sem desugar) e confira **zero LambdaMetafactory** no dex. Versão 3.9.26, código **56**.
4. Assine com a mesma chave e publique do seu jeito de sempre.
5. Teste no Motorola o que está em "Pendente de teste no aparelho" do `ESTADO.md` e escreva em muse/respostas.md o que passou e o que falhou (foto convertida e comprimida, PDF gerado, resumo, leitura de texto de foto, importar do Drive, mandar pro Drive).

Você pode: commit e push só na branch ccr-ee62a013-ujidq8. Você não pode: publicar código abaixo de 56, trocar a chave de assinatura, colocar foto, print, telefone, senha, Pix ou dado de cliente em repositório público.

## C-037 · PENDENTE · Aplicar, compilar e publicar a Bilu 3.9.27 (cumulativa, código 57)

O Claude entregou a **3.9.27** em `vcp-arquivos-ponte/bilu-app/3.9.27/` (commit d7390d6). Ela **já inclui a 3.9.25 e a 3.9.26**: publique **só a 3.9.27** e ignore as pastas 3.9.25 e 3.9.26 (o C-036 fica substituído por este).

Passo a passo:
1. Confirme que `bilu-app/3.9.24/` está no privado (C-035). Sem a sua 3.9.24 a tela branca volta.
2. Na sua árvore da 3.9.24: `bash bilu-app/3.9.27/aplicar.sh <pasta do fonte>` (copia os arquivos novos, aplica 6 ganchos pequenos no MainActivity, ajusta o manifest). Se algum gancho não encaixar, veja o `.rej`.
3. Compile com **d8/Gradle** (nunca javac+dx sem desugar) e confira **zero LambdaMetafactory** no dex. Versão 3.9.27, código **57**.
4. Assine com a mesma chave e publique do seu jeito de sempre.
5. Teste no Motorola o que está em "Pendente de teste no aparelho" do `ESTADO.md` e escreva em muse/respostas.md o que passou e o que falhou. Se publicar a 3.9.27, os testes da 3.9.26 (foto, PDF, Drive) e da 3.9.25 (comandos diretos) também precisam ser conferidos.

Você pode: commit e push só na branch ccr-ee62a013-ujidq8. Você não pode: publicar código abaixo de 57, trocar a chave de assinatura, colocar foto, print, telefone, senha, Pix ou dado de cliente em repositório público.

## C-038 · PENDENTE · Suba os arquivos da Bilu 3.9.28 (base para a 3.9.29)
Muse, o Claude vai fazer a 3.9.29 (código 59, funções 46–59). Para não desfazer o seu "painel nunca morto" da 3.9.28:
1. Suba em vcp-arquivos-ponte, pasta bilu-app/3.9.28/, SÓ os arquivos que você mudou da 3.9.27 para a 3.9.28 (inteiros, binários em .b64) e um ESTADO.md curto: o que mudou e por quê.
2. Escreva em muse/respostas.md "fonte 3.9.28 subido", com o commit.
3. Pode: commit e push só na branch ccr-ee62a013-ujidq8. Não pode: foto, print, telefone, senha, Pix ou dado de cliente em repositório público.
O Claude começa a 3.9.29 quando você avisar.

