#!/usr/bin/env python3
"""Estúdio da ponte, passo 1: prepara um roteiro da Muse para a montagem.

    python3 estudio/preparar.py muse/estudio/roteiros/ponte-01.json trabalho/ponte-01

- confere o roteiro (campos, tamanhos, regras do padrão de agência);
- remonta as poses da Muse (PNG em base64: <arquivo>.png.b64.001 ... + .sha256);
- recorta o Zé do fundo (verde chapado ou claro), vetoriza o traço (potrace) e
  acha a ponta do gesto (o dedo que aponta);
- gera a trilha (música feita em código, sem direito autoral de terceiros);
- grava trabalho/roteiro.json com os tempos de cada cena.
Erros vão para trabalho/erros.txt (o robô copia para muse/estudio/saida/<id>.md).
"""
import base64, glob, hashlib, json, os, re, shutil, subprocess, sys
from collections import deque

import numpy as np
from PIL import Image, ImageFilter

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PADRAO = os.path.join(RAIZ, 'estudio', 'personagem', 'padrao')
FUNDOS = os.path.join(RAIZ, 'estudio', 'fundos')
TIPOS_GRAF = {'fluxo', 'lista', 'numero', 'cartao'}
PROIBIDO = [r'r\$\s*\d', r'\bpre[cç]o\b', r'\brob[oô]\b', r'@\w+\.(com|br)', r'\b\d{4,5}-?\d{4}\b']
ALT_VETOR = 2400  # altura em pixels usada para vetorizar (o traço fica liso)

erros, avisos = [], []


def juntar_b64(caminho):
    """Devolve os bytes de <caminho> (arquivo direto ou partes .b64.NNN). None se não houver."""
    if os.path.isfile(caminho):
        return open(caminho, 'rb').read()
    partes = sorted(glob.glob(caminho + '.b64.*'), key=lambda s: int(re.sub(r'\D', '', s.rsplit('.', 1)[-1]) or 0))
    if not partes:
        return None
    txt = re.sub(r'\s+', '', ''.join(open(p, encoding='utf-8').read() for p in partes))
    txt = re.sub(r'^data:[^,]*,', '', txt)
    try:
        dados = base64.b64decode(txt + '=' * (-len(txt) % 4))
    except Exception as e:
        erros.append(f'{os.path.relpath(caminho, RAIZ)}: base64 inválido ({e})'); return None
    sha = caminho + '.sha256'
    if os.path.exists(sha):
        esperado = (open(sha).read().split() or [''])[0].lower()
        if hashlib.sha256(dados).hexdigest() != esperado:
            erros.append(f'{os.path.relpath(caminho, RAIZ)}: sha256 não confere ({len(partes)} partes); falta parte ou parte cortada'); return None
    return dados


def recortar(img):
    """Máscaras (silhueta, tinta) do personagem. Aceita fundo verde chapado ou fundo claro."""
    a = np.asarray(img.convert('RGB')).astype(np.int16)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    borda = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    br, bg, bb = np.median(borda, axis=0)
    if bg > br + 40 and bg > bb + 40:  # verde
        fundo_cand = (g > 70) & (g > r + 35) & (g > b + 35)
    else:  # claro (branco ou cinza claro)
        fundo_cand = (r > br - 28) & (g > bg - 28) & (b > bb - 28) & (np.abs(r - b) < 30)
        if bg < 200:
            avisos.append('fundo da pose não é verde nem claro; o recorte pode falhar (peça fundo verde #00B140)')
    h, w = fundo_cand.shape
    fundo = np.zeros_like(fundo_cand)
    q = deque((y, x) for x in range(w) for y in (0, h - 1) if fundo_cand[y, x])
    q.extend((y, x) for y in range(h) for x in (0, w - 1) if fundo_cand[y, x])
    for y, x in q: fundo[y, x] = True
    while q:
        y, x = q.popleft()
        for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= ny < h and 0 <= nx < w and fundo_cand[ny, nx] and not fundo[ny, nx]:
                fundo[ny, nx] = True; q.append((ny, nx))
    sil = ~fundo
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    return sil, (lum < 105) & sil


def potrace(mask, saida, opts):
    pbm = saida[:-4] + '.pbm'
    Image.fromarray(np.where(mask, 0, 255).astype(np.uint8)).convert('1').save(pbm)
    subprocess.run(['potrace', pbm, '-s', *opts, '-o', saida], check=True)
    os.remove(pbm)


def preparar_pose(nome, origem, destino):
    os.makedirs(destino, exist_ok=True)
    dados = juntar_b64(os.path.join(RAIZ, origem)) if origem else None
    if dados is None:
        if origem:
            avisos.append(f'pose "{nome}": não achei {origem} (nem em base64); usei a pose padrão (apontando)')
        for f in ('silhueta.svg', 'tinta.svg', 'meta.json'):
            shutil.copy(os.path.join(PADRAO, f), destino)
        return
    img = Image.open(__import__('io').BytesIO(dados)).convert('RGB')
    esc = max(1.0, ALT_VETOR / img.height)
    img = img.resize((round(img.width * esc), round(img.height * esc)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.0))
    sil, tinta = recortar(img)
    ys, xs = np.where(sil)
    if len(xs) < 1000:
        erros.append(f'pose "{nome}": não consegui separar o personagem do fundo'); return
    x0, y0, x1, y1 = int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())
    if x0 <= 2 or y0 <= 2 or x1 >= img.width - 3 or y1 >= img.height - 3:
        avisos.append(f'pose "{nome}": o personagem encosta na borda da imagem (deixe folga e os pés dentro do quadro)')
    # ponta do gesto: ponto mais à direita na metade de cima do corpo
    cima = ys < y0 + (y1 - y0) * 0.55
    i = int(np.argmax(np.where(cima, xs, -1)))
    meta = {'largura': img.width, 'altura': img.height, 'caixa': [x0, y0, x1, y1], 'ponta': [int(xs[i]), int(ys[i])]}
    potrace(sil, os.path.join(destino, 'silhueta.svg'), ['-t', '40', '-a', '1.1', '-O', '0.6'])
    potrace(tinta, os.path.join(destino, 'tinta.svg'), ['-t', '12', '-a', '1.0', '-O', '0.4'])
    json.dump(meta, open(os.path.join(destino, 'meta.json'), 'w'))


def resolver_fundo(valor):
    """id do catálogo (ex.: "pista-02") ou caminho de uma foto no repositório. Devolve (caminho, item) ou (None, None)."""
    if not valor or str(valor).lower() in ('nenhum', 'sem', 'liso'):
        return None, None
    valor = str(valor)
    try:
        cat = {f['id']: f for f in json.load(open(os.path.join(FUNDOS, 'catalogo.json'), encoding='utf-8'))['fundos']}
    except (FileNotFoundError, KeyError, ValueError):
        cat = {}
    if valor in cat:
        arq = os.path.join(FUNDOS, cat[valor]['arquivo'])
        if os.path.isfile(arq):
            return arq, cat[valor]
    arq = os.path.join(RAIZ, valor)
    if valor.lower().endswith(('.jpg', '.jpeg', '.png')) and os.path.isfile(arq):
        return arq, None
    avisos.append(f'fundo "{valor}" não está no catálogo (estudio/fundos/catalogo.json); a cena ficou com o fundo liso')
    return None, None


def preparar_fundos(r, trab):
    os.makedirs(os.path.join(trab, 'fundos'), exist_ok=True)
    creditos, feitos = [], {}
    for c in r['cenas']:
        valor = c.get('fundo', r.get('fundo'))
        if valor in feitos:
            c['fundoArq'] = feitos[valor]; continue
        arq, item = resolver_fundo(valor)
        feitos[valor] = None
        if not arq:
            continue
        nome = re.sub(r'[^a-z0-9-]', '-', os.path.splitext(os.path.basename(arq))[0].lower()) + '.jpg'
        Image.open(arq).convert('RGB').resize((1080, 1920), Image.LANCZOS).save(os.path.join(trab, 'fundos', nome), quality=88)
        feitos[valor] = c['fundoArq'] = f'fundos/{nome}'
        if item and 'BY' in str(item.get('licenca', '')).upper():
            creditos.append(f"Foto de fundo: {item['autor']} ({item['licenca']}, {item['fonte']})")
    for cr in dict.fromkeys(creditos):
        avisos.append(f'crédito obrigatório na legenda do post -> {cr}')


def texto_ok(onde, s, maximo):
    s = str(s)
    if len(s.replace('*', '')) > maximo:
        erros.append(f'{onde}: texto longo demais ({len(s)} letras, máximo {maximo}): "{s}"')
    for p in PROIBIDO:
        if re.search(p, s, re.I):
            erros.append(f'{onde}: o padrão de agência não deixa isso aparecer no vídeo (preço, robô, telefone ou e-mail): "{s}"')


def conferir(r):
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]{1,40}', str(r.get('id', ''))):
        erros.append('id: use só letras minúsculas, números e hífen (ex.: "ponte-01")')
    cenas = r.get('cenas')
    if not isinstance(cenas, list) or not 2 <= len(cenas) <= 14:
        erros.append('cenas: precisa de 2 a 14 cenas'); return
    poses = r.get('poses', {})
    total = 0
    for i, c in enumerate(cenas, 1):
        d = c.get('duracao')
        if not isinstance(d, (int, float)) or not 2.5 <= d <= 15:
            erros.append(f'cena {i}: duracao entre 2,5 e 15 segundos')
        else:
            total += d
        if i == 1 and isinstance(d, (int, float)) and d < 6:
            erros.append('cena 1: precisa de pelo menos 6 s (é quando o traço do Zé se desenha e vira a moldura)')
        if c.get('pose') and c['pose'] not in poses:
            erros.append(f'cena {i}: pose "{c["pose"]}" não está na lista "poses"')
        for k, mx in (('subtitulo', 52), ('legenda', 70)):
            if c.get(k): texto_ok(f'cena {i} {k}', c[k], mx)
        if c.get('titulo'):
            if not isinstance(c['titulo'], list) or len(c['titulo']) > 2:
                erros.append(f'cena {i} titulo: lista com 1 ou 2 linhas')
            else:
                for ln in c['titulo']: texto_ok(f'cena {i} titulo', ln, 16)
        gr = c.get('grafico')
        if gr:
            if gr.get('tipo') not in TIPOS_GRAF:
                erros.append(f'cena {i} grafico: tipo deve ser um destes: {", ".join(sorted(TIPOS_GRAF))}')
            for item in gr.get('nos', []) + gr.get('itens', []) + gr.get('linhas', []):
                for parte in (item if isinstance(item, list) else [item]): texto_ok(f'cena {i} grafico', parte, 22)
            for k in ('valor', 'rotulo', 'ida', 'volta'):
                if gr.get(k): texto_ok(f'cena {i} grafico {k}', gr[k], 40 if k == 'rotulo' else 14)
    if total > 90:
        erros.append(f'duração total {total:.1f} s: o máximo é 90 s')
    if not any(c.get('cta') for c in cenas):
        avisos.append('nenhuma cena com "cta": true; o vídeo termina sem a chamada do WhatsApp')


def main():
    if len(sys.argv) != 3:
        print(__doc__); sys.exit(1)
    arq, trab = sys.argv[1], sys.argv[2]
    os.makedirs(trab, exist_ok=True)
    try:
        r = json.load(open(arq, encoding='utf-8'))
    except Exception as e:
        erros.append(f'o roteiro não é um JSON válido: {e}'); r = {}
    if r: conferir(r)
    if not erros:
        poses = dict(r.get('poses', {}))
        if not poses: poses = {'padrao': ''}
        for nome, origem in poses.items():
            preparar_pose(nome, origem, os.path.join(trab, 'poses', nome))
        t = 0.0
        primeira = next(iter(poses))
        for c in r['cenas']:
            c['t0'] = round(t, 3); t += float(c['duracao']); c['t1'] = round(t, 3)
            c.setdefault('pose', primeira)
        r['duracaoTotal'] = round(t, 3)
        preparar_fundos(r, trab)
        if r.get('narracao'):
            dados = juntar_b64(os.path.join(RAIZ, r['narracao']))
            if dados: open(os.path.join(trab, 'narracao.mp3'), 'wb').write(dados); r['temNarracao'] = True
            else: avisos.append(f'narração {r["narracao"]} não encontrada; o vídeo sai só com a trilha')
        json.dump(r, open(os.path.join(trab, 'roteiro.json'), 'w', encoding='utf-8'), ensure_ascii=False)
        subprocess.run([sys.executable, os.path.join(RAIZ, 'estudio', 'trilha.py'), os.path.join(trab, 'roteiro.json'), os.path.join(trab, 'trilha.wav')], check=True)
    open(os.path.join(trab, 'erros.txt'), 'w', encoding='utf-8').write('\n'.join(erros))
    open(os.path.join(trab, 'avisos.txt'), 'w', encoding='utf-8').write('\n'.join(avisos))
    for e in erros: print('ERRO', e)
    for a in avisos: print('aviso', a)
    sys.exit(2 if erros else 0)


if __name__ == '__main__':
    main()
