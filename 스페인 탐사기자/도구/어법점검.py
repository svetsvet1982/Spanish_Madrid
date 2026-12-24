"""기계적 어법 점검(후보 표시만 함 — 최종 판단은 사람이). 사용: python3 도구/어법점검.py '원고_md/1부/*화_*.md'"""
import re, sys, glob, collections
NAMES = r"(Javi|Javier|Lucía|Dani|Marisa|Iker|Menchu|Manoli|Sofía|Ruth|Carla|Rosario|Paco|Elena|Mamá|Papá|hija|hijo|cariño|tío|tía|chaval|joven|señora|señor|don \w+|doña \w+)"
CHECKS = [
 ('의문사 강세 누락', r"¿\s*(Que|Como|Donde|Cuando|Quien|Quienes|Cual|Cuales|Cuanto|Cuanta|Cuantos|Cuantas|Adonde)\b"),
 ('¿Por que', r"¿\s*Por que\b"),
 ('tú 강세 누락?', r"\btu (eres|estás|has|tienes|sabes|crees|dices|vas|puedes|quieres|haces|me|te|no|también|sí|mismo|misma|solo|sola)\b"),
 ('él 강세 누락?', r"\bel (es|está|ha|tiene|sabe|dijo|no|me|te|lo|la|se)\b"),
 ('más 강세 누락?', r"\bmas (que|de|bien|o menos|tarde|grande|pequeño|fácil|difícil)\b"),
 ('a el/de el', r"\b(a|de) el\b"),
 ('중남미 어휘', r"\b(carro|carros|computadora|celular|celulares|manejar|maneja|manejo|jugo|ahorita|acá|platicar|chamba|enojad[oa]s?|enojarse|recámara|departamento|boleto|estacionar|estacioné|cuadras?|lindo|linda|plata)\b"),
 ('ustedes(친구 사이면 vosotros)', r"\bustedes\b"),
 ('hubieron/habían+명사', r"\b(hubieron|habían (muchos|muchas|varios|varias|dos|tres|cuatro|cinco|unos|unas))\b"),
 ('éste/ésta 강세(RAE 비권장)', r"\b(éste|ésta|éstos|éstas|ése|ésa|ésos|ésas|aquél|aquélla|sólo)\b"),
 ('호격 쉼표 누락?', r"\b(Hola|Gracias|Vale|Venga|Mira|Oye|Escucha|Perdona|Buenos días|Buenas noches|Buenas tardes|Adiós|Sí|No) " + NAMES + r"\b"),
 ('공백 오류', r"  |\s[,.;:?!]|[¿¡]\s"),
 ('아라비아 숫자', r"\d"),
]
def lines(f):
    body = open(f, encoding='utf-8').read().split('## 생활 표현')[0]
    for i, l in enumerate(body.splitlines(), 1):
        if l.startswith(('#', '**')) or not l.strip(): continue
        yield i, l
tot = collections.Counter()
for f in [g for a in sys.argv[1:] for g in sorted(glob.glob(a))]:
    if '메모' in f or '로그' in f: continue
    for i, l in lines(f):
        t = re.sub(r'^[^(:]{1,40}: ', '', l)
        for name, rx in CHECKS:
            if re.search(rx, t): tot[name] += 1; print(f"{f.split('/')[-1]}:{i}: [{name}] {l[:140]}")
        if t.count('¿') != t.count('?') or t.count('¡') != t.count('!'):
            tot['¿?¡! 짝 불일치'] += 1; print(f"{f.split('/')[-1]}:{i}: [¿?¡! 짝 불일치] {l[:140]}")
print('\n합계:', dict(tot), file=sys.stderr)
