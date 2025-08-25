#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🗂️ ORGANIZADOR AUTOMÁTICO DE ARQUIVOS DOWNLOADS

Este script organiza automaticamente arquivos soltos na pasta Downloads,
categorizando-os por tipo (imagens, vídeos, documentos, etc.) em subpastas
dentro de uma pasta principal chamada "Outros".

🛡️ CARACTERÍSTICAS DE SEGURANÇA:
- Só mexe em arquivos SOLTOS na raiz da pasta Downloads
- NUNCA toca em arquivos que já estão dentro de outras pastas
- Modo simulação para testar antes de executar
- Confirmação obrigatória antes de mover arquivos
- Tratamento de conflitos de nomes automaticamente

📁 ESTRUTURA CRIADA:
Downloads/
└── Outros/
    ├── Imagens/
    ├── Videos/
    ├── Audios/
    ├── Documentos/
    ├── Planilhas/
    ├── Apresentacoes/
    ├── Arquivos/
    ├── Executaveis/
    ├── Codigo/
    └── Outros/

Autor: Projeto de Automação Python
Versão: 2.0
Data: 2024
"""

import os
import shutil
from pathlib import Path
import time
from typing import Dict, List, Tuple, Optional


class DownloadsOrganizer:
    """
    🗂️ Classe principal para organização automática de arquivos Downloads
    
    Esta classe implementa um sistema seguro de organização que:
    - Categoriza arquivos por extensão
    - Move apenas arquivos soltos (não toca em pastas existentes)
    - Cria estrutura organizada de subpastas
    - Oferece modo simulação para testes
    """
    
    def __init__(self, downloads_path: Optional[str] = None):
        """
        🚀 Inicializa o organizador de arquivos
        
        Args:
            downloads_path (str, optional): Caminho customizado para Downloads.
                                          Se None, usa a pasta Downloads do usuário.
        """
        # 📍 Define o caminho da pasta Downloads
        if downloads_path is None:
            # Usa a pasta Downloads padrão do sistema operacional
            self.downloads_path = Path.home() / "Downloads"
        else:
            # Usa caminho customizado fornecido pelo usuário
            self.downloads_path = Path(downloads_path)
        
        # 📂 Dicionário de categorias e suas extensões de arquivo
        # Cada categoria agrupa extensões relacionadas para organização lógica
        self.file_categories = {
            # 🖼️ Arquivos de imagem - formatos mais comuns
            'Imagens': {
                '.jpg', '.jpeg', '.png', '.gif', '.bmp', 
                '.tiff', '.svg', '.webp', '.ico', '.heic'
            },
            
            # 🎬 Arquivos de vídeo - formatos populares
            'Videos': {
                '.mp4', '.avi', '.mkv', '.mov', '.wmv', 
                '.flv', '.webm', '.m4v', '.3gp', '.mpg', '.mpeg'
            },
            
            # 🎵 Arquivos de áudio - formatos de música e som
            'Audios': {
                '.mp3', '.wav', '.flac', '.aac', '.ogg', 
                '.wma', '.m4a', '.opus'
            },
            
            # 📄 Documentos de texto - formatos de escritório
            'Documentos': {
                '.pdf', '.doc', '.docx', '.txt', '.rtf', 
                '.odt', '.pages', '.epub'
            },
            
            # 📊 Planilhas - formatos de dados tabulares
            'Planilhas': {
                '.xlsx', '.xls', '.csv', '.ods', '.numbers'
            },
            
            # 📽️ Apresentações - slides e apresentações
            'Apresentacoes': {
                '.ppt', '.pptx', '.odp', '.key'
            },
            
            # 🗜️ Arquivos compactados - formatos de compressão
            'Arquivos': {
                '.zip', '.rar', '.7z', '.tar', '.gz', 
                '.bz2', '.xz', '.iso'
            },
            
            # ⚙️ Arquivos executáveis - programas e instaladores
            'Executaveis': {
                '.exe', '.msi', '.deb', '.rpm', '.dmg', 
                '.pkg', '.app', '.appx'
            },
            
            # 💻 Código fonte - linguagens de programação
            'Codigo': {
                '.py', '.js', '.html', '.css', '.php', '.java', 
                '.cpp', '.c', '.sql', '.json', '.xml', '.yaml', 
                '.yml', '.md', '.ts', '.jsx', '.tsx', '.vue', 
                '.go', '.rs', '.rb', '.swift', '.kt'
            }
        }
    
    def get_file_category(self, file_extension: str) -> str:
        """
        🏷️ Determina a categoria de um arquivo baseada em sua extensão
        
        Args:
            file_extension (str): Extensão do arquivo (ex: '.pdf', '.jpg')
            
        Returns:
            str: Nome da categoria ('Imagens', 'Videos', etc.) ou 'Outros'
        """
        # Converte para minúsculo para comparação case-insensitive
        file_extension = file_extension.lower()
        
        # 🔍 Procura a extensão em todas as categorias
        for category, extensions in self.file_categories.items():
            if file_extension in extensions:
                return category
        
        # 📦 Se não encontrou categoria específica, vai para 'Outros'
        return 'Outros'
    
    def get_loose_files(self) -> List[Path]:
        """
        🔍 Encontra APENAS arquivos soltos na RAIZ da pasta Downloads
        
        IMPORTANTE: Esta função implementa a principal proteção do sistema.
        Ela NUNCA mexe em arquivos que estão dentro de outras pastas!
        
        Returns:
            List[Path]: Lista de arquivos soltos encontrados na raiz
        """
        loose_files = []
        folders_found = []
        
        try:
            print(f"🔍 Verificando APENAS arquivos soltos em: {self.downloads_path}")
            print("🛡️  GARANTIA: Não mexerei em arquivos dentro de pastas!")
            print("-" * 50)
            
            # 📂 Itera por todos os itens na pasta Downloads
            for item in self.downloads_path.iterdir():
                
                # 📁 Se é uma PASTA, apenas registra mas NÃO mexe nela
                if item.is_dir():
                    folders_found.append(item.name)
                    print(f"📁 PASTA IGNORADA (não mexerei): {item.name}")
                
                # 📄 Se é um ARQUIVO na raiz, adiciona à lista para organização
                elif item.is_file():
                    # ✅ Verificação extra: confirma que está realmente na raiz
                    if item.parent == self.downloads_path:
                        loose_files.append(item)
                        print(f"📄 Arquivo solto encontrado: {item.name}")
                    else:
                        # 🚫 Proteção adicional: ignora se não estiver na raiz
                        print(f"🚫 Arquivo ignorado (não está na raiz): {item}")
            
            # 📊 Exibe resumo da análise
            print("-" * 50)
            print(f"✅ RESUMO SEGURO:")
            print(f"   📄 Arquivos soltos (vou organizar): {len(loose_files)}")
            print(f"   📁 Pastas encontradas (NÃO mexerei): {len(folders_found)}")
            
            # 📋 Lista algumas pastas encontradas para informação
            if folders_found:
                print(f"   🛡️  Pastas que serão IGNORADAS: {', '.join(folders_found[:5])}")
                if len(folders_found) > 5:
                    print(f"      ... e mais {len(folders_found) - 5} pasta(s)")
            
        except PermissionError:
            print(f"❌ Erro: Sem permissão para acessar {self.downloads_path}")
            return []
        except FileNotFoundError:
            print(f"❌ Erro: Pasta {self.downloads_path} não encontrada")
            return []
        
        return loose_files
    
    def create_category_folder(self, category: str) -> Path:
        """
        📁 Cria pasta para a categoria dentro da estrutura 'Outros'
        
        A estrutura criada é: Downloads/Outros/[Categoria]/
        Isso mantém a organização e evita conflitos com pastas existentes.
        
        Args:
            category (str): Nome da categoria ('Imagens', 'Videos', etc.)
            
        Returns:
            Path: Caminho para a pasta da categoria criada
        """
        # 🏠 Primeiro cria a pasta principal 'Outros' se não existir
        outros_path = self.downloads_path / "Outros"
        if not outros_path.exists():
            print(f"📁 Criando pasta principal: Outros")
            outros_path.mkdir(exist_ok=True)
        
        # 📂 Depois cria a categoria específica dentro de 'Outros'
        category_path = outros_path / category
        
        # ✅ Verifica se a pasta já existe
        if category_path.exists():
            print(f"📁 Pasta 'Outros/{category}' já existe - usando ela")
        else:
            print(f"📁 Criando nova pasta: Outros/{category}")
            
        # 🛠️ Cria a pasta (exist_ok=True evita erro se já existir)
        category_path.mkdir(exist_ok=True)
        return category_path
    
    def move_file(self, file_path: Path, destination_folder: Path) -> Tuple[bool, str]:
        """
        📦 Move um arquivo para a pasta de destino com tratamento de conflitos
        
        Se já existir um arquivo com o mesmo nome no destino,
        adiciona numeração automática (arquivo_1.ext, arquivo_2.ext, etc.)
        
        Args:
            file_path (Path): Caminho do arquivo a ser movido
            destination_folder (Path): Pasta de destino
            
        Returns:
            Tuple[bool, str]: (sucesso, caminho_final_ou_erro)
        """
        try:
            # 🎯 Define o caminho de destino inicial
            destination_path = destination_folder / file_path.name
            
            # 🔄 Se arquivo já existe no destino, adiciona numeração
            counter = 1
            original_destination = destination_path
            
            while destination_path.exists():
                # 📝 Separa nome e extensão para adicionar contador
                name_part = original_destination.stem  # nome sem extensão
                extension = original_destination.suffix  # .ext
                
                # 🔢 Cria novo nome com contador
                destination_path = destination_folder / f"{name_part}_{counter}{extension}"
                counter += 1
            
            # 🚚 Move o arquivo para o destino final
            shutil.move(str(file_path), str(destination_path))
            return True, str(destination_path)
            
        except Exception as e:
            # ❌ Retorna erro se algo deu errado
            return False, str(e)
    
    def analyze_downloads(self) -> Dict[str, List[Path]]:
        """
        📊 Analisa APENAS os arquivos soltos na raiz da pasta Downloads
        
        Gera um relatório detalhado dos arquivos encontrados,
        agrupados por categoria, sem mover nada ainda.
        
        Returns:
            Dict[str, List[Path]]: Dicionário com categorias e listas de arquivos
        """
        print(f"🔍 Analisando pasta: {self.downloads_path}")
        print("🛡️  MODO SUPER SEGURO - Só mexerei em arquivos soltos!")
        print("=" * 60)
        
        # 📋 Obtém lista de arquivos soltos (proteção principal)
        loose_files = self.get_loose_files()
        
        # ✅ Se não há arquivos soltos, não há nada para fazer
        if not loose_files:
            print("✅ Nenhum arquivo solto encontrado na RAIZ da pasta Downloads!")
            print("🎯 Todos seus arquivos já estão organizados em pastas!")
            return {}
        
        # 📂 Agrupa arquivos por categoria
        files_by_category = {}
        
        for file_path in loose_files:
            # 🛡️ Dupla verificação de segurança
            if file_path.parent != self.downloads_path:
                print(f"🚫 PULANDO arquivo que não está na raiz: {file_path}")
                continue
            
            # 🏷️ Determina categoria baseada na extensão
            category = self.get_file_category(file_path.suffix)
            
            # 📝 Adiciona à lista da categoria
            if category not in files_by_category:
                files_by_category[category] = []
            files_by_category[category].append(file_path)
        
        # 📊 Gera relatório detalhado
        print(f"📊 RELATÓRIO SEGURO DE ANÁLISE:")
        print(f"🎯 Arquivos soltos na RAIZ que posso organizar: {len(loose_files)}")
        print("-" * 40)
        
        # 📋 Lista cada categoria com exemplos
        for category, files in files_by_category.items():
            print(f"📁 Outros/{category}: {len(files)} arquivo(s)")
            
            # 👀 Mostra até 3 exemplos de arquivos
            for file_path in files[:3]:
                print(f"   • {file_path.name}")
            
            # ➕ Indica se há mais arquivos
            if len(files) > 3:
                print(f"   • ... e mais {len(files) - 3} arquivo(s)")
            print()
        
        return files_by_category
    
    def organize_files(self, dry_run: bool = False) -> None:
        """
        📦 Organiza os arquivos movendo-os para suas respectivas categorias
        
        Args:
            dry_run (bool): Se True, apenas simula sem mover arquivos reais
        """
        # 📊 Primeiro analisa os arquivos disponíveis
        files_by_category = self.analyze_downloads()
        
        # ✅ Se não há arquivos para organizar, termina aqui
        if not files_by_category:
            return
        
        # 🧪 Indica se é simulação ou execução real
        if dry_run:
            print("🧪 MODO SIMULAÇÃO - Nenhum arquivo será movido")
        else:
            print("📦 INICIANDO ORGANIZAÇÃO DOS ARQUIVOS...")
        
        print("=" * 60)
        
        # 📈 Contadores para estatísticas
        moved_count = 0
        error_count = 0
        
        # 🔄 Processa cada categoria
        for category, files in files_by_category.items():
            
            # 📁 Cria pasta da categoria (apenas se não for simulação)
            if not dry_run:
                category_folder = self.create_category_folder(category)
            
            print(f"📁 Processando categoria: Outros/{category}")
            
            # 📄 Processa cada arquivo da categoria
            for file_path in files:
                if dry_run:
                    # 🧪 Modo simulação: apenas mostra o que faria
                    print(f"   ➡️  {file_path.name} → Outros/{category}/")
                else:
                    # 🚚 Modo real: move o arquivo
                    success, result = self.move_file(file_path, category_folder)
                    
                    if success:
                        print(f"   ✅ {file_path.name} → Outros/{category}/")
                        moved_count += 1
                    else:
                        print(f"   ❌ Erro ao mover {file_path.name}: {result}")
                        error_count += 1
            print()
        
        # 📊 Relatório final (apenas para execução real)
        if not dry_run:
            print("=" * 60)
            print(f"✅ Organização concluída!")
            print(f"📈 Arquivos movidos: {moved_count}")
            if error_count > 0:
                print(f"❌ Erros: {error_count}")


def main():
    """
    🚀 Função principal - Interface de usuário do organizador
    
    Apresenta um menu interativo com opções seguras:
    1. Analisar arquivos (apenas visualizar)
    2. Simular organização (testar sem mover)
    3. Organizar arquivos (executar com confirmação)
    4. Sair
    """
    print("🗂️  ORGANIZADOR SUPER SEGURO DE DOWNLOADS")
    print("🛡️  GARANTIA: SÓ MEXE EM ARQUIVOS SOLTOS!")
    print("=" * 60)
    
    # 🏗️ Cria instância do organizador
    organizer = DownloadsOrganizer()
    
    # ✅ Verifica se a pasta Downloads existe
    if not organizer.downloads_path.exists():
        print(f"❌ Pasta Downloads não encontrada em: {organizer.downloads_path}")
        print("💡 Dica: Verifique se o caminho está correto ou crie a pasta")
        return
    
    # 📍 Mostra informações do sistema
    print(f"📍 Pasta que será analisada: {organizer.downloads_path}")
    print("🛡️  PROTEÇÕES ATIVAS:")
    print("   ✅ Só mexe em arquivos na RAIZ da pasta Downloads")
    print("   ✅ NUNCA mexe em arquivos dentro de outras pastas")
    print("   ✅ Modo simulação disponível para testar")
    print("   ✅ Confirmação obrigatória antes de mover")
    print("   ✅ Tratamento automático de conflitos de nomes")
    print()
    
    # 🔄 Loop principal do menu
    while True:
        print("\n📋 OPÇÕES SEGURAS:")
        print("1 - 🔍 Analisar arquivos soltos (apenas visualizar)")
        print("2 - 🧪 Simular organização (não move nada)")
        print("3 - 📦 Organizar arquivos (MOVE apenas arquivos soltos)")
        print("4 - 🚪 Sair")
        
        # 📝 Recebe escolha do usuário
        escolha = input("\n🔸 Digite sua opção (1-4): ").strip()
        
        if escolha == '1':
            # 🔍 Opção 1: Apenas analisar e mostrar relatório
            print("\n🔍 ANALISANDO ARQUIVOS...")
            organizer.analyze_downloads()
            
        elif escolha == '2':
            # 🧪 Opção 2: Simular organização sem mover nada
            print("\n🧪 MODO SIMULAÇÃO - Testando sem mover nada...")
            organizer.organize_files(dry_run=True)
            
        elif escolha == '3':
            # 📦 Opção 3: Organizar arquivos reais (com confirmação)
            print("\n⚠️  ÚLTIMA CONFIRMAÇÃO:")
            print("🎯 Vou mover APENAS arquivos soltos da raiz do Downloads")
            print("🛡️  NÃO vou mexer em arquivos dentro de pastas")
            print("📁 Arquivos serão organizados em pastas por tipo")
            print("🔄 Conflitos de nomes serão resolvidos automaticamente")
            
            # 🔐 Confirmação de segurança
            confirma = input("\n✋ Digite 'CONFIRMO' para prosseguir: ").strip().upper()
            
            if confirma == 'CONFIRMO':
                print("\n🚀 INICIANDO ORGANIZAÇÃO...")
                organizer.organize_files(dry_run=False)
            else:
                print("❌ Operação cancelada - seus arquivos estão seguros!")
                
        elif escolha == '4':
            # 🚪 Opção 4: Sair do programa
            print("👋 Até logo! Seus arquivos estão seguros!")
            print("💡 Dica: Execute novamente sempre que precisar organizar")
            break
            
        else:
            # ❌ Opção inválida
            print("❌ Opção inválida! Por favor, digite um número de 1 a 4.")
        
        # ⏸️ Pausa para o usuário ler os resultados
        input("\n⏸️  Pressione Enter para continuar...")


# 🎯 Ponto de entrada do programa
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Programa interrompido pelo usuário. Até logo!")
    except Exception as e:
        print(f"\n❌ Erro inesperado: {e}")
        print("💡 Por favor, reporte este erro se persistir")