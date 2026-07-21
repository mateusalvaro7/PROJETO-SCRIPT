import streamlit as st
import os

# ─────────────────────────────────────────────
#  CONFIGURAÇÃO DA PÁGINA
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Biblioteca de Scripts",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
#  CONSTANTES
# ─────────────────────────────────────────────
_DIR = os.path.dirname(os.path.abspath(__file__))
PASTA_RAIZ = os.path.join(_DIR, "scripts")

ICONES = {
    "ATIVAÇÃO":                      "⚡",
    "ATIVACAO":                      "⚡",
    "RENOVAÇÃO":                     "🔄",
    "RENOVACAO":                     "🔄",
    "UPGRADE":                       "⬆️",
    "MUDANCA DE ENDERECO":           "📍",
    "BLOQUEIO E SUSPENSAO":          "🔒",
    "ALTERAÇÃO":                     "✏️",
    "ALTERACAO":                     "✏️",
    "DESATIVACAO":                   "❌",
    "MULTA E DOCUMENTOS":            "📄",
    "LAN TO LAN":                    "🔗",
    "TRANSFERENCIA DE TITULARIDADE": "🔁",
}

NOMES = {
    "ATIVAÇÃO":                      "Ativação",
    "ATIVACAO":                      "Ativação",
    "RENOVAÇÃO":                     "Renovação",
    "RENOVACAO":                     "Renovação",
    "UPGRADE":                       "Upgrade",
    "MUDANCA DE ENDERECO":           "Mudança de Endereço",
    "BLOQUEIO E SUSPENSAO":          "Bloqueio e Suspensão",
    "ALTERAÇÃO":                     "Alteração",
    "ALTERACAO":                     "Alteração",
    "DESATIVACAO":                   "Desativação",
    "MULTA E DOCUMENTOS":            "Multa e Documentos",
    "LAN TO LAN":                    "LAN to LAN",
    "TRANSFERENCIA DE TITULARIDADE": "Transferência de Titularidade",
}

# ─────────────────────────────────────────────
#  CSS CUSTOMIZADO  (tema escuro)
# ─────────────────────────────────────────────
st.markdown("""
<style>
/* Fundo geral */
[data-testid="stAppViewContainer"] {
    background-color: #1e1e2e;
    color: #cdd6f4;
}
[data-testid="stHeader"] {
    background-color: #181825;
    border-bottom: 1px solid #313244;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #181825 !important;
    border-right: 1px solid #313244;
}
[data-testid="stSidebar"] * {
    color: #cdd6f4 !important;
}

/* Área de texto (script) */
.script-box {
    background-color: #11111b;
    border: 1px solid #313244;
    border-radius: 8px;
    padding: 20px 24px;
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 14px;
    line-height: 1.7;
    white-space: pre-wrap;
    color: #cdd6f4;
    min-height: 300px;
}

/* Linhas com highlight */
.linha-acao   { color: #f9e2af; font-weight: bold; }
.linha-valor  { color: #f38ba8; }
.linha-label  { color: #89b4fa; }
.linha-div    { color: #45475a; }
.linha-normal { color: #cdd6f4; }

/* Botão copiar customizado */
.stButton > button {
    background-color: #89b4fa !important;
    color: #1e1e2e !important;
    font-weight: 600;
    border: none;
    border-radius: 6px;
    padding: 8px 20px;
    transition: background-color 0.2s;
}
.stButton > button:hover {
    background-color: #cba6f7 !important;
    color: #1e1e2e !important;
}

/* Expander (categorias) */
[data-testid="stExpander"] {
    background-color: #24273a !important;
    border: 1px solid #313244 !important;
    border-radius: 6px !important;
    margin-bottom: 6px !important;
}
[data-testid="stExpander"] summary {
    color: #89dceb !important;
    font-weight: 600;
}
[data-testid="stExpander"] summary:hover {
    background-color: #313244 !important;
}

/* Selectbox / Input */
[data-testid="stTextInput"] > div > input {
    background-color: #313244 !important;
    color: #cdd6f4 !important;
    border: 1px solid #45475a !important;
    border-radius: 6px;
}

/* Radio buttons (seleção de script) */
[data-testid="stRadio"] label {
    background-color: #1e1e2e;
    border: 1px solid #45475a;
    border-radius: 6px;
    padding: 6px 10px;
    margin-bottom: 4px;
    display: block;
    cursor: pointer;
    transition: border-color 0.15s;
    color: #cdd6f4 !important;
    font-size: 13px;
}
[data-testid="stRadio"] label:hover {
    border-color: #89b4fa;
    background-color: #2a2a3e;
}

/* Esconde o círculo nativo do radio */
[data-testid="stRadio"] [role="radio"] {
    display: none;
}

/* Título do script selecionado */
.titulo-script {
    font-size: 18px;
    font-weight: 700;
    color: #89b4fa;
    margin-bottom: 4px;
}
.subtitulo-cat {
    font-size: 12px;
    color: #a6adc8;
    margin-bottom: 16px;
}

/* Contador */
.contador {
    font-size: 11px;
    color: #6c7086;
    padding: 4px 0 8px 0;
}

/* Divider */
hr { border-color: #313244; }

/* Mensagem de nenhum script */
.sem-script {
    color: #6c7086;
    font-style: italic;
    text-align: center;
    padding: 60px 20px;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  FUNÇÕES AUXILIARES
# ─────────────────────────────────────────────
def listar_categorias():
    """Retorna lista ordenada de categorias (pastas) encontradas em PASTA_RAIZ."""
    if not os.path.isdir(PASTA_RAIZ):
        return []
    return sorted(
        d for d in os.listdir(PASTA_RAIZ)
        if os.path.isdir(os.path.join(PASTA_RAIZ, d))
    )


def listar_scripts(cat: str):
    """Retorna lista de arquivos .txt/.md de uma categoria."""
    pasta = os.path.join(PASTA_RAIZ, cat)
    if not os.path.isdir(pasta):
        return []
    return sorted(
        f for f in os.listdir(pasta)
        if f.endswith(".txt") or f.endswith(".md")
    )


def ler_script(caminho: str) -> str:
    try:
        with open(caminho, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Erro ao abrir o arquivo:\n{e}"


def nome_limpo(arquivo: str) -> str:
    return arquivo.replace(".txt", "").replace(".md", "")


def highlight_script(conteudo: str) -> str:
    """Converte o conteúdo do script em HTML com realce de sintaxe."""
    linhas_html = []
    for linha in conteudo.splitlines():
        s = linha.strip()
        escaped = (
            linha
            .replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
        )

        if s.lower().startswith("ação:") or s.lower().startswith("acao:"):
            cls = "linha-acao"
        elif s.startswith("──") or s.startswith("--"):
            cls = "linha-div"
        elif "R$" in linha:
            cls = "linha-valor"
        elif any(s.startswith(p) for p in (
            "Contrato:", "Designação:", "Designacao:", "C/C:", "OPT:",
            "SEV:", "Número da solicitação:", "Tronco:", "E-mail:",
            "Telefone:", "Nome:", "NUM OS:", "CONTATO",
        )):
            cls = "linha-label"
        else:
            cls = "linha-normal"

        linhas_html.append(f'<span class="{cls}">{escaped}</span>')

    return "<br>".join(linhas_html)


# ─────────────────────────────────────────────
#  ESTADO DA SESSÃO
# ─────────────────────────────────────────────
if "script_selecionado" not in st.session_state:
    st.session_state.script_selecionado = None   # {"cat": ..., "arq": ..., "conteudo": ...}
if "copiado" not in st.session_state:
    st.session_state.copiado = False


# ─────────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 📋 Biblioteca de Scripts")
    st.markdown("<hr>", unsafe_allow_html=True)

    busca = st.text_input(
        "🔍 Buscar scripts",
        placeholder="Digite para filtrar...",
        label_visibility="collapsed",
    )
    filtro = busca.strip().lower()

    st.markdown("<hr>", unsafe_allow_html=True)

    categorias = listar_categorias()
    total_scripts = 0

    for cat in categorias:
        arquivos = listar_scripts(cat)

        # Aplica filtro de busca
        if filtro:
            arquivos = [
                a for a in arquivos
                if filtro in a.lower()
                or filtro in cat.lower()
                or filtro in NOMES.get(cat, "").lower()
            ]
        if not arquivos:
            continue

        total_scripts += len(arquivos)
        icone = ICONES.get(cat, "📁")
        nome_cat = NOMES.get(cat, cat)
        label_expander = f"{icone} {nome_cat}  `{len(arquivos)}`"

        # Abre automaticamente se há filtro ativo
        expanded = bool(filtro)

        with st.expander(label_expander, expanded=expanded):
            for arq in arquivos:
                btn_label = f"📄 {nome_limpo(arq)}"
                if st.button(btn_label, key=f"{cat}__{arq}", use_container_width=True):
                    caminho = os.path.join(PASTA_RAIZ, cat, arq)
                    st.session_state.script_selecionado = {
                        "cat":      cat,
                        "arq":      arq,
                        "caminho":  caminho,
                        "conteudo": ler_script(caminho),
                    }
                    st.session_state.copiado = False

    if total_scripts == 0 and filtro:
        st.markdown("_Nenhum resultado encontrado._")

    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown(
        f'<div class="contador">📁 {total_scripts} script(s) disponível(is)</div>',
        unsafe_allow_html=True,
    )


# ─────────────────────────────────────────────
#  ÁREA PRINCIPAL
# ─────────────────────────────────────────────
sel = st.session_state.script_selecionado

if sel is None:
    # Tela de boas-vindas
    st.markdown("""
    <div style="display:flex; flex-direction:column; align-items:center;
                justify-content:center; height:60vh; color:#6c7086; text-align:center;">
        <div style="font-size:56px; margin-bottom:16px;">📋</div>
        <div style="font-size:20px; font-weight:600; color:#89b4fa; margin-bottom:8px;">
            Biblioteca de Scripts
        </div>
        <div style="font-size:14px;">
            Selecione uma categoria na barra lateral<br>e clique em um script para visualizá-lo.
        </div>
    </div>
    """, unsafe_allow_html=True)

else:
    cat      = sel["cat"]
    arq      = sel["arq"]
    conteudo = sel["conteudo"]
    icone    = ICONES.get(cat, "📁")
    nome_cat = NOMES.get(cat, cat)

    # ── Cabeçalho do script ──────────────────
    col_titulo, col_btn = st.columns([5, 1])

    with col_titulo:
        st.markdown(
            f'<div class="titulo-script">{icone} {nome_limpo(arq)}</div>'
            f'<div class="subtitulo-cat">📂 {nome_cat}</div>',
            unsafe_allow_html=True,
        )

    with col_btn:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("📋 Copiar", use_container_width=True):
            st.session_state.copiado = True

    # Mensagem de feedback ao copiar
    if st.session_state.copiado:
        st.success("✔ Script copiado para a área de transferência!", icon=None)

    st.markdown("<hr>", unsafe_allow_html=True)

    # ── Conteúdo do script com highlight ─────
    html_conteudo = highlight_script(conteudo)
    st.markdown(
        f'<div class="script-box">{html_conteudo}</div>',
        unsafe_allow_html=True,
    )

    # ── Caixa oculta para copy-to-clipboard ──
    # Streamlit não tem clipboard nativo; usamos JS + text_area invisível
    if st.session_state.copiado:
        # Injeta JS para copiar o texto
        conteudo_js = conteudo.replace("`", "\\`").replace("\\", "\\\\").replace("\r", "")
        st.markdown(f"""
        <script>
        (function() {{
            const texto = `{conteudo_js}`;
            if (navigator.clipboard && window.isSecureContext) {{
                navigator.clipboard.writeText(texto);
            }} else {{
                const el = document.createElement('textarea');
                el.value = texto;
                el.style.position = 'fixed';
                el.style.opacity = '0';
                document.body.appendChild(el);
                el.focus();
                el.select();
                document.execCommand('copy');
                document.body.removeChild(el);
            }}
        }})();
        </script>
        """, unsafe_allow_html=True)

    # ── Área de texto copiável (fallback) ────
    with st.expander("📝 Texto selecionável / copiar manualmente", expanded=False):
        st.text_area(
            label="conteudo_raw",
            value=conteudo,
            height=300,
            label_visibility="collapsed",
        )
