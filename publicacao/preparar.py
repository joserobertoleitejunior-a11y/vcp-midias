#!/usr/bin/env python3
"""Publicação automática do @vibecodingprocess: confere e prepara os vídeos da Muse.

A Muse entrega cada vídeo pronto em muse/publicar/<id>/ (veja muse/publicar/LEIA-ME.md).
Este script (roda no GitHub Actions):
  1. junta as partes base64 e confere o SHA-256;
  2. confere o vídeo (em pé 9:16, 3 a 90 s) e deixa no formato do Instagram (1080x1920, H.264);
  3. confere e completa a legenda (sem preços, sem robô, só o WhatsApp oficial, marca @ze.sk8);
  4. tira 8 quadros de prévia (quadros.jpg);
  5. marca a data de publicação na agenda (um vídeo por dia, às 10h07 de Brasília).

Saída por vídeo: muse/publicar/<id>/estado.json (pronto ou erro, com os motivos) e
muse/publicar/agenda.json (fila com data e endereço do vídeo). A tarefa diária do Claude lê a
agenda e agenda no Metricool. Uso:
  python3 publicacao/preparar.py preparar        -> prepara o que mudou; lista em saida/prontos.txt
  python3 publicacao/preparar.py falhou <id> <motivo>
"""
import base64
import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / 'muse' / 'publicar'
AGENDA = PASTA / 'agenda.json'
SAIDA = RAIZ / 'saida'
REPO = os.environ.get('GITHUB_REPOSITORY', 'joserobertoleitejunior-a11y/vcp-midias')
FUSO = dt.timezone(dt.timedelta(hours=-3))  # Brasília (sem horário de verão)
HORA = (10, 7)  # melhor horário do público no Metricool: 10h
ZAP = '(15) 99668-8070'

PROIBIDO = [
    (r'R\$\s*\d', 'tem preço (R$): preço não aparece nos posts'),
    (r'\b149[,.]90\b|\b15[,.]49\b', 'tem preço: preço não aparece nos posts'),
    (r'\brob[ôo]s?\b', 'fala do robô: o robô vendedor não aparece nos posts'),
    (r'[\w.+-]+@[\w-]+\.[\w.]+', 'tem e-mail: só o WhatsApp oficial aparece'),
]


def ler_json(p, padrao=None):
    try:
        return json.loads(Path(p).read_text(encoding='utf-8'))
    except Exception:
        return padrao


def gravar_json(p, dados):
    Path(p).write_text(json.dumps(dados, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def limpar_id(texto):
    return re.sub(r'[^a-z0-9-]', '', texto.lower())[:60] or 'sem-id'


def rodar(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def juntar_video(d, erros):
    """Devolve o caminho do MP4 original (inteiro ou montado das partes base64)."""
    inteiro = d / 'video.mp4'
    partes = sorted(d.glob('video.mp4.b64.*'), key=lambda p: p.name)
    if not inteiro.exists() and partes:
        try:
            texto = ''.join(p.read_text(encoding='utf-8').strip() for p in partes)
            texto = re.sub(r'\s+', '', texto)
            if texto.startswith('data:'):
                texto = texto.split(',', 1)[1]
            inteiro.write_bytes(base64.b64decode(texto))
        except Exception as e:  # noqa: BLE001
            erros.append(f'não consegui juntar as partes base64 ({e.__class__.__name__}): confira se estão completas e em ordem')
            return None
    if not inteiro.exists():
        erros.append('não achei o vídeo: envie video.mp4 ou as partes video.mp4.b64.001, .002 ...')
        return None
    sha = d / 'video.mp4.sha256'
    if sha.exists():
        esperado = sha.read_text(encoding='utf-8').split()[0].strip().lower() if sha.read_text(encoding='utf-8').strip() else ''
        real = hashlib.sha256(inteiro.read_bytes()).hexdigest()
        if esperado and esperado != real:
            erros.append('o SHA-256 não confere: alguma parte veio cortada; envie as partes de novo')
            return None
    return inteiro


def conferir_video(origem, destino, erros):
    p = rodar(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
               'stream=width,height:format=duration', '-of', 'json', str(origem)])
    info = json.loads(p.stdout or '{}') if p.returncode == 0 else {}
    fluxos = info.get('streams') or []
    if not fluxos:
        erros.append('o arquivo não abre como vídeo')
        return None
    w, h = fluxos[0].get('width') or 0, fluxos[0].get('height') or 0
    dur = float((info.get('format') or {}).get('duration') or 0)
    if not w or not h or h / w < 1.6 or h / w > 1.9:
        erros.append(f'o vídeo precisa estar em pé (9:16); veio {w}x{h}')
    if dur < 3 or dur > 90:
        erros.append(f'o vídeo precisa ter de 3 a 90 segundos; veio {dur:.1f} s')
    if erros:
        return None
    filtro = 'scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=black,fps=30,format=yuv420p'
    r = rodar(['ffmpeg', '-v', 'error', '-y', '-i', str(origem), '-vf', filtro, '-c:v', 'libx264', '-preset', 'medium',
               '-crf', '20', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart', str(destino)])
    if r.returncode != 0:
        erros.append('não consegui converter o vídeo para o formato do Instagram')
        return None
    if destino.stat().st_size > 95 * 1024 * 1024:
        erros.append('o vídeo ficou maior que 95 MB depois de convertido')
        return None
    return dur


def quadros(video, dur, saida):
    tmp = SAIDA / 'quadros'
    tmp.mkdir(parents=True, exist_ok=True)
    for k in range(8):
        rodar(['ffmpeg', '-v', 'error', '-y', '-ss', f'{dur * (k + 0.5) / 8:.2f}', '-i', str(video), '-frames:v', '1',
               '-vf', 'scale=180:320', str(tmp / f'q{k}.jpg')])
    rodar(['ffmpeg', '-v', 'error', '-y', '-i', str(tmp / 'q%d.jpg'), '-filter_complex',
           'tile=8x1:padding=4:color=0x222222', '-frames:v', '1', '-q:v', '5', str(saida)])


def montar_legenda(post, roteiro, erros):
    texto = (post.get('legenda') or (roteiro or {}).get('post') or '').strip()
    if not texto:
        erros.append('falta a legenda: escreva "legenda" no post.json ou indique o "roteiro" do banco')
        return ''
    # o vídeo agora é da Muse: corrige o crédito antigo dos roteiros do banco
    texto = texto.replace('roteiro e estúdio do Claude, direção de arte da Muse', 'roteiro do Claude, vídeo da Muse')
    for padrao, motivo in PROIBIDO:
        if re.search(padrao, texto, flags=re.IGNORECASE):
            erros.append(f'legenda {motivo}')
    for tel in re.findall(r'\(?\d{2}\)?\s?9?\d{4}-?\d{4}', texto):
        if re.sub(r'\D', '', tel)[-8:] != '96688070':
            erros.append(f'legenda tem outro telefone ({tel}): só o WhatsApp {ZAP}')
    if '@ze.sk8' not in texto:
        texto += '\n\nDireção: @ze.sk8'
    if '99668-8070' not in texto:
        texto += f'\nWhatsApp: {ZAP}'
    if len(texto) > 2200:
        erros.append(f'legenda passou de 2.200 letras ({len(texto)})')
    if len(re.findall(r'#\w', texto)) > 30:
        erros.append('legenda tem mais de 30 hashtags')
    return texto


def proxima_data(agenda, limite=None):
    hoje = dt.datetime.now(FUSO).date()
    usadas = {i['data'][:10] for i in agenda.get('itens', []) if i.get('data')}
    dia = hoje + dt.timedelta(days=1)
    while dia.isoformat() in usadas:
        dia += dt.timedelta(days=1)
    if limite and dia.isoformat() > limite:
        # passa na frente de quem não tem prazo: procura o primeiro dia livre antes do prazo
        return None
    return dt.datetime(dia.year, dia.month, dia.day, *HORA, tzinfo=FUSO).isoformat()


def preparar_um(d, agenda):
    post = ler_json(d / 'post.json')
    erros = []
    if not isinstance(post, dict):
        return None, ['post.json não existe ou não é um JSON válido']
    ident = limpar_id(post.get('id') or d.name)
    roteiro = None
    if post.get('roteiro'):
        roteiro = ler_json(RAIZ / post['roteiro'])
        if roteiro is None:
            erros.append(f'não achei o roteiro {post["roteiro"]}')
    serie = post.get('serie') or (roteiro or {}).get('serie') or ''
    if serie == 'skate' and post.get('conferido') is not True:
        erros.append('vídeo de skate: confira os fatos e o crédito do vídeo original e marque "conferido": true')
    legenda = montar_legenda(post, roteiro, erros)
    origem = juntar_video(d, erros)
    SAIDA.mkdir(exist_ok=True)
    final = SAIDA / f'{ident}.mp4'
    dur = conferir_video(origem, final, erros) if origem and not erros else None
    if erros:
        return ident, erros
    quadros(final, dur, d / 'quadros.jpg')
    item = next((i for i in agenda['itens'] if i['id'] == ident), None)
    data = item['data'] if item and item.get('data') else proxima_data(agenda, post.get('publicar_ate'))
    if data is None:
        return ident, [f'não cabe antes do prazo {post.get("publicar_ate")}: a agenda já está cheia até lá']
    tag = f'pub-{ident}'
    estado = {
        'id': ident, 'estado': 'pronto', 'serie': serie, 'data': data,
        'video': f'https://github.com/{REPO}/releases/download/{tag}/{ident}.mp4',
        'duracao': round(dur, 1), 'legenda': legenda, 'tipo': post.get('tipo', 'REEL'),
        'capa_segundos': post.get('capa_segundos'), 'quadros': f'muse/publicar/{d.name}/quadros.jpg',
        'preparado_em': dt.datetime.now(FUSO).isoformat(timespec='minutes'),
    }
    novo = {k: estado[k] for k in ('id', 'data', 'video', 'legenda', 'tipo', 'capa_segundos', 'serie', 'quadros')}
    agenda['itens'] = [i for i in agenda['itens'] if i['id'] != ident] + [novo]
    agenda['itens'].sort(key=lambda i: i['data'])
    gravar_json(d / 'estado.json', estado)
    return ident, []


def tem_video(d):
    return (d / 'video.mp4').exists() or any(d.glob('video.mp4.b64.*'))


def pastas_para_preparar():
    """Vídeo novo entregue, ou pasta ainda sem estado pronto."""
    for d in sorted(p for p in PASTA.iterdir() if p.is_dir()):
        if not (d / 'post.json').exists():
            continue
        est = ler_json(d / 'estado.json', {}) or {}
        if tem_video(d) or est.get('estado') != 'pronto':
            yield d


def atualizar_legenda(d, agenda):
    """Vídeo já pronto e sem vídeo novo: só a legenda pode ter mudado no post.json."""
    est = ler_json(d / 'estado.json', {}) or {}
    post = ler_json(d / 'post.json') or {}
    roteiro = ler_json(RAIZ / post['roteiro']) if post.get('roteiro') else None
    erros = []
    legenda = montar_legenda(post, roteiro, erros)
    if erros or not legenda or legenda == est.get('legenda'):
        if erros:
            print(f'AVISO {d.name}: legenda nova recusada: ' + ' | '.join(erros))
        return
    est['legenda'] = legenda
    gravar_json(d / 'estado.json', est)
    for i in agenda['itens']:
        if i['id'] == est.get('id'):
            i['legenda'] = legenda
    print(f'LEGENDA {d.name}: atualizada')


def main():
    acao = sys.argv[1] if len(sys.argv) > 1 else 'preparar'
    agenda = ler_json(AGENDA, None) or {'itens': []}
    if acao == 'falhou':
        ident, motivo = sys.argv[2], ' '.join(sys.argv[3:]) or 'falha no envio do vídeo'
        agenda['itens'] = [i for i in agenda['itens'] if i['id'] != ident]
        gravar_json(AGENDA, agenda)
        for d in PASTA.iterdir():
            e = d / 'estado.json'
            if e.exists() and (ler_json(e, {}) or {}).get('id') == ident:
                gravar_json(e, {'id': ident, 'estado': 'erro', 'erros': [motivo]})
        return
    SAIDA.mkdir(exist_ok=True)
    prontos = []
    for d in sorted(p for p in PASTA.iterdir() if p.is_dir()):
        est = ler_json(d / 'estado.json', {}) or {}
        if (d / 'post.json').exists() and est.get('estado') == 'pronto' and not tem_video(d):
            atualizar_legenda(d, agenda)
    for d in pastas_para_preparar():
        ident, erros = preparar_um(d, agenda)
        if erros:
            gravar_json(d / 'estado.json', {'id': ident, 'estado': 'erro', 'erros': erros,
                                            'conferido_em': dt.datetime.now(FUSO).isoformat(timespec='minutes')})
            print(f'ERRO {d.name}: ' + ' | '.join(erros))
        else:
            prontos.append(f'{ident}\t{d.relative_to(RAIZ)}')
            print(f'PRONTO {d.name} -> {ident}')
    gravar_json(AGENDA, agenda)
    (SAIDA / 'prontos.txt').write_text(''.join(p + '\n' for p in prontos), encoding='utf-8')


if __name__ == '__main__':
    main()
