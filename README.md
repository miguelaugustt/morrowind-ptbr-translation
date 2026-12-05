# Morrowind PT-BR — Tradução Completa (Morrowind + Tribunal + Bloodmoon)

Tradução completa para **Português do Brasil** de The Elder Scrolls III: Morrowind e expansões.

## 🎯 O que está traduzido

| Tipo | Quantidade | Descrição |
|------|-----------|-----------|
| **INFO/NAME** | 26.757 | Todos os diálogos do jogo |
| **INFO/BNAM** | 154 | Nomes de tópicos de diálogo |
| **BOOK/TEXT** | 1.829 | Conteúdo completo dos livros |
| **BOOK/FNAM** | 588 | Títulos dos livros |
| **CLAS** | 355 | Classes, nomes, descrições |
| **RACE** | 47 | Raças, nomes, descrições |
| **BSGN** | 65 | Signos do nascimento |
| **SKIL/DESC** | 27 | Descrições de habilidades |
| **SPEL** | 3.104 | Feitiços e encantamentos |
| **ENCH** | 1.586 | Encantamentos de itens |
| **WEAP** | 1.721 | Armas |
| **ARMO** | 1.124 | Armaduras |
| **CLOT** | 1.378 | Roupas |
| **MISC** | 1.287 | Itens diversos |
| **ALCH** | 773 | Poções/ingredientes alquímicos |
| **INGR** | 213 | Ingredientes |
| **NPC_** | 8.260 | Nomes de NPCs e classes |
| **CREA** | 884 | Criaturas |
| **CELL** | 10.962 | Nomes de células/locais |
| **GMST** | 1.521 | Configurações do jogo (meses, UI) |
| **FACT/DOOR/ACTI/CONT/LIGH/REGN** | ~500 | Facções, portas, ativadores, containers, luzes, regiões |
| **TOTAL** | **~65.000+** | Textos únicos traduzidos |

> ✅ **Cobertura**: ~100% de todo texto visível ao jogador (diálogos, livros, itens, magias, UI, nomes de lugares, NPCs, criaturas, classes, raças, skills).

---

## 📦 Download Rápido (Recomendado)

Baixe o pacote pronto para uso:

👉 **[Releases - morrowind-ptbr-translation.rar](https://github.com/miguelaugustt/morrowind-ptbr-translation/releases)**

O `.rar` contém:
```
morrowind-ptbr-translation/
├── apply_all.py           # Aplicador principal
├── esm_roundtrip.py       # Parser ESM (necessário)
├── all_translations.json  # Banco completo de traduções (~65k)
├── cell_translations.json # Traduções de células (backup)
├── INSTRUCOES.txt         # Este passo a passo
└── README.md              # Este arquivo
```

---

## 🚀 Passo a Passo — Como Aplicar

### 1. Requisitos
- **Python 3.8+** instalado ([python.org](https://python.org/downloads/))
- Morrowind instalado via **Steam** (caminho padrão detectado automaticamente)
- **Backup dos saves** recomendado

### 2. Extrair o pacote
```
Extraia o .rar para uma pasta, ex: C:\MorrowindPTBR\
```

### 3. Rodar o aplicador
```cmd
cd C:\MorrowindPTBR
python apply_all.py
```

**O que acontece:**
- Detecta automaticamente: `C:\Program Files (x86)\Steam\steamapps\common\Morrowind\Data Files`
- Cria backups: `Morrowind.esm.bak`, `Tribunal.esm.bak`, `Bloodmoon.esm.bak`
- Aplica **todas** as ~65.000 traduções
- Mostra estatísticas no final

### 4. Verificar no jogo
- Abra o Morrowind
- Crie novo personagem → textos de criação (raça, classe, signo) em PT-BR
- Diálogos, livros, inventário, magias, mapa → tudo em português

### 5. Reverter (se necessário)
```cmd
# Apague os ESMs modificados e renomeie os .bak:
ren Morrowind.esm.bak Morrowind.esm
ren Tribunal.esm.bak Tribunal.esm
ren Bloodmoon.esm.bak Bloodmoon.esm
```

---

## ⚙️ Para Desenvolvedores / Build Próprio

Se quiser regenerar do zero ou contribuir:

```bash
git clone https://github.com/miguelaugustt/morrowind-ptbr-translation.git
cd morrowind-ptbr-translation

# 1. Gerar traduções por dicionário (termos técnicos, nomes próprios)
python translate_all.py

# 2. Traduzir o restante via Google Translate (leva 3-4h, rate limit 5 req/s)
pip install deep-translator
python translate_google_rate_limited.py

# 3. Aplicar aos ESMs
python apply_all.py
```

### Scripts incluídos
| Script | Função |
|--------|--------|
| `esm_roundtrip.py` | Parser/serializer ESM lossless (base de tudo) |
| `apply_all.py` | **Aplicador principal** — aplica TODOS record types |
| `apply_cells.py` | Aplicador só de células (legado, já incluso no apply_all) |
| `translate_all.py` | Gera traduções por dicionário interno |
| `translate_google_rate_limited.py` | Traduz resto via Google (com retry, resume, rate limit) |
| `extract_all_text.py` | Extrai catálogo completo de textos por tipo |

---

## 🔧 Detalhes Técnicos

- **Encoding**: `cp1252` (Windows-1252) — obrigatório para engine do Morrowind
- **Parser**: Round-trip lossless — mantém estrutura byte-a-byte do ESM original
- **Backups**: Automáticos (`.bak`) antes de qualquer escrita
- **Idempotente**: Rodar 2x não duplica traduções
- **Rate limit Google**: 5 req/s — script respeita e faz retry exponencial

---

## 📁 Estrutura dos Arquivos de Tradução

```
translations/
├── all_translations.json     # MASTER — todas as ~65k traduções
├── trans_INFO_NAME.json      # Diálogos (26.757)
├── trans_BOOK_TEXT.json      # Livros (1.829)
├── trans_CELL_NAME.json      # Células (10.962)
├── trans_NPC__FNAM.json      # NPCs (5.419)
├── trans_SPEL_FNAM.json      # Feitiços (2.052)
├── ... (um arquivo por tipo/campo)
```

O `apply_all.py` lê direto do `all_translations.json`.

---

## ❓ Problemas Comuns

| Problema | Solução |
|----------|---------|
| "Python não encontrado" | Instale Python 3.8+ e marque "Add to PATH" |
| "Permission denied" | Rode terminal como Administrador |
| "Arquivo em uso" | Feche Morrowind / OpenMW / Construction Set |
| Textos não aparecem | Verifique se extraiu na pasta certa e rodou `apply_all.py` |
| Quer usar OpenMW | Funciona igual — aponte para pasta `Data Files` do OpenMW |

---

## 🤝 Contribuindo

1. Fork o repo
2. Melhore traduções em `all_translations.json` (edição manual)
3. Ou ajuste dicionário em `translate_all.py`
4. Pull Request

Traduções de diálogos/livros longos: edite direto no JSON ou use o script de extração para revisar em planilha.

---

## 📜 Licença

Uso livre para fins não-comerciais. Assets do Morrowind © Bethesda Softworks.
Este projeto é apenas arquivo de tradução (patch de strings), não distribui arquivos do jogo.

---

## 💬 Suporte / Comunidade

- Issues: [GitHub Issues](https://github.com/miguelaugustt/morrowind-ptbr-translation/issues)
- Discussões: [GitHub Discussions](https://github.com/miguelaugustt/morrowind-ptbr-translation/discussions)

---

**Feito para a comunidade brasileira de Morrowind. Bom jogo! 🎮**