"""Gera o cabeçalho e o painel público do perfil usando a biblioteca padrão."""
import json
import os
from collections import Counter
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen

USER = 'gabrielaalvesx'
DEST = Path(__file__).resolve().parents[1] / 'assets'
DEST.mkdir(exist_ok=True)
mint, peach, white, gray = '#c2a1ff', '#ff94cd', '#fbf7ff', '#d6cee8'


def fetch(url):
    headers = {'User-Agent': 'gabrielaalvesx-profile'}
    if url.startswith('https://api.github.com/') and (os.getenv('PROFILE_TOKEN') or os.getenv('GH_TOKEN')):
        headers['Authorization'] = 'Bearer ' + (os.getenv('PROFILE_TOKEN') or os.environ['GH_TOKEN'])
    with urlopen(Request(url, headers=headers), timeout=30) as result:
        return result.read().decode()


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'data-date' in attrs and 'data-level' in attrs:
            self.days[attrs['data-date']] = int(attrs['data-level'])


def label(x, y, value, size=18, color=white, weight=400):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}">{escape(str(value))}</text>'


def save(name, height, elements):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {height}" width="1000" height="{height}" font-family="Arial, sans-serif">
<rect width="1000" height="{height}" rx="22" fill="#151125"/>
{''.join(elements)}</svg>'''
    (DEST / name).write_text(svg, encoding='utf-8')


def header():
    from random import Random
    rng = Random(14)
    p = ['''<defs>
    <radialGradient id="sky" cx=".79" cy=".56" r=".61"><stop stop-color="#97377d"/><stop offset=".45" stop-color="#301853"/><stop offset="1" stop-color="#0f0b1d"/></radialGradient>
    <linearGradient id="sphere" x1=".22" y1="0" x2=".8" y2="1"><stop stop-color="#ffc1e9"/><stop offset=".22" stop-color="#fa78c9"/><stop offset=".57" stop-color="#8846df"/><stop offset=".83" stop-color="#3b2066"/><stop offset="1" stop-color="#1b1238"/></linearGradient>
    <linearGradient id="ring"><stop stop-color="#ab96ff"/><stop offset=".5" stop-color="#ffdcf1"/><stop offset="1" stop-color="#ff78c6"/></linearGradient>
    <clipPath id="frame"><rect width="1000" height="300" rx="22"/></clipPath>
    <clipPath id="planet"><circle r="92"/></clipPath></defs>
    <g clip-path="url(#frame)"><rect width="1000" height="300" fill="url(#sky)"/>''']
    for i in range(150):
        x,y=rng.randrange(1000),rng.randrange(300)
        if x<545 and 25<y<250: continue
        p.append(f'<circle cx="{x}" cy="{y}" r="{rng.choice([.6,1,1.6])}" fill="#fff" opacity="{rng.choice([.3,.6,.9])}"/>')
    for x,y in [(640,65),(875,30),(560,188),(910,200),(675,214),(946,67)]:
        p.append(f'<path fill="#ffe3fa" transform="translate({x} {y})" d="M0 -10Q1 -1 8 0Q1 1 0 10Q-1 1 -8 0Q-1 -1 0 -10"><animate attributeName="opacity" values="1;.15;1" dur="{x%4+2}s" repeatCount="indefinite"/></path>')
    p.append('''<g transform="translate(773 135) rotate(-21)">
    <ellipse rx="192" ry="34" stroke="url(#ring)" stroke-width="2" fill="none"/>
    <circle r="92" fill="url(#sphere)"/>
    <g clip-path="url(#planet)" opacity=".23" fill="none" stroke="#ffe1f7">''')
    for y in [-68,-64,-48,-41,-23,1,22,26,34,58,61]:
        p.append(f'<path d="M-100 {y}q100 42 200 0" stroke-width="{1+y%4}"/>')
    p.append('''</g><path d="M-192 0A192 34 0 0 0 192 0" fill="none" stroke="url(#ring)" stroke-width="5"/>
    <path d="M-208 0A208 43 0 0 0 208 0" fill="none" stroke="url(#ring)"/>
    <circle r="5" fill="#fff"><animateMotion path="M-192 0A192 34 0 0 0 192 0" dur="6s" repeatCount="indefinite"/></circle></g>''')
    for x in range(430,1300,55):
        p.append(f'<path d="M{775+(x-775)*.13} 248L{x} 310" stroke="#bf79ff" opacity=".27"/>')
    for y in [248,251,256,264,276,294]:
        p.append(f'<path d="M{530-(y-248)*2} {y}H1000" stroke="#ce81ff" opacity=".31"/>')
    p.extend([label(45,56,'@gabrielaalvesx',21,peach,700),label(40,139,'Gabriela Alves',72,white,700),
              label(45,187,'Desenvolvimento de software',27,gray),
              '<g font-family="monospace">',label(45,248,'❯',23,peach),label(75,248,'back-end  /  full stack',21,mint),
              '<rect x="345" y="230" width="11" height="22" fill="#ff95cf"><animate attributeName="opacity" values="1;0;1" dur="1.2s" repeatCount="indefinite"/></rect></g></g>'])
    save('capa.svg',300,p)


PROJECTS = [
 ('shop','Shop CLI','Node.js','Carrinho com estoque e 11 testes','M4 8h6l6 25h26l6-18H12 M22 43a3 3 0 1 0 0 .1 M40 43a3 3 0 1 0 0 .1'),
 ('kart','Kart na Serra','JavaScript','Campeonatos, ranking e experiência','M9 47V6m0 3c14-12 20 9 36-2v22c-16 11-22-10-36 2M27 10v20M10 19q8-5 17 1t18-1'),
 ('musica','Recomendação musical','Cypher','Sugestões por histórico de escuta','M19 38V12L44 6v25 M19 20l25-6M19 38a7 6 0 1 1-14 0a7 6 0 1 1 14 0M44 31a7 6 0 1 1-14 0a7 6 0 1 1 14 0'),
 ('agenda','Agenda de tarefas','C#  ·  .NET','API de tarefas com SQLite','M6 11H46V46H6ZM6 21H46M16 6V15M36 6V15M18 32l6 6 10-11'),
 ('banco','API bancária','Python  ·  FastAPI','Transações assíncronas simuladas','M4 18L26 5 48 18ZM11 24v15M26 24v15M41 24v15M5 46h42'),
 ('pagamentos','Payment API','Java  ·  Spring','Pagamentos com padrões de projeto','M5 10H47V42H5ZM5 20H47M13 33h10')
]


def cards():
    for i,(slug,name,stack,desc,icon) in enumerate(PROJECTS):
        c = [mint,peach,'#77e6e0'][i%3]
        save(slug+'.svg',246,[
            f'<rect x="1" y="1" width="998" height="244" rx="22" stroke="{c}" stroke-opacity=".36" stroke-width="3" fill="none"/>',
            f'<rect x="36" y="55" width="135" height="135" rx="40" fill="{c}" opacity=".11"/>',
            f'<path transform="translate(64 83) scale(1.52)" d="{icon}" stroke="{c}" fill="none" stroke-width="3.1" stroke-linejoin="round" stroke-linecap="round"/>',
            label(209,66,stack,36,c,700),label(207,136,name,55,white,700),label(209,199,desc,36,gray),
            f'<path d="M918 80l40-40m-34 0h34v34" fill="none" stroke="{c}" stroke-width="5"/>'])


def activity(repos, days):
    languages = Counter(r['language'] for r in repos if r['language'])
    dates = sorted(days)[-84:]
    if len(dates) != 84 or not repos:
        raise ValueError('Dados incompletos. Painel anterior preservado.')
    parts = [label(38, 46, 'Repositórios analisados' if os.getenv('PROFILE_TOKEN') else 'Repositórios públicos', 23, white, 700),
             label(38, 105, len(repos), 48, mint, 700),
             label(114, 100, 'por linguagem principal', 17, gray),
             label(472, 46, 'Atividade no GitHub', 23, white, 700),
             label(472, 76, 'Últimos 84 dias  /  até ' + '/'.join(dates[-1].split('-')[::-1]), 17, gray),
             '<path stroke="#443454" d="M430 32V310"/>']
    for index, (lang, count) in enumerate(languages.most_common(5)):
        y = 148 + index*35
        parts += [label(38, y, lang, 17), label(369, y, count, 17, mint),
                  f'<rect x="155" y="{y-11}" width="190" height="9" rx="4" fill="#352c4c"/>',
                  f'<rect x="155" y="{y-11}" width="{190*count/max(languages.values())}" height="9" rx="4" fill="{mint}"/>']
    palette = ['#39314f', '#6846a7', '#9770dc', mint, peach]
    for index, date in enumerate(dates):
        col, row = divmod(index, 7)
        x, y = 659 + (col-row)*24, 116 + (col+row)*10
        level = days[date]
        h = 3 + level*11
        parts.append(f'<g transform="translate({x} {y-h})" fill="{palette[level]}"><title>{date} · nível {level}</title>'
                     f'<path d="M-22 0L0 9L22 0V{h}L0 {h+9}L-22 {h}Z" opacity=".54"/>'
                     f'<path d="M0 9L22 0V{h}L0 {h+9}Z" fill="#151125" opacity=".34"/>'
                     '<path d="M-22 0L0 -9L22 0L0 9Z"/></g>')
    parts += [label(472, 323, 'Menos', 15, gray), label(636, 323, 'Mais', 15, gray)]
    for i, color in enumerate(palette):
        parts.append(f'<rect x="{528+20*i}" y="310" width="14" height="14" rx="3" fill="{color}"/>')
    save('atividade.svg', 348, parts)


def github_data():
    private = os.getenv('PROFILE_TOKEN')
    if private:
        if json.loads(fetch('https://api.github.com/user'))['login'].lower() != USER:
            raise ValueError('Conta diferente do perfil.')
        endpoint = 'user/repos?visibility=all&affiliation=owner'
    else:
        endpoint = f'users/{USER}/repos?type=owner'
    repos = []
    for page in range(1, 100):
        batch = json.loads(fetch(f'https://api.github.com/{endpoint}&per_page=100&page={page}'))
        repos.extend({'language': r['language']} for r in batch if private or not r['private'])
        if len(batch) < 100:
            break
    token = private or os.getenv('GH_TOKEN')
    if token:
        query = '''{ user(login:"gabrielaalvesx") { contributionsCollection {
        contributionCalendar { weeks { contributionDays { date contributionLevel } } } } } }'''
        req = Request('https://api.github.com/graphql', data=json.dumps({'query':query}).encode(),
                      headers={'Authorization':'Bearer '+token,'Content-Type':'application/json'})
        with urlopen(req, timeout=30) as result:
            weeks = json.load(result)['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
        levels = ['NONE','FIRST_QUARTILE','SECOND_QUARTILE','THIRD_QUARTILE','FOURTH_QUARTILE']
        return repos, {day['date']:levels.index(day['contributionLevel'])
                       for week in weeks for day in week['contributionDays']}
    calendar = Calendar()
    calendar.feed(fetch(f'https://github.com/users/{USER}/contributions'))
    return repos, calendar.days


if __name__ == '__main__':
    activity(*github_data())
    header()
    cards()
