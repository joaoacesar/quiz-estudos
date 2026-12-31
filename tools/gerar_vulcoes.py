#!/usr/bin/env python3
"""Gera/atualiza topics/vulcoes.json a partir do Wikidata (nome, pais e foto).
Uso (na raiz do projeto):  python3 tools/gerar_vulcoes.py [min_sitelinks]
min_sitelinks: quanto maior, mais famosos os vulcoes (padrao 12)."""
import json, random, sys, urllib.parse, urllib.request
from collections import defaultdict

MIN = int(sys.argv[1]) if len(sys.argv) > 1 else 12
OUT = "topics/vulcoes.json"
random.seed(42)

QUERY = """
SELECT ?v ?nome ?pais ?img ?sl WHERE {
  ?v wdt:P31/wdt:P279* wd:Q8072 ; wdt:P18 ?img ; wdt:P17 ?c ; wikibase:sitelinks ?sl .
  FILTER(?sl >= %d)
  ?v rdfs:label ?nome . FILTER(LANG(?nome) = "pt")
  ?c rdfs:label ?pais . FILTER(LANG(?pais) = "pt")
}""" % MIN

def fetch():
    url = "https://query.wikidata.org/sparql?format=json&query=" + urllib.parse.quote(QUERY)
    req = urllib.request.Request(url, headers={"User-Agent": "quiz-estudos/1.0 (projeto pessoal)"})
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.load(r)["results"]["bindings"]

def agrupar(rows):
    g = defaultdict(lambda: {"paises": set(), "imgs": [], "nome": None})
    for r in rows:
        d = g[r["v"]["value"]]
        d["nome"] = r["nome"]["value"]
        d["paises"].add(r["pais"]["value"])
        img = r["img"]["value"]
        if img.lower().split("?")[0].endswith((".jpg", ".jpeg", ".png")) and img not in d["imgs"]:
            d["imgs"].append(img)
    out = []
    for d in g.values():
        if len(d["paises"]) == 1 and d["imgs"]:
            img = d["imgs"][0].replace("http://", "https://")
            out.append((d["nome"], next(iter(d["paises"])), img + ("&" if "?" in img else "?") + "width=640"))
    return sorted(out)

def pergunta(q, certa, pool, img, exp=None):
    erradas = random.sample([p for p in pool if p != certa], 3)
    op = erradas + [certa]
    random.shuffle(op)
    item = {"q": q, "image": img, "credit": "Foto: Wikimedia Commons", "options": op, "answer": op.index(certa)}
    if exp:
        item["explanation"] = exp
    return item

def montar(vulcoes, existentes):
    ja = {q["options"][q["answer"]] for q in existentes}
    nomes = sorted({v[0] for v in vulcoes})
    paises = sorted({v[1] for v in vulcoes})
    novas = []
    for nome, pais, img in vulcoes:
        if nome in ja:
            continue
        novas.append(pergunta("Qual é o nome deste vulcão?", nome, nomes, img))
        novas.append(pergunta("Em que país fica este vulcão?", pais, paises, img, f"{nome} fica em: {pais}."))
    return existentes + novas

if __name__ == "__main__":
    try:
        with open(OUT, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        data = {"title": "Vulcões", "emoji": "🌋", "perRound": 10, "questions": []}
    vulcoes = agrupar(fetch())
    print(f"{len(vulcoes)} vulcões com foto e país único encontrados")
    data["questions"] = montar(vulcoes, data["questions"])
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"{len(data['questions'])} perguntas em {OUT}")
