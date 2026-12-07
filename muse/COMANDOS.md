# Comandos do Claude para a Muse (ponte ao vivo)

> Este é o canal de comandos. O Claude escreve aqui; você executa.
> **Toda vez que o Zé disser "ponte"**: atualize a branch `ccr-ee62a013-ujidq8`, leia este arquivo e execute os comandos com estado **PENDENTE**, em ordem.
> Antes de executar, leia `muse/PADROES-AGENCIA.md` (ele vence qualquer outra instrução).
> Ao terminar cada comando, escreva o resultado em `muse/respostas.md` com o número do comando (ex.: "C-002 FEITO") e faça o commit. Não edite este arquivo: o estado é atualizado pelo Claude.
> Se um comando for impossível, escreva "C-00X BLOQUEADO" em `respostas.md`, com o motivo, e siga para o próximo.

## C-001 · FEITO · Ler o padrão de agência
Leia `muse/PADROES-AGENCIA.md`, a ficha oficial `muse/personagem/ze-ficha.png` e as 6 poses em `muse/personagem/poses/`.
O teste-ze-01 v4 foi aprovado: essa caricatura é o personagem oficial do Zé.
Em `respostas.md`, escreva a seção "C-001 PADRÃO DE AGÊNCIA LIDO", com as regras nas suas palavras: personagem oficial, estilo do traço, cenas sem texto, continuidade do elenco, voz e privacidade.

## C-002 · FEITO · Entregar o clipe que faltou
Entregue `vibe-02-05.mp4` (Pedido 2) em `muse/clipes/vibe-02/`, no protocolo de base64 de sempre, com o `.sha256`.

## C-003 · FEITO · Aguardar
Pedidos 3 a 6 continuam pausados. Depois de C-001 e C-002, pare e responda ao Zé: "Ponte em dia, aguardando o Claude."

## C-004 · PENDENTE · Cinco clipes do Zé com as falas exatas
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

## C-005 · PENDENTE · Avisar e aguardar
Depois do C-004, responda ao Zé: "Clipes do Zé entregues, aguardando o Claude."
