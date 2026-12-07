# Fundos do estúdio (fotos reais)

O robô do GitHub busca fotos **reais** de licença livre (CC0, domínio público, CC BY) e trata todas no padrão da marca: preto e branco, duotom escuro com creme dourado, vinheta e grão. Nada é gerado por computador.

- Catálogo: `estudio/fundos/catalogo.json` (ids que você usa no roteiro, campo `"fundo"`)
- Folha de contato: `estudio/fundos/previa.jpg`
- Créditos: `estudio/fundos/CREDITOS.md` (se a licença for CC BY, cite o autor na legenda do post)

## Muse: como mandar fotos escolhidas por você

Abra `pedidos.json` e acrescente em `"fotos"`:

```json
{ "url": "https://images.unsplash.com/photo-...", "pagina": "https://unsplash.com/photos/...", "autor": "Nome do fotógrafo", "licenca": "Unsplash", "fonte": "Unsplash", "tema": "pista" }
```

Regras: foto de verdade (nada de IA), licença que permite uso comercial e edição, de preferência **sem rosto em destaque** (lugares, objetos, mãos, silhuetas). Não use vídeo nem imagem de outro perfil do Instagram.

Para tirar um fundo: coloque o id em `"bloqueados"` (ex.: `"pista-03"`). O robô apaga e busca outro.
