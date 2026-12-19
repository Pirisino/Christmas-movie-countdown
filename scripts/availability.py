#!/usr/bin/env python3
"""Disponibilità streaming dei titoli di xmas-list.json, dai dati di TMDB (fonte JustWatch).

Comandi:
  python scripts/availability.py update            aggiorna availability.json
  python scripts/availability.py match [--write]   cerca l'ID TMDB dei titoli che non ce l'hanno
  python scripts/availability.py providers         elenca le piattaforme del paese configurato

Il token TMDB (l'API Read Access Token; va bene anche la API key v3) si legge dalla variabile
d'ambiente TMDB_TOKEN. In locale, se la variabile manca, si legge dal file .env nella cartella
del progetto, con una riga TMDB_TOKEN=...: il file è escluso da git e non va mai nel repository.

Usa solo la libreria standard di Python 3.
"""
import argparse
import json
import os
import re
import sys
import time
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent.parent
LIST_FILE = ROOT / 'xmas-list.json'
CONFIG_FILE = ROOT / 'scripts' / 'availability-config.json'
OUT_FILE = ROOT / 'availability.json'
ENV_FILE = ROOT / '.env'
API = 'https://api.themoviedb.org/3'
WORKERS = 4  # richieste in parallelo: TMDB tollera circa 40 richieste al secondo

# Tipi di disponibilità, nell'ordine in cui li mostra l'app. "ads" di TMDB (gratis con pubblicità) confluisce in "free".
TYPES = ['flatrate', 'free', 'rent', 'buy']
TMDB_TYPES = {'flatrate': 'flatrate', 'free': 'free', 'ads': 'free', 'rent': 'rent', 'buy': 'buy'}
LABELS = {'flatrate': 'abbonamento', 'free': 'gratis', 'rent': 'noleggio', 'buy': 'acquisto'}


class TokenError(Exception):
    pass


# ---- File ----

def read_json(path):
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except FileNotFoundError:
        return None


def write_text(path, text):
    # Sempre UTF-8 con fine riga LF, come gli altri file del progetto, anche su Windows.
    path.write_text(text, encoding='utf-8', newline='\n')


def load_config():
    cfg = read_json(CONFIG_FILE)
    if not cfg:
        sys.exit(f'Configurazione mancante: {CONFIG_FILE}')
    cfg.setdefault('language', 'it-IT')
    cfg.setdefault('others', 'hide')
    bad = [t for t in cfg.get('types', []) if t not in TYPES]
    if bad:
        sys.exit(f'Tipi sconosciuti in "types": {", ".join(bad)}. Valori possibili: {", ".join(TYPES)}.')
    return cfg


def read_token():
    token = os.environ.get('TMDB_TOKEN', '').strip()
    if not token and ENV_FILE.exists():
        raw = ENV_FILE.read_bytes()
        # Accetta anche un .env salvato in UTF-16 (il default di alcuni editor e di PowerShell 5).
        text = raw.decode('utf-16') if raw[:2] in (b'\xff\xfe', b'\xfe\xff') else raw.decode('utf-8-sig')
        for line in text.splitlines():
            key, sep, value = line.partition('=')
            key = key.strip()
            if key.startswith('export '):
                key = key[7:].strip()
            if sep and key == 'TMDB_TOKEN':
                token = value.strip().strip('"\'')
    if not token:
        raise TokenError('Manca il token TMDB: imposta la variabile TMDB_TOKEN oppure crea il file .env '
                         'nella cartella del progetto con la riga TMDB_TOKEN=... (vedi README).')
    return token


# ---- TMDB ----

class Tmdb:
    def __init__(self, token, language):
        self.token = token
        self.v3 = re.fullmatch(r'[0-9a-f]{32}', token) is not None  # API key v3 invece del Read Access Token
        self.language = language

    def get(self, path, **params):
        params = {k: v for k, v in params.items() if v not in (None, '')}
        headers = {'Accept': 'application/json', 'User-Agent': 'availability-script/1.0'}
        if self.v3:
            params['api_key'] = self.token
        else:
            headers['Authorization'] = 'Bearer ' + self.token
        url = API + path + ('?' + urlencode(params) if params else '')
        for attempt in range(5):
            wait = None
            try:
                with urlopen(Request(url, headers=headers), timeout=20) as res:
                    return json.load(res)
            except HTTPError as e:
                if e.code == 401:
                    raise TokenError('TMDB ha rifiutato il token (errore 401): controlla TMDB_TOKEN.')
                if e.code == 404:
                    raise LookupError(f'{path}: non trovato su TMDB')
                if e.code != 429 and e.code < 500:
                    raise RuntimeError(f'{path}: errore HTTP {e.code}')
                wait = e.headers.get('Retry-After')
            except (URLError, TimeoutError, ConnectionError):
                pass
            try:
                delay = min(float(wait), 10.0)
            except (TypeError, ValueError):
                delay = 1.5 * (attempt + 1)
            time.sleep(delay)
        raise RuntimeError(f'{path}: troppi tentativi falliti')

    def search(self, kind, query, year=None):
        if kind == 'movie':
            data = self.get('/search/movie', query=query, year=year, language=self.language, include_adult='false')
            return [candidate('movie', r, r.get('title'), r.get('original_title'), r.get('release_date'))
                    for r in data.get('results', [])]
        data = self.get('/search/tv', query=query, first_air_date_year=year, language=self.language,
                        include_adult='false')
        return [candidate('tv', r, r.get('name'), r.get('original_name'), r.get('first_air_date'))
                for r in data.get('results', [])]


def candidate(kind, r, title, original, day):
    year = int(day[:4]) if day and day[:4].isdigit() else None
    return {'ref': f'{kind}/{r["id"]}', 'title': title or '', 'original': original or '', 'year': year,
            'popularity': r.get('popularity') or 0}


def run_parallel(fn, values):
    with ThreadPoolExecutor(WORKERS) as pool:
        return list(pool.map(fn, values))


# ---- Abbinamento degli ID ----

def norm(s):
    s = unicodedata.normalize('NFKD', str(s or '')).encode('ascii', 'ignore').decode()
    s = s.lower().replace('&', ' and ')
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


def is_episode(it):
    return it['type'] == 'serie' and it.get('category') == 'Episodi natalizi'


def match_item(tmdb, it):
    """Cerca il titolo su TMDB. Restituisce l'abbinamento solo se è sicuro, più i candidati migliori."""
    episode = is_episode(it)
    if episode:
        # Gli episodi puntano alla serie: il nome è la parte del titolo prima di " - ".
        queries = [it['title'].split(' - ', 1)[0]]
        kinds = ['tv']
    else:
        queries = list(dict.fromkeys(q for q in (it.get('original'), it['title']) if q))
        if it['type'] == 'film':
            kinds = ['movie']
        elif it.get('category') == 'Speciali TV':
            kinds = ['movie', 'tv']  # su TMDB gli speciali sono quasi sempre film
        else:
            kinds = ['tv', 'movie']
    names = {norm(q) for q in queries}

    def title_ok(c):
        return norm(c['title']) in names or norm(c['original']) in names

    cands = {}
    for kind in kinds:
        for q in queries:
            found = tmdb.search(kind, q, None if episode else it['year'])
            if not found and not episode:
                found = tmdb.search(kind, q)
            for c in found:
                cands.setdefault(c['ref'], c)
        if any(title_ok(c) for c in cands.values()):
            break
    cands = list(cands.values())
    hits = [c for c in cands if title_ok(c)]

    best = None
    if episode:
        # La serie iniziata entro l'anno dell'episodio e più vicina a quell'anno (es. Doctor Who 2005, The Office USA),
        # purché sia anche la più popolare tra le omonime.
        ok = [c for c in hits if c['year'] and c['year'] <= it['year']]
        if ok:
            closest = max(ok, key=lambda c: (c['year'], c['popularity']))
            if closest is max(ok, key=lambda c: c['popularity']):
                best = closest
    else:
        ok = [c for c in hits if c['year'] and abs(c['year'] - it['year']) <= 1]
        exact = [c for c in ok if c['year'] == it['year']]
        if len(ok) == 1:
            best = ok[0]
        elif len(exact) == 1:
            best = exact[0]

    ranked = sorted(cands, key=lambda c: (c not in ok, c not in hits,
                                          abs((c['year'] or 0) - it['year']), -c['popularity']))
    return {'item': it, 'ref': best['ref'] if best else None, 'candidates': ranked[:3]}


def describe(c):
    title = c['title'] if norm(c['title']) == norm(c['original']) else f"{c['title']} / {c['original']}"
    return f"{c['ref']:<14} {title} ({c['year'] or '?'})  https://www.themoviedb.org/{c['ref']}"


def with_tmdb(it, ref):
    """Copia del titolo con il campo tmdb subito dopo year."""
    out = {}
    for k, v in it.items():
        if k == 'tmdb':
            continue
        out[k] = v
        if k == 'year':
            out['tmdb'] = ref
    out.setdefault('tmdb', ref)
    return out


def cmd_match(args):
    cfg = load_config()
    tmdb = Tmdb(read_token(), cfg['language'])
    data = read_json(LIST_FILE)
    missing = [it for it in data['items'] if not it.get('tmdb')]
    if not missing:
        print('Tutti i titoli hanno già il campo tmdb.')
        return
    print(f'Cerco su TMDB {len(missing)} titoli senza ID...\n')
    results = run_parallel(lambda it: match_item(tmdb, it), missing)
    sure = [r for r in results if r['ref']]
    check = [r for r in results if not r['ref'] and r['candidates']]
    none = [r for r in results if not r['candidates']]

    print(f'SICURI ({len(sure)})')
    for r in sure:
        it = r['item']
        c = next(c for c in r['candidates'] if c['ref'] == r['ref'])
        print(f"  {it['id']:<50} {describe(c)}")
    if check:
        print(f'\nDA VERIFICARE ({len(check)})')
        for r in check:
            it = r['item']
            print(f"  {it['id']}: {it['title']} ({it['year']})")
            for i, c in enumerate(r['candidates'], 1):
                print(f'      {i}. {describe(c)}')
    if none:
        print(f'\nNON TROVATI ({len(none)})')
        for r in none:
            print(f"  {r['item']['id']}: {r['item']['title']} ({r['item']['year']})")

    if args.write and sure:
        refs = {r['item']['id']: r['ref'] for r in sure}
        data['items'] = [with_tmdb(it, refs[it['id']]) if it['id'] in refs else it for it in data['items']]
        write_text(LIST_FILE, json.dumps(data, indent=2, ensure_ascii=False) + '\n')
        print(f'\nScritti {len(sure)} ID in xmas-list.json. Ricorda di copiare la lista anche in index.html.')
    elif sure:
        print('\nPer scrivere gli abbinamenti sicuri in xmas-list.json rilancia con --write.')


# ---- Disponibilità ----

def provider_maps(cfg):
    id2name, order = {}, {}
    for i, p in enumerate(cfg.get('providers', [])):
        order[p['name']] = i
        for pid in p['ids']:
            id2name[pid] = p['name']
    return id2name, order


def offers(country, cfg, id2name, order, unknown):
    """Offerte di un titolo in un paese: {tipo: [piattaforme]}, con i nomi e l'ordine della configurazione."""
    out = {}
    for tmdb_type, entries in country.items():
        t = TMDB_TYPES.get(tmdb_type)
        if not t or t not in cfg['types'] or not isinstance(entries, list):
            continue
        for e in entries:
            name = id2name.get(e.get('provider_id'))
            if not name:
                u = unknown.setdefault(e.get('provider_id'), {'name': e.get('provider_name'), 'titles': 0})
                u['titles'] += 1
                if cfg['others'] != 'show':
                    continue
                name = e.get('provider_name')
            names = out.setdefault(t, [])
            if name not in names:
                names.append(name)
    return {t: sorted(out[t], key=lambda n: (order.get(n, len(order)), n)) for t in TYPES if t in out}


def dump_availability(country, updated, items):
    # Un titolo per riga: nello storico di git si vede subito quale titolo è cambiato.
    rows = [f'    {json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}' for k, v in items.items()]
    body = '{\n' + ',\n'.join(rows) + '\n  }' if rows else '{}'
    return ('{\n'
            f'  "country": {json.dumps(country)},\n'
            f'  "updated": {json.dumps(updated)},\n'
            f'  "items": {body}\n'
            '}\n')


def changes_between(prev, new, items):
    lines = []
    for it in items:
        a, b = prev.get(it['id']), new.get(it['id'])
        if a == b:
            continue
        name = f"{it['title']} ({it['year']})"
        if a is None:
            lines.append(f'{name}: aggiunto' + (f' ({summary(b)})' if b else ', non disponibile'))
        elif b is None:
            lines.append(f'{name}: tolto')
        else:
            parts = []
            for t in TYPES:
                was, now = a.get(t, []), b.get(t, [])
                parts += [f'+{p} ({LABELS[t]})' for p in now if p not in was]
                parts += [f'-{p} ({LABELS[t]})' for p in was if p not in now]
            lines.append(f'{name}: ' + ', '.join(parts))
    return lines


def summary(offer):
    return '; '.join(f"{LABELS[t]}: {', '.join(offer[t])}" for t in TYPES if t in offer)


def cmd_update(args):
    cfg = load_config()
    tmdb = Tmdb(read_token(), cfg['language'])
    items = read_json(LIST_FILE)['items']
    prev = read_json(OUT_FILE) or {}
    same_country = prev.get('country') == cfg['country']
    prev_items = prev.get('items', {}) if same_country else {}

    # Titoli senza ID: si abbinano in automatico solo se l'abbinamento è sicuro.
    refs = {it['id']: it['tmdb'] for it in items if it.get('tmdb')}
    missing = [it for it in items if not it.get('tmdb')]
    auto, unmatched = [], []
    for r in run_parallel(lambda it: match_item(tmdb, it), missing):
        if r['ref']:
            refs[r['item']['id']] = r['ref']
            auto.append(r)
        else:
            unmatched.append(r['item'])

    def fetch(ref):
        try:
            return ref, tmdb.get(f'/{ref}/watch/providers'), None
        except (LookupError, RuntimeError) as e:
            return ref, None, str(e)

    fetched = run_parallel(fetch, sorted(set(refs.values())))
    results = {ref: data for ref, data, err in fetched if not err}
    errors = {ref: err for ref, data, err in fetched if err}
    if fetched and len(errors) * 2 > len(fetched):
        sys.exit(f'Troppi errori da TMDB ({len(errors)} su {len(fetched)}): availability.json non è stato toccato.')

    id2name, order = provider_maps(cfg)
    unknown, new_items = {}, {}
    for it in items:
        ref = refs.get(it['id'])
        if not ref:
            continue
        if ref in errors:  # errore su questo titolo: resta il dato precedente
            if it['id'] in prev_items:
                new_items[it['id']] = prev_items[it['id']]
            continue
        country = results[ref].get('results', {}).get(cfg['country'], {})
        new_items[it['id']] = offers(country, cfg, id2name, order, unknown)

    changed = new_items != prev_items or not same_country
    lines = changes_between(prev_items, new_items, items)
    available = sum(1 for o in new_items.values() if o)

    report = [f"Disponibilità {cfg['country']}: {len(new_items)} titoli abbinati, {available} disponibili da qualche parte."]
    report.append(f'Variazioni: {len(lines)}' if lines else 'Nessuna variazione.')
    report += [f'  - {line}' for line in lines]
    if unknown:
        report.append('Piattaforme non in configurazione' + (' (ignorate):' if cfg['others'] != 'show' else ':'))
        report += [f"  - {u['name']} (id {pid}, {u['titles']} offerte)"
                   for pid, u in sorted(unknown.items(), key=lambda x: -x[1]['titles'])]
    if auto:
        report.append('Abbinati in automatico, da fissare in xmas-list.json con "match --write":')
        report += [f"  - {r['item']['title']} ({r['item']['year']}): {r['ref']}" for r in auto]
    if unmatched:
        report.append('Senza ID TMDB (aggiungi il campo tmdb):')
        report += [f"  - {it['title']} ({it['year']})" for it in unmatched]
    if errors:
        report.append('Errori (resta il dato precedente):')
        report += [f'  - {err}' for err in errors.values()]

    if changed and not args.dry_run:
        write_text(OUT_FILE, dump_availability(cfg['country'], date.today().isoformat(), new_items))
        report.append('availability.json aggiornato.')
    elif changed:
        report.append('Prova a vuoto: availability.json non è stato scritto.')
    print('\n'.join(report))

    step_summary = os.environ.get('GITHUB_STEP_SUMMARY')
    if step_summary:
        with open(step_summary, 'a', encoding='utf-8') as f:
            f.write('### Disponibilità streaming\n\n```\n' + '\n'.join(report) + '\n```\n')
    if args.message:
        shown = lines[:60] + ([f'... e altre {len(lines) - 60} variazioni'] if len(lines) > 60 else [])
        write_text(Path(args.message), 'Aggiorna disponibilità streaming\n\n' + '\n'.join(f'- {l}' for l in shown) + '\n')


# ---- Piattaforme ----

def cmd_providers(args):
    cfg = load_config()
    tmdb = Tmdb(read_token(), cfg['language'])
    seen = {}
    for kind in ('movie', 'tv'):
        data = tmdb.get(f'/watch/providers/{kind}', watch_region=cfg['country'], language=cfg['language'])
        for p in data.get('results', []):
            prio = (p.get('display_priorities') or {}).get(cfg['country'], p.get('display_priority', 999))
            if p['provider_id'] not in seen or prio < seen[p['provider_id']][0]:
                seen[p['provider_id']] = (prio, p['provider_name'])
    id2name, _ = provider_maps(cfg)
    print(f"Piattaforme TMDB per {cfg['country']} (film e serie), dalla più importante. "
          f"A destra il nome usato nella configurazione.")
    for pid, (prio, name) in sorted(seen.items(), key=lambda x: (x[1][0], x[1][1])):
        print(f'{pid:>6}  {name:<48} {id2name.get(pid, "")}')


def main():
    sys.stdout.reconfigure(errors='replace')
    parser = argparse.ArgumentParser(description='Disponibilità streaming dei titoli, dai dati di TMDB (fonte JustWatch).')
    sub = parser.add_subparsers(dest='cmd', required=True)
    u = sub.add_parser('update', help='aggiorna availability.json')
    u.add_argument('--dry-run', action='store_true', help='mostra le variazioni senza scrivere il file')
    u.add_argument('--message', metavar='FILE', help='scrive in FILE il messaggio di commit con le variazioni')
    m = sub.add_parser('match', help="cerca l'ID TMDB dei titoli che non ce l'hanno")
    m.add_argument('--write', action='store_true', help='scrive in xmas-list.json gli abbinamenti sicuri')
    sub.add_parser('providers', help='elenca le piattaforme TMDB del paese configurato')
    args = parser.parse_args()
    try:
        {'update': cmd_update, 'match': cmd_match, 'providers': cmd_providers}[args.cmd](args)
    except TokenError as e:
        sys.exit(str(e))


if __name__ == '__main__':
    main()
