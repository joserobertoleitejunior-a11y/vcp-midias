#!/usr/bin/env python3
"""Fundos do estúdio: baixa FOTOS REAIS de licença livre e trata no padrão da marca.

Roda no robô do GitHub (lá a internet é livre). Uso:
    python3 estudio/fundos/buscar.py

De onde vêm as fotos (nada gerado por computador):
  1. muse/fundos/pedidos.json -> "fotos": links que a Muse escolheu no navegador dela
     (Unsplash, Pexels ou Wikimedia), com autor e licença.
  2. estudio/fundos/temas.json -> buscas automáticas no Openverse e no Wikimedia Commons,
     só licenças que permitem uso comercial e edição: CC0, domínio público e CC BY.

Tratamento (poucas cores): recorte 9:16 no ponto com mais detalhe, preto e branco,
duotom escuro -> creme dourado da marca, brilho limitado (o texto precisa aparecer),
vinheta e um grão leve. Sai em estudio/fundos/img/<id>.jpg (1080x1920).

Também escreve catalogo.json (o que o motor lê), CREDITOS.md e previa.jpg (folha de contato).
Para tirar uma foto ruim: coloque o id em "bloqueados" no pedidos.json; o robô apaga e busca outra.
"""
import hashlib, io, json, os, re, sys, time, urllib.parse, urllib.request
from datetime import datetime, timezone

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
IMG = os.path.join(AQUI, 'img')
CATALOGO = os.path.join(AQUI, 'catalogo.json')
TEMAS = os.path.join(AQUI, 'temas.json')
PEDIDOS = os.path.join(RAIZ, 'muse', 'fundos', 'pedidos.json')
W, H = 1080, 1920
UA = 'EstudioFundos/1.0 (fundos de video; cliente generico)'
SOMBRA = np.array([15, 14, 12], dtype=np.float32)
LUZ = np.array([252, 234, 180], dtype=np.float32)
# prazo de cada rodada: o robô para sozinho antes do limite da Action, grava o que já tem e a próxima rodada continua
PRAZO = time.time() + 60 * float(os.environ.get('FUNDOS_MINUTOS', '18'))
LICENCAS_OK = ('cc0', 'pdm', 'by')  # sem NC (não comercial), sem ND (não pode editar), sem SA (obrigaria a mesma licença no vídeo)


def log(*a):
    print('[fundos]', *a, flush=True)


def ler_json(caminho, padrao):
    try:
        with open(caminho, encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return padrao


def gravar_json(caminho, dados):
    with open(caminho, 'w', encoding='utf-8') as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)
        f.write('\n')


def no_prazo():
    return time.time() < PRAZO


def menor(url):
    """Pede uma versão de ~2000-2560 px em vez do original gigante (Wikimedia e Flickr), para baixar rápido."""
    m = re.match(r'^(https://upload\.wikimedia\.org/wikipedia/commons)/([0-9a-f])/([0-9a-f]{2})/([^/]+\.(?:jpe?g|png))$', url, re.I)
    if m:
        return f'{m.group(1)}/thumb/{m.group(2)}/{m.group(3)}/{m.group(4)}/2560px-{m.group(4)}'
    m = re.match(r'^(https://(?:live|farm\d+)\.staticflickr\.com/.+/\d+_[0-9a-f]+)(?:_[a-z0-9]+)?\.jpg$', url, re.I)
    if m:
        return f'{m.group(1)}_k.jpg'
    return url


def baixar(url, tentativas=2, limite=25_000_000):
    ultimo = None
    for i in range(tentativas):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': '*/*'})
            with urllib.request.urlopen(req, timeout=25) as r:
                dados = r.read(limite + 1)
                if len(dados) > limite:
                    raise ValueError('arquivo grande demais')
                return dados
        except Exception as e:  # noqa: BLE001
            ultimo = e
            time.sleep(2 + 3 * i)
    raise RuntimeError(f'não baixou {url}: {ultimo}')


def json_url(url):
    return json.loads(baixar(url).decode('utf-8'))


# ---------------------------------------------------------------- buscas
def buscar_openverse(q, n):
    p = urllib.parse.urlencode({'q': q, 'license': ','.join(LICENCAS_OK), 'category': 'photograph',
                                'size': 'large', 'page_size': 20, 'mature': 'false'})
    try:
        dados = json_url(f'https://api.openverse.org/v1/images/?{p}')
    except Exception as e:  # noqa: BLE001
        log('openverse falhou:', q, e)
        return []
    saida = []
    for r in dados.get('results', []):
        lic = (r.get('license') or '').lower()
        if lic not in LICENCAS_OK or not r.get('url'):
            continue
        if (r.get('width') or 0) and (r.get('width') or 0) < 900 and (r.get('height') or 0) < 1400:
            continue
        saida.append({
            'origem_url': r['url'], 'pagina': r.get('foreign_landing_url') or r['url'],
            'titulo': (r.get('title') or '').strip()[:120], 'autor': (r.get('creator') or 'desconhecido').strip()[:80],
            'autor_url': r.get('creator_url') or '', 'licenca': lic_nome(lic, r.get('license_version')),
            'licenca_url': r.get('license_url') or '', 'fonte': f"Openverse / {r.get('source') or r.get('provider') or '?'}",
            'chave': f"ov-{r.get('id')}",
        })
    return saida[: n * 3]


def lic_nome(lic, versao):
    return {'cc0': 'CC0 1.0', 'pdm': 'Domínio público'}.get(lic, f'CC BY {versao or ""}'.strip())


def buscar_commons(q, n):
    p = urllib.parse.urlencode({'action': 'query', 'format': 'json', 'generator': 'search',
                                'gsrsearch': f'{q} filetype:bitmap', 'gsrnamespace': 6, 'gsrlimit': 30,
                                'prop': 'imageinfo', 'iiprop': 'url|size|extmetadata|mime', 'iiurlwidth': 1600})
    try:
        dados = json_url(f'https://commons.wikimedia.org/w/api.php?{p}')
    except Exception as e:  # noqa: BLE001
        log('commons falhou:', q, e)
        return []
    saida = []
    for pg in (dados.get('query', {}).get('pages', {}) or {}).values():
        ii = (pg.get('imageinfo') or [{}])[0]
        if ii.get('mime') not in ('image/jpeg', 'image/png'):
            continue
        meta = ii.get('extmetadata') or {}
        lic_txt = re.sub(r'<[^>]+>', '', (meta.get('LicenseShortName') or {}).get('value', '')).strip()
        l = lic_txt.lower()
        if 'sa' in l.replace('usa', '') or 'nc' in l.split() or 'nd' in l.split():
            continue
        if not (l.startswith('cc0') or 'public domain' in l or l.startswith('pd') or re.match(r'^cc by \d', l)):
            continue
        if (ii.get('width') or 0) < 900 and (ii.get('height') or 0) < 1400:
            continue
        autor = re.sub(r'<[^>]+>', '', (meta.get('Artist') or {}).get('value', 'desconhecido')).strip()[:80]
        saida.append({
            'origem_url': ii.get('thumburl') or ii.get('url'), 'pagina': ii.get('descriptionurl') or '',
            'titulo': pg.get('title', '').replace('File:', '')[:120], 'autor': autor or 'desconhecido', 'autor_url': '',
            'licenca': lic_txt, 'licenca_url': (meta.get('LicenseUrl') or {}).get('value', ''),
            'fonte': 'Wikimedia Commons', 'chave': f"wc-{pg.get('pageid')}",
        })
    return saida[: n * 3]


# ---------------------------------------------------------------- tratamento
def recorte_916(img):
    """Recorta 9:16 no trecho com mais detalhe (bordas), com leve preferência pelo centro."""
    w, h = img.size
    alvo = W / H
    cinza = np.asarray(img.convert('L').resize((max(1, w // 8), max(1, h // 8))), dtype=np.float32)
    gx = np.abs(np.diff(cinza, axis=1))[:-1, :]
    gy = np.abs(np.diff(cinza, axis=0))[:, :-1]
    energia = gx + gy
    if w / h > alvo:  # larga: escolhe a faixa horizontal
        cw = int(round(h * alvo))
        col = energia.sum(axis=0)
        jan = max(1, cw // 8)
        soma = np.convolve(col, np.ones(jan), 'valid') if len(col) >= jan else np.array([col.sum()])
        centro = (len(soma) - 1) / 2
        peso = 1 - 0.25 * (np.abs(np.arange(len(soma)) - centro) / max(1, centro))
        x = int(np.argmax(soma * peso)) * 8
        x = min(max(0, x), w - cw)
        return img.crop((x, 0, x + cw, h))
    ch = int(round(w / alvo))
    lin = energia.sum(axis=1)
    jan = max(1, ch // 8)
    soma = np.convolve(lin, np.ones(jan), 'valid') if len(lin) >= jan else np.array([lin.sum()])
    centro = (len(soma) - 1) / 2
    peso = 1 - 0.3 * (np.abs(np.arange(len(soma)) - centro) / max(1, centro))
    y = int(np.argmax(soma * peso)) * 8
    y = min(max(0, y), h - ch)
    return img.crop((0, y, w, y + ch))


def tratar(dados, semente):
    img = Image.open(io.BytesIO(dados))
    img = ImageOps.exif_transpose(img).convert('RGB')
    if min(img.size) < 600:
        raise ValueError(f'foto pequena demais {img.size}')
    img = recorte_916(img)
    if img.size[0] < W / 1.8:
        raise ValueError(f'recorte pequeno demais {img.size}')
    img = img.resize((W, H), Image.LANCZOS)
    L = np.asarray(img.convert('L'), dtype=np.float32) / 255.0
    lo, hi = np.percentile(L, 1.5), np.percentile(L, 98.5)
    L = np.clip((L - lo) / max(1e-3, hi - lo), 0, 1)
    L = L * L * (3 - 2 * L)            # contraste suave (curva em S)
    L = 0.05 + 0.43 * np.power(L, 1.1)  # brilho limitado: o fundo nunca briga com o texto
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.46) / (H * 0.6)) ** 2)
    L *= np.clip(1.08 - 0.55 * d ** 1.6, 0.35, 1.0)  # vinheta
    rgb = SOMBRA + (LUZ - SOMBRA) * L[..., None]
    rng = np.random.default_rng(semente)
    rgb += rng.normal(0, 2.6, (H, W, 1)).astype(np.float32)  # grão leve, sem cor
    out = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8))
    buf = io.BytesIO()
    out.save(buf, 'JPEG', quality=80, optimize=True, progressive=True)
    return buf.getvalue()


# ---------------------------------------------------------------- principal
def slug(t):
    t = t.lower()
    for a, b in (('áàâã', 'a'), ('éê', 'e'), ('í', 'i'), ('óôõ', 'o'), ('ú', 'u'), ('ç', 'c')):
        for c in a:
            t = t.replace(c, b)
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')[:24]


def previa(cat):
    itens = [f for f in cat if os.path.exists(os.path.join(AQUI, f['arquivo']))]
    if not itens:
        return
    cols, tw, th = 8, 180, 320
    linhas = (len(itens) + cols - 1) // cols
    folha = Image.new('RGB', (cols * tw, linhas * (th + 26)), (10, 10, 10))
    dr = ImageDraw.Draw(folha)
    try:
        fonte = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
    except OSError:
        fonte = ImageFont.load_default()
    for i, f in enumerate(itens):
        im = Image.open(os.path.join(AQUI, f['arquivo'])).resize((tw, th))
        x, y = (i % cols) * tw, (i // cols) * (th + 26)
        folha.paste(im, (x, y))
        dr.text((x + 6, y + th + 5), f['id'], fill=(243, 210, 124), font=fonte)
    folha.save(os.path.join(AQUI, 'previa.jpg'), 'JPEG', quality=78)


def creditos(cat):
    linhas = ['# Créditos dos fundos', '',
              'Fotos reais, de licença livre, tratadas em duotom pela Vibe Coding Process (recorte, preto e branco, cor, vinheta e grão).',
              'Licenças aceitas: CC0, domínio público, CC BY, Unsplash e Pexels. Quando a licença for CC BY, cite o autor na legenda do post.', '',
              '| id | tema | autor | licença | fonte |', '|---|---|---|---|---|']
    for f in cat:
        autor = f['autor'].replace('|', '/')
        linhas.append(f"| `{f['id']}` | {f['tema']} | {autor} | {f['licenca']} | [{f['fonte']}]({f['pagina']}) |")
    with open(os.path.join(AQUI, 'CREDITOS.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(linhas) + '\n')


def main():
    os.makedirs(IMG, exist_ok=True)
    temas = ler_json(TEMAS, {'temas': []})['temas']
    pedidos = ler_json(PEDIDOS, {})
    bloqueados = set(pedidos.get('bloqueados', []))
    cat = ler_json(CATALOGO, {'fundos': []})['fundos']

    # remove os bloqueados (id do fundo ou chave da origem)
    antes = len(cat)
    for f in [f for f in cat if f['id'] in bloqueados or f.get('chave') in bloqueados]:
        try:
            os.remove(os.path.join(AQUI, f['arquivo']))
        except FileNotFoundError:
            pass
    cat = [f for f in cat if f['id'] not in bloqueados and f.get('chave') not in bloqueados]
    if len(cat) != antes:
        log('removidos', antes - len(cat))
    chaves = {f.get('chave') for f in cat} | bloqueados
    ids = {f['id'] for f in cat}
    agora = datetime.now(timezone.utc).strftime('%Y-%m-%d')
    novos, falhas = 0, 0

    def salvar():
        cat.sort(key=lambda f: f['id'])
        gravar_json(CATALOGO, {'atualizado_em': agora, 'total': len(cat), 'fundos': cat})

    def guardar(cand, tema):
        nonlocal novos
        base = slug(tema)
        n = 1
        while f'{base}-{n:02d}' in ids:
            n += 1
        fid = f'{base}-{n:02d}'
        try:
            dados = baixar(menor(cand['origem_url']), tentativas=1)
        except Exception:  # noqa: BLE001  (a versão menor nem sempre existe: tenta o original)
            dados = baixar(cand['origem_url'])
        jpg = tratar(dados, int(hashlib.md5(cand['chave'].encode()).hexdigest()[:8], 16))
        with open(os.path.join(IMG, f'{fid}.jpg'), 'wb') as fh:
            fh.write(jpg)
        item = {'id': fid, 'tema': tema, 'arquivo': f'img/{fid}.jpg', **cand, 'baixado_em': agora}
        cat.append(item)
        ids.add(fid)
        chaves.add(cand['chave'])
        novos += 1
        salvar()
        log('ok', fid, '<-', cand['fonte'], '|', cand['autor'], '|', cand['licenca'])

    # 1) escolhas da Muse
    for p in pedidos.get('fotos', []):
        url = (p.get('url') or '').strip()
        if not url.startswith('https://'):
            continue
        chave = 'muse-' + hashlib.md5(url.encode()).hexdigest()[:12]
        if chave in chaves:
            continue
        cand = {'origem_url': url, 'pagina': p.get('pagina') or url, 'titulo': (p.get('titulo') or '')[:120],
                'autor': (p.get('autor') or 'desconhecido')[:80], 'autor_url': p.get('autor_url') or '',
                'licenca': p.get('licenca') or 'informada pela Muse', 'licenca_url': p.get('licenca_url') or '',
                'fonte': p.get('fonte') or 'escolha da Muse', 'chave': chave}
        try:
            guardar(cand, p.get('tema') or 'muse')
        except Exception as e:  # noqa: BLE001
            falhas += 1
            log('falhou (Muse):', url, e)

    # 2) buscas automáticas por tema, até completar a quantidade de cada um
    for t in temas:
        if not no_prazo():
            break
        tema, quer = t['tema'], int(t.get('quantidade', 3))
        tem = sum(1 for f in cat if f['tema'] == tema)
        if tem >= quer:
            continue
        cands = []
        for q in t['buscas']:
            cands += buscar_openverse(q, quer)
            time.sleep(1.2)
        if len(cands) < quer * 2:
            for q in t['buscas']:
                cands += buscar_commons(q, quer)
                time.sleep(1.5)
        vistos = set()
        for cand in cands:
            if tem >= quer or not no_prazo():
                break
            if cand['chave'] in chaves or cand['origem_url'] in vistos:
                continue
            vistos.add(cand['origem_url'])
            try:
                guardar(cand, tema)
                tem += 1
            except Exception as e:  # noqa: BLE001
                falhas += 1
                log('falhou:', cand['origem_url'][:90], e)
            time.sleep(0.8)
        if tem < quer:
            log(f'tema "{tema}": só {tem} de {quer}')

    salvar()
    creditos(cat)
    previa(cat)
    faltam = sum(max(0, int(t.get('quantidade', 3)) - sum(1 for f in cat if f['tema'] == t['tema'])) for t in temas)
    log(f'pronto: {len(cat)} fundos no catálogo ({novos} novos, {falhas} falhas, faltam {faltam})')
    if faltam and not no_prazo():
        log('CONTINUAR: o prazo da rodada acabou; a próxima rodada continua de onde parou')


if __name__ == '__main__':
    sys.exit(main())
