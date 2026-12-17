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
mint, peach, white, gray = '#5aefc4', '#ffaf86', '#f5fbff', '#adc0d3'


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
<rect width="1000" height="{height}" rx="22" fill="#101c30"/>
{''.join(elements)}</svg>'''
    (DEST / name).write_text(svg, encoding='utf-8')


def header():
    parts = [label(45, 55, '@gabrielaalvesx', 21, mint, 700),
             label(42, 138, 'Gabriela Alves', 72, white, 700),
             label(45, 195, 'Desenvolvimento de software   ·   Back-end e Full Stack', 22, gray)]
    for i in range(23):
        path = f'M 645 {235-i*7} C 755 {260-i*14}, 788 {-125+i*12}, 1000 {64+i*6}'
        color = mint if i < 17 else peach
        parts.append(f'<path d="{path}" stroke="{color}" opacity=".66" fill="none" stroke-width="1.7"/>')
        if i in (2, 10, 19):
            parts.append(f'<circle r="5" fill="{color}"><animateMotion dur="{5+i/5}s" repeatCount="indefinite" path="{path}"/></circle>')
    save('capa.svg', 248, parts)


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
             '<path stroke="#304257" d="M430 32V310"/>']
    for index, (lang, count) in enumerate(languages.most_common(5)):
        y = 148 + index*35
        parts += [label(38, y, lang, 17), label(369, y, count, 17, mint),
                  f'<rect x="155" y="{y-11}" width="190" height="9" rx="4" fill="#2b3d53"/>',
                  f'<rect x="155" y="{y-11}" width="{190*count/max(languages.values())}" height="9" rx="4" fill="{mint}"/>']
    palette = ['#354861', '#34887f', '#39bc9e', mint, peach]
    for index, date in enumerate(dates):
        col, row = divmod(index, 7)
        x, y = 659 + (col-row)*24, 116 + (col+row)*10
        level = days[date]
        h = 3 + level*11
        parts.append(f'<g transform="translate({x} {y-h})" fill="{palette[level]}"><title>{date} · nível {level}</title>'
                     f'<path d="M-22 0L0 9L22 0V{h}L0 {h+9}L-22 {h}Z" opacity=".54"/>'
                     f'<path d="M0 9L22 0V{h}L0 {h+9}Z" fill="#101c30" opacity=".34"/>'
                     '<path d="M-22 0L0 -9L22 0L0 9Z"/></g>')
    parts += [label(472, 323, 'Menos', 15, gray), label(636, 323, 'Mais', 15, gray)]
    for i, color in enumerate(palette):
        parts.append(f'<rect x="{528+20*i}" y="310" width="14" height="14" rx="3" fill="{color}"/>')
    save('atividade.svg', 348, parts)


PROJECTS = [
    ('shop', 'Shop CLI', 'Node.js  /  JavaScript', 'Como validar o estoque sem perder o carrinho?',
     '11 testes cobrem os cálculos e o fluxo de compra.'),
    ('kart', 'Kart na Serra', 'Node.js  /  JavaScript', 'Uma corrida termina, mas o campeonato continua.',
     'O ranking e a experiência persistem entre partidas.'),
    ('musica', 'Recomendação musical', 'Grafos  /  Cypher', 'O que ouvir depois da última faixa?',
     'Históricos em comum ajudam a sugerir músicas.'),
    ('agenda', 'Agenda de tarefas', 'C#  /  ASP.NET Core', 'Uma API para criar, consultar e editar tarefas.',
     'O Entity Framework Core grava os dados em SQLite.'),
    ('banco', 'API bancária', 'Python  /  FastAPI', 'Contas e transações em um ambiente simulado.',
     'Pratiquei operações assíncronas em Python.'),
    ('pagamentos', 'Payment API', 'Java  /  Spring', 'Como organizar diferentes formas de pagamento?',
     'Explorei padrões de projeto e arquitetura em camadas.'),
]


def cards():
    for n, (slug, title, stack, a, b) in enumerate(PROJECTS):
        color = (mint, peach)[n % 2]
        content = [label(46, 67, f'0{n+1}   /   {stack}', 33, color, 700),
                   label(44, 158, title, 59, white, 700),
                   label(46, 231, a, 35, gray), label(46, 280, b, 35, gray),
                   f'<path d="M905 90l45-45m-39 0h39v39" stroke="{color}" stroke-width="6" fill="none"/>']
        save(slug+'.svg', 334, content)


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
