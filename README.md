# ⛩️ AniRank

Aplicação web construída com **Streamlit** que exibe rankings e estatísticas de animes em tempo real, consumindo dados da [Jikan API](https://jikan.moe/) (wrapper não oficial do MyAnimeList).

---

## 📸 Páginas

### 🏠 Home — Landing Page
Página inicial com visual editorial estilo japonês (fundo creme, tipografia Zen Kaku Gothic + Space Mono).

- **KPIs em destaque:** total de membros somados, score médio, melhor score e horário da última atualização
- **Top 10 em cards visuais:** pôsteres dos animes com rank, score e número de membros
- **Tabela completa (Top 25):** rank, título, score colorido por faixa, membros, tipo, episódios, status e ano
- **Busca rápida:** pesquisa por nome com exibição em grid de cards + gêneros
- **Filtro de ranking:** ordenação por popularidade, score, em exibição, em breve ou mais favoritados

### 📡 Dashboard — Análises Visuais
Painel analítico com tema dark/cyberpunk (Orbitron + IBM Plex Mono), usando Plotly para todos os gráficos.

| Gráfico | Descrição |
|---|---|
| Membros por Anime | Barras horizontais coloridas por score |
| Membros vs Score (Eixo Duplo) | Barras + linha sobreposta |
| Score × Membros (Scatter) | Tamanho = favoritos, cor = tipo |
| Distribuição de Scores | Histograma dos top 75 animes |
| Membros Médios por Temporada | Barras agrupadas por ano/temporada |
| Evolução do Score Médio | Linhas de tendência por temporada |
| Top 15 Mais Favoritados | Barras horizontais |
| Taxa Favoritos/Membros (%) | Indicador de "amor real" pelo anime |
| Treemap de Popularidade | Área = membros, cor = score, agrupado por tipo |

Controles interativos: slider para quantidade de animes (10–75), multiselect de anos (2021–2025) e temporadas.

---

## 🗂️ Estrutura do Projeto

```
test_Streamlit-main/
├── Home.py              # Página inicial (landing page)
├── pages/
│   └── Dashboard.py     # Dashboard com gráficos analíticos
└── requirements.txt     # Dependências Python
```

---

## 🚀 Como Executar

**Pré-requisito:** Python 3.9+

```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/test_Streamlit.git
cd test_Streamlit

# 2. (Opcional) Crie um ambiente virtual
python -m venv .venv
source .venv/bin/activate      # Linux/macOS
.venv\Scripts\activate         # Windows

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Rode a aplicação
streamlit run Home.py
```

A aplicação abrirá automaticamente em `http://localhost:8501`.

---

## 📦 Dependências

| Pacote | Versão mínima | Uso |
|---|---|---|
| `streamlit` | 1.35.0 | Framework da aplicação web |
| `requests` | 2.31.0 | Chamadas à Jikan API |
| `pandas` | 2.0.0 | Manipulação de dados |
| `plotly` | 5.20.0 | Gráficos interativos |

---

## 🌐 API

Os dados são obtidos em tempo real da **Jikan API v4** (`https://api.jikan.moe/v4`), que é um wrapper não oficial e gratuito do MyAnimeList. Não é necessária nenhuma chave de API.

Endpoints utilizados:
- `GET /top/anime` — ranking geral com filtros
- `GET /anime` — busca por nome
- `GET /seasons/{year}/{season}` — dados por temporada

Os resultados são cacheados por **5 minutos** via `@st.cache_data` para evitar rate limiting.

---

## ✨ Funcionalidades

- Dados ao vivo sem necessidade de cadastro ou chave de API
- Cache inteligente para performance
- Navegação entre páginas via botões (sem sidebar)
- Design totalmente customizado via CSS injetado no Streamlit
- Gráficos interativos com zoom, hover e filtros dinâmicos

---

## 📄 Licença

Projeto de estudo/portfólio. Dados fornecidos pela [Jikan API](https://jikan.moe/) sob os termos do MyAnimeList.
