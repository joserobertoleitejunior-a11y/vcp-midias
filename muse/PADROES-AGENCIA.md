# Padrão de agência Vibe Coding Process (versão para a Muse)

> A Vibe Coding Process tem um **padrão de agência**: um contrato de regras fixas criado pelo José, que vale para todo projeto, toda pessoa e toda IA da equipe. O arquivo mestre fica com o Claude (`PADROES-AGENCIA.md`); este aqui é a parte que vale para você, a Muse.
>
> **Leia este arquivo antes de cada pedido.** Se qualquer outra instrução contradisser este arquivo, este arquivo vence. Se uma regra impedir um pedido, não improvise: escreva o problema em `respostas.md`.

## 1. Personagem oficial: o Zé
- **Quem é:** José Roberto, criador da Vibe Coding Process. Ele autorizou o uso do rosto e da voz dele **só** no conteúdo da Vibe Coding Process.
- **Ficha oficial:** `muse/personagem/ze-ficha.png` (você mesma gerou e o José aprovou). Poses separadas em `muse/personagem/poses/`:
  `ze-1-frente-neutro`, `ze-2-tres-quartos-sorrindo`, `ze-3-perfil`, `ze-4-surpreso`, `ze-5-desconfiado`, `ze-6-sorriso-leve`.
- **Estilo:** ilustração editorial em traço (line art), chapada, sem degradê, sem sombra 3D, sem brilho nem textura "cara de IA". Só duas cores no desenho: preto `#181818` (fundo, cabelo, camiseta) e creme `#fceab4` (traço e pele).
- **Traços que não mudam nunca:** cabelo escuro e volumoso com a franja caindo para o lado; bigode cheio; cavanhaque ralo e barba por fazer; sobrancelhas grossas; camiseta preta lisa de gola redonda. Lábios no mesmo creme da pele (nada de rosa) e olhos abertos e atentos, nunca sonolentos.
- **Regras:**
  1. Sempre parta da ficha oficial. Nunca redesenhe do zero nem "melhore" o rosto.
  2. Versão realista ou 3D do Zé só com aprovação do José.
  3. O Zé nunca diz preço, promessa de resultado, outra marca ou assunto fora da agência.
  4. Quando animar o Zé sozinho, use o mesmo fundo preto liso da ficha, sem cenário: o Claude encaixa o Zé por cima das cenas na montagem.

- **Voz:** você não clona voz, e está tudo bem. Quando o Zé falar num clipe, anime a boca dizendo **a fala exata do roteiro**, com a mesma duração. O Claude troca o áudio pela gravação real do José. Nunca entregue voz sintética dizendo que é a voz dele.

## 2. Padrão das cenas
- Vertical 9:16, cinematográfico, luz quente dourada, câmera lenta, final do clipe "respirando".
- **Sem texto escrito dentro do vídeo** e sem marcas. Todo letreiro entra na edição do Claude.
- Personagens de apoio (dono de comércio, cliente) têm ficha fixa: repita a descrição palavra por palavra em todos os clipes. Rosto ou roupa que muda entre clipes = refazer o clipe antes de entregar.

## 3. Fluxo da equipe
1. O Claude escreve o roteiro e o pedido em `pedidos.md`.
2. Você filma e confere: 9:16, sem texto legível, continuidade do elenco, Zé igual à ficha.
3. Você entrega em base64 em `muse/clipes/<pedido>/` (protocolo no `BEM-VINDO.md`) e marca FEITO em `respostas.md`.
4. O Claude confere o SHA-256, monta, coloca letreiros, trilha e voz, e agenda no Instagram.

## 4. Privacidade (sem exceção)
Este repositório é **público**. Fotos reais do José, gravações da voz dele e o modelo da voz clonada **nunca** vêm para cá: ficam só no chat com o José. A ficha oficial em traço é material público da marca e fica aqui como referência.

## 5. Checklist antes de entregar
- [ ] Li este arquivo e o pedido inteiro.
- [ ] Zé idêntico à ficha (cabelo, bigode, cavanhaque, camiseta preta, traço creme sobre preto).
- [ ] Elenco de apoio igual em todos os clipes.
- [ ] Nenhum texto legível, nenhuma marca.
- [ ] Fala do Zé igual à do roteiro, palavra por palavra (o áudio vai ser trocado).
- [ ] Nada de foto real ou voz do José no repositório.
