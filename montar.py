"""Gera index.html: a ferramenta Códigos Fiscais NCM com a identidade da JBC (Micro Sistemas).

Parte da ferramenta da marca já montada (../marca-codigos-ncm/produto/codigos-ncm-ibs-cbs.html),
com os mesmos dados e a mesma lógica, e troca só o visual: Lato, vinho #990024, logo da JBC,
sem Personalizar e sem as assinaturas da Contabilidade por Isabela.
Para atualizar: atualize a ferramenta da marca (montar.py + conferência lá) e rode este script.
"""
import base64
import pathlib
import re

D = pathlib.Path(__file__).resolve().parent
ORIGEM = D.parent / 'marca-codigos-ncm' / 'produto' / 'codigos-ncm-ibs-cbs.html'
logo = 'data:image/png;base64,' + base64.b64encode((D / 'assets' / 'jbc-horizontal-cor.png').read_bytes()).decode()

s = ORIGEM.read_text(encoding='utf-8')


def troca(antigo, novo, n=1):
    global s
    achados = s.count(antigo)
    assert achados == n, f'{achados}x: {antigo[:70]}'
    s = s.replace(antigo, novo)


def troca_re(padrao, novo, flags=0):
    global s
    s, n = re.subn(padrao, novo, s, flags=flags)
    assert n >= 1, padrao


# Fontes da marca saem; entra a Lato, como nas outras páginas da JBC
troca_re(r'@font-face\{[^}]*\}', '')
troca_re(r'<link rel="icon"[^>]*>', '')
troca('</title>', '</title>\n<link rel="preconnect" href="https://fonts.googleapis.com">\n'
      '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
      '<link href="https://fonts.googleapis.com/css2?family=Lato:wght@400;700&display=swap" rel="stylesheet">')
troca_re(r'<!--\n  CÓDIGOS FISCAIS NCM.*?-->', '<!--\n  CÓDIGOS FISCAIS NCM · IBS/CBS e IPI · JBC Micro Sistemas (uso interno da JBC Contabilidade)\n  Gerado por jbc-codigos-ncm/montar.py a partir da ferramenta marca-codigos-ncm; base: calculadora oficial do IBS/CBS da Receita Federal.\n-->', re.S)
troca_re(r'/\* Tokens Isabela[^*]*\*/', '')

# Cores e logo padrão (a página aplica CONFIG por cima do CSS)
jbc = '{"nome":"","sub":"","logo":"padrao","titulo":"#2B2E33","acao":"#990024","caption":"#6B768A","fundo":"#F5F5F5"}'
troca_re(r'(const CONFIG=)\{[^}]*\}', r'\g<1>' + jbc)
troca_re(r'(const PADRAO=)\{[^}]*\}', r'\g<1>' + jbc)
troca_re(r'const LOGO_PADRAO="[^"]*"', 'const LOGO_PADRAO="' + logo + '"')
troca("'Contabilidade por Isabela':(c.nome||'Logo')", "'JBC Contabilidade':(c.nome||'Logo')")
troca("' · Contabilidade por Isabela'", "' · JBC Micro Sistemas'")

# Cabeçalho: logo | Micro Sistemas, sem Personalizar
troca('<span class="brand-handle" id="brand-sub"></span>\n      </div>',
      '<span class="brand-handle" id="brand-sub"></span>\n      </div>\n      <span class="jbc-div"></span><span class="jbc-titulo">Micro Sistemas</span>')
troca("if(location.protocol==='file:'||location.hash==='#personalizar')btnCfg.hidden=false;", '')
troca('<p class="kicker">Ferramenta de consulta · Reforma Tributária</p>', '<p class="kicker">Fiscal · Reforma Tributária</p>')
troca('<title>Códigos Fiscais NCM · IBS/CBS · Contabilidade por Isabela</title>', '<title>Códigos Fiscais NCM · IBS/CBS · JBC Micro Sistemas</title>')

# Rodapé
troca_re(r'<span>Desenvolvido por <strong>Isabela Campelo</strong> · <strong>@contabilidadeporisabela</strong></span>',
         '<span><strong>JBC Contabilidade</strong> · Micro Sistemas · uso interno</span>')

assert 'contabilidadeporisabela' not in s.lower() and 'Isabela Campelo' not in s, 'sobrou assinatura da marca'

CSS = '''<style id="jbc">
:root{--font:'Lato',Arial,sans-serif;--fundo:#F5F5F5;--linho:#F5F5F5;--nivel-0:#FFFFFF;--nivel-1:#FFFFFF;--nivel-2:#F9F9F9;
--texto:#2B2E33;--texto-secundario:#565B66;--texto-sutil:#6B768A;--cor-titulo:#2B2E33;--cor-caption:#6B768A;
--acao:#990024;--acao-hover:#7A001D;--interativo:#990024;--focus-ring:0 0 0 3px rgba(153,0,36,.18);
--borda-sutil:#E3E3E3;--borda-media:#D6D6D6;--borda-forte:#B8BCC4;
--radius-sm:4px;--radius-md:4px;--radius-lg:4px;--radius-xl:4px;--radius-pill:4px;
--glass-bg:#FFFFFF;--glass-blur:none;--glass-line:#D6D6D6;--glass-sombra:none;--elevation-04:none}
body{font-family:var(--font);background:#F5F5F5;color:#2B2E33}
body *{font-family:inherit}
.aura,#btn-config{display:none!important}
.header{height:56px;background:#fff;border-bottom:1px solid #D6D6D6;box-shadow:none}
.header-inner{height:100%;padding-top:0;padding-bottom:0}
.brand{display:flex;align-items:center;gap:16px}
.brand-logo{height:30px!important;width:auto}
.jbc-div{width:1px;height:20px;background:#D6D6D6}
.jbc-titulo{font-size:12px;color:#6B768A}
.kicker{letter-spacing:.06em;color:#990024;font-weight:700;font-size:11px}
h1{font-weight:700;color:#2B2E33;letter-spacing:0;font-size:24px!important;line-height:1.25;margin-bottom:6px}
.lead{color:#565B66;font-size:14px!important;max-width:760px!important}
.kicker{margin-bottom:8px}
.version{margin-top:12px}
.page{padding-top:32px!important}
.search{padding:20px!important;margin-top:20px}
.version{background:#EFEFEF;color:#565B66;border:1px solid #D6D6D6;border-radius:3px}
.version b{color:#2B2E33}
.search,.table-wrap,.card,.aviso{box-shadow:none}
.mode{border-radius:4px}
.mode[aria-pressed="true"],.mode.active,.mode.on{background:#990024;border-color:#990024;color:#fff}
.search-input{background:#F9F9F9;border-radius:4px}
.search-input:focus{border-color:#990024}
th{background:#EFEFEF;color:#6B768A}
.tag-neutra,.tag-ncm2,.card-h .tag-cst,.card-h .tag-ct,.aviso .tag-cst,.aviso .tag-ct{background:#F5F5F5;border-color:#D6D6D6;color:#2B2E33}
.tag-ncm2{color:#2B2E33}
.footer{background:#fff}
</style>
'''
troca('</head>', CSS + '</head>')

(D / 'index.html').write_text(s, encoding='utf-8')
print(f'index.html: {len(s.encode()) / 1024:.0f} KB')
