"""Gera a prévia de um negócio a partir do modelo do ramo.

O estilo (CSS e animações) vem da prévia de referência, `danni-vieira/index.html`;
o conteúdo vem de `perfis.py`, um perfil por ramo; o nome, o bairro e o endereço vêm
do lead. Uso: `python gerar.py <ramo> "<nome>" "<bairro>" "<endereço>" <pasta>`.
"""
import html
import re
import sys
from pathlib import Path
from urllib.parse import quote_plus

from perfis import PERFIS

RAIZ = Path(__file__).resolve().parent
REFERENCIA = RAIZ / "danni-vieira" / "index.html"

ICONES = [
    '<svg width="32" height="32" viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="14" fill="none" stroke="#fff" stroke-width="2"/><path d="M16 9v7l5 3" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg>',
    '<svg width="32" height="32" viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="9" r="4" fill="none" stroke="#fff" stroke-width="2"/><path d="M8 28c0-5 3.5-9 8-9s8 4 8 9" fill="none" stroke="#fff" stroke-width="2"/></svg>',
    '<svg width="32" height="32" viewBox="0 0 32 32" aria-hidden="true"><path d="M16 27s-10-6-10-13a5.5 5.5 0 0 1 10-3 5.5 5.5 0 0 1 10 3c0 7-10 13-10 13z" fill="none" stroke="#fff" stroke-width="2"/></svg>',
    '<svg width="32" height="32" viewBox="0 0 32 32" aria-hidden="true"><rect x="5" y="7" width="22" height="20" rx="3" fill="none" stroke="#fff" stroke-width="2"/><path d="M5 13h22M11 4v6M21 4v6" stroke="#fff" stroke-width="2"/></svg>',
]


def _referencia() -> tuple[str, str]:
    texto = REFERENCIA.read_text(encoding="utf-8")
    css = re.search(r"<style>(.*?)</style>", texto, re.S).group(1)
    script = re.search(r"<script>(.*?)</script>", texto, re.S).group(1)
    return css, script


def gerar(ramo: str, nome: str, bairro: str, endereco: str, cidade: str = "São Paulo") -> str:
    p = PERFIS[ramo]
    e = html.escape
    css, script = _referencia()
    cores = "".join(f"--{k}: {v}; " for k, v in p["cores"].items())
    mapa = quote_plus(f"{endereco}, {cidade}")
    a, do = p["artigo"], ("do" if p["artigo"] == "o" else "da")
    pilares = "".join(f"<li>{ICONES[i % 4]}<h3>{e(t)}</h3><p>{e(d)}</p></li>" for i, (t, d) in enumerate(p["pilares"]))
    passos = "".join(f"<li><h3>{e(t)}</h3><p>{e(d)}</p></li>" for t, d in p["passos"])
    servicos = "".join(f"<li><h3>{e(t)}</h3><p>{e(d)}</p></li>" for t, d in p["servicos"])
    depoimentos = "".join(f'<li><p>"{e(t)}"</p><small>Avaliação no Google <span class="provisorio">exemplo</span></small></li>'
                          for t in p["depoimentos"])
    registro = (f'<p><strong>{e(p["registro"])}:</strong> <span class="provisorio">número a informar</span></p>'
                if p["registro"] else "")
    rodape_registro = (f'<p>Responsável técnico: {e(p["profissional"])}, {e(p["registro"])} <span class="provisorio">número</span></p>'
                       if p["registro"] else "")
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{e(nome)} (prévia)</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>{css}
  :root:not([data-contraste="alto"]) {{ {cores} }}
</style>
</head>
<body>
  <div class="faixa-previa" role="note"><strong>Prévia</strong> feita por Filipe Sales para {a} {e(nome)}. Textos e imagens são provisórios.</div>
  <div class="barra-acessibilidade"><div class="dentro"><span>Acessibilidade</span>
    <div class="acessibilidade" role="group" aria-label="Acessibilidade">
      <button type="button" id="letra" aria-pressed="false">A+ Letra maior</button>
      <button type="button" id="contraste" aria-pressed="false">Alto contraste</button>
    </div></div></div>
  <header><div class="dentro cabecalho">
    <a class="marca" href="#inicio" aria-label="{e(nome)}, início">
      <svg width="40" height="40" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="20" fill="{p['cores']['petroleo']}"/>{p['simbolo']}</svg>
      <span><b>{e(nome)}</b><small>{e(p['subtitulo'])}</small></span>
    </a>
    <nav aria-label="Seções"><a href="#atendimento">Atendimento</a><a href="#primeira-visita">Primeira visita</a><a href="#servicos">{e(p['titulo_servicos'])}</a><a href="#onde">Onde estamos</a></nav>
  </div></header>
  <main id="inicio">
    <section class="abertura"><div class="dentro"><div>
      <span class="selo">{e(bairro)}, {e(cidade)}</span>
      <h1>{e(p['titulo'])}</h1>
      <p>{e(p['lide'])}</p>
      <div class="botoes"><a class="botao botao-principal" href="#onde">{e(p['cta'])}</a><a class="botao botao-secundario" href="#atendimento">Conheça o atendimento</a></div>
    </div>
    <div class="ilustracao" aria-hidden="true"><svg viewBox="0 0 120 120">{p['ilustracao']}</svg></div></div></section>
    <section class="inclusiva" id="atendimento"><div class="dentro">
      <h2>{e(p['titulo_pilares'])}</h2><p class="introducao">{e(p['intro_pilares'])}</p><ul class="pilares">{pilares}</ul>
    </div></section>
    <section class="visita" id="primeira-visita"><div class="dentro">
      <h2>{e(p['titulo_passos'])}</h2><p class="introducao">{e(p['intro_passos'])}</p><ol class="passos">{passos}</ol>
    </div></section>
    <section id="servicos"><div class="dentro">
      <h2>{e(p['titulo_servicos'])}</h2><p class="introducao">Lista provisória: na versão final entram os serviços que vocês oferecem. <span class="provisorio">a confirmar</span></p>
      <ul class="tratamentos">{servicos}</ul>
    </div></section>
    <section class="avaliacoes" id="avaliacoes"><div class="dentro">
      <h2>{e(p['titulo_avaliacoes'])}</h2>
      <div class="nota-google"><strong>5,0</strong><div><div class="estrelas" aria-label="5 de 5 estrelas">★★★★★</div><span>no Google <span class="provisorio">nota e número de avaliações reais na versão final</span></span></div></div>
      <ul class="depoimentos">{depoimentos}</ul>
    </div></section>
    <section class="sobre" id="sobre"><div class="dentro">
      <div class="foto">{e(p['foto'])}<br>(entra na versão final)</div>
      <div><h2>{e(p['titulo_sobre'])}</h2><p>{e(p['texto_sobre'])} <span class="provisorio">texto provisório</span></p>{registro}</div>
    </div></section>
    <section class="onde" id="onde"><div class="dentro">
      <div><h2>Onde estamos</h2><dl>
        <dt>Endereço</dt><dd>{e(endereco)}<br>{e(bairro)}, {e(cidade)}</dd>
        <dt>Horários</dt><dd><span class="provisorio">a informar</span></dd>
        <dt>{e(p['cta'])}</dt><dd><a class="telefone" href="tel:+5511000000000">(11) 0000-0000</a> <span class="provisorio">telefone a informar</span></dd>
      </dl>
      <p style="margin-top:40px"><a class="botao botao-principal" href="https://www.google.com/maps/search/?api=1&query={mapa}" rel="noopener">Abrir no Google Maps</a></p></div>
      <iframe class="mapa" title="Mapa: {e(endereco)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={mapa}&output=embed"></iframe>
    </div></section>
  </main>
  <a class="botao botao-principal agendar-fixo" href="#onde">{e(p['cta'])}</a>
  <footer><div class="dentro"><p><strong>{e(nome)}</strong></p>{rodape_registro}<p>{e(endereco)}, {e(bairro)}, {e(cidade)}</p></div></footer>
<script>{script}</script>
</body>
</html>
"""


if __name__ == "__main__":
    ramo, nome, bairro, endereco, pasta = sys.argv[1:6]
    destino = RAIZ / pasta
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "index.html").write_text(gerar(ramo, nome, bairro, endereco), encoding="utf-8")
    print(destino / "index.html")
