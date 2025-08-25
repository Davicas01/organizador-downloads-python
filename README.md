# 🗂️ Organizador Automático de Downloads

> **Um script Python inteligente e seguro para organizar automaticamente seus arquivos da pasta Downloads**

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Stable-brightgreen.svg)

## 📋 Sobre o Projeto

O **Organizador Automático de Downloads** é uma ferramenta de automação Python que resolve um problema comum: a bagunça na pasta Downloads! 🤯

Este script categoriza automaticamente seus arquivos soltos por tipo (imagens, vídeos, documentos, etc.) criando uma estrutura organizada e limpa, **sem nunca mexer em arquivos que já estão organizados em pastas**.

### 🎯 Problema que Resolve

- ✅ Pasta Downloads sempre bagunçada com arquivos soltos
- ✅ Dificuldade para encontrar arquivos específicos
- ✅ Perda de tempo organizando manualmente
- ✅ Medo de mexer em arquivos importantes

## 🛡️ Características de Segurança

### **SUPER SEGURO** - Principais Proteções:

- 🔒 **Só mexe em arquivos SOLTOS** na raiz da pasta Downloads
- 🚫 **NUNCA toca** em arquivos dentro de outras pastas
- 🧪 **Modo simulação** para testar antes de executar
- ✋ **Confirmação obrigatória** antes de mover qualquer arquivo
- 🔄 **Tratamento automático** de conflitos de nomes
- 📊 **Relatórios detalhados** de tudo que será feito

## 📁 Estrutura Criada

O script organiza seus arquivos na seguinte estrutura:

```
Downloads/
└── Outros/
    ├── 🖼️ Imagens/          # .jpg, .png, .gif, .svg, etc.
    ├── 🎬 Videos/           # .mp4, .avi, .mkv, .mov, etc.
    ├── 🎵 Audios/           # .mp3, .wav, .flac, .aac, etc.
    ├── 📄 Documentos/       # .pdf, .doc, .txt, .epub, etc.
    ├── 📊 Planilhas/        # .xlsx, .csv, .ods, etc.
    ├── 📽️ Apresentacoes/    # .ppt, .pptx, .key, etc.
    ├── 🗜️ Arquivos/         # .zip, .rar, .7z, .tar, etc.
    ├── ⚙️ Executaveis/      # .exe, .msi, .deb, .dmg, etc.
    ├── 💻 Codigo/           # .py, .js, .html, .css, etc.
    └── 📦 Outros/           # Arquivos não categorizados
```

## 🚀 Como Usar

### Pré-requisitos

- Python 3.7 ou superior
- Sistema operacional: Windows, macOS ou Linux

### Instalação

1. **Clone ou baixe o projeto:**
   ```bash
   git clone https://github.com/seu-usuario/organizador-downloads.git
   cd organizador-downloads
   ```

2. **Execute o script:**
   ```bash
   python "Organizador De Arquivos- Py.py"
   ```

### 📋 Menu de Opções

O programa oferece 4 opções seguras:

#### 1. 🔍 **Analisar Arquivos** (Recomendado primeiro)
- Apenas **visualiza** os arquivos soltos
- Mostra **relatório detalhado** do que seria organizado
- **Não move nada** - totalmente seguro

#### 2. 🧪 **Simular Organização** (Teste antes de executar)
- **Simula** todo o processo de organização
- Mostra exatamente **onde cada arquivo iria**
- **Não move nada** - perfeito para testar

#### 3. 📦 **Organizar Arquivos** (Execução real)
- **Move os arquivos** para suas respectivas pastas
- Requer **confirmação explícita** digitando "CONFIRMO"
- Mostra **progresso em tempo real**

#### 4. 🚪 **Sair**
- Encerra o programa com segurança

## 📊 Categorias Suportadas

### 🖼️ **Imagens**
`.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.tiff`, `.svg`, `.webp`, `.ico`, `.heic`

### 🎬 **Vídeos**
`.mp4`, `.avi`, `.mkv`, `.mov`, `.wmv`, `.flv`, `.webm`, `.m4v`, `.3gp`, `.mpg`, `.mpeg`

### 🎵 **Áudios**
`.mp3`, `.wav`, `.flac`, `.aac`, `.ogg`, `.wma`, `.m4a`, `.opus`

### 📄 **Documentos**
`.pdf`, `.doc`, `.docx`, `.txt`, `.rtf`, `.odt`, `.pages`, `.epub`

### 📊 **Planilhas**
`.xlsx`, `.xls`, `.csv`, `.ods`, `.numbers`

### 📽️ **Apresentações**
`.ppt`, `.pptx`, `.odp`, `.key`

### 🗜️ **Arquivos Compactados**
`.zip`, `.rar`, `.7z`, `.tar`, `.gz`, `.bz2`, `.xz`, `.iso`

### ⚙️ **Executáveis**
`.exe`, `.msi`, `.deb`, `.rpm`, `.dmg`, `.pkg`, `.app`, `.appx`

### 💻 **Código Fonte**
`.py`, `.js`, `.html`, `.css`, `.php`, `.java`, `.cpp`, `.c`, `.sql`, `.json`, `.xml`, `.yaml`, `.yml`, `.md`, `.ts`, `.jsx`, `.tsx`, `.vue`, `.go`, `.rs`, `.rb`, `.swift`, `.kt`

## 🔧 Funcionalidades Avançadas

### 🔄 **Resolução de Conflitos**
Se já existir um arquivo com o mesmo nome no destino:
- `documento.pdf` → `documento_1.pdf`
- `imagem.jpg` → `imagem_1.jpg`
- E assim por diante...

### 📊 **Relatórios Detalhados**
- Quantidade de arquivos por categoria
- Lista de arquivos que serão movidos
- Estatísticas de sucesso/erro
- Pastas que serão ignoradas

### 🛡️ **Proteções Múltiplas**
- Verificação dupla de localização dos arquivos
- Tratamento de erros de permissão
- Backup automático de informações

## 💡 Exemplos de Uso

### Cenário 1: Primeira Execução
```bash
# 1. Execute o programa
python "Organizador De Arquivos- Py.py"

# 2. Escolha opção 1 para analisar
# 3. Veja o relatório de arquivos encontrados
# 4. Escolha opção 2 para simular
# 5. Se estiver satisfeito, escolha opção 3
```

### Cenário 2: Uso Regular
```bash
# Para uso diário, pode ir direto para:
# Opção 1 (analisar) → Opção 3 (organizar)
```

## 🤝 Contribuindo

Contribuições são bem-vindas! Para contribuir:

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 🐛 Reportar Bugs

Encontrou um bug? Abra uma [issue](https://github.com/seu-usuario/organizador-downloads/issues) com:
- Descrição do problema
- Passos para reproduzir
- Sistema operacional
- Versão do Python

## 💬 FAQ

### ❓ **O script vai mexer em arquivos dentro de pastas?**
**Não!** O script tem proteções múltiplas e só mexe em arquivos soltos na raiz da pasta Downloads.

### ❓ **E se eu tiver arquivos importantes soltos?**
Use primeiro a opção "Analisar" e depois "Simular" para ver exatamente o que aconteceria.

### ❓ **Posso personalizar as categorias?**
Sim! Edite o dicionário `file_categories` no código para adicionar/remover extensões.

### ❓ **Funciona em outros sistemas além do Windows?**
Sim! Funciona em Windows, macOS e Linux.

### ❓ **E se der erro durante a execução?**
O script tem tratamento de erros e mostra relatórios detalhados. Arquivos que não puderam ser movidos ficam no local original.

---

## 🌟 **Gostou do projeto?**

- ⭐ Dê uma estrela no repositório
- 🔄 Compartilhe com seus amigos
- 🐛 Reporte bugs ou sugira melhorias
- 🤝 Contribua com código

---

**Feito com ❤️ para manter sua pasta Downloads sempre organizada!**

*Projeto de Automação Python - 2024*