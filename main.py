"""
main.py - Aplicação principal do sistema de alocação de salas
"""

import sys
import os
import time
from typing import List, Optional
import argparse

# Importa os módulos do sistema
from models import Sala, Laboratorio, Disciplina, Alocacao
from data_manager import GeradorDados, CarregadorDados, validar_dados
from optimizer import OtimizadorSalas

def configurar_argumentos():
    """Configura os argumentos da linha de comando"""
    parser = argparse.ArgumentParser(
        description='Sistema de Alocação de Salas com Simulated Annealing',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos de uso:
  python main.py --gerar-dados              # Gera arquivos de exemplo
  python main.py --otimizar                 # Executa otimização com dados existentes
  python main.py --gerar-dados --otimizar   # Gera dados e otimiza em seguida
  python main.py --otimizar --temp-inicial 3000 --iteracoes 25000  # Otimização customizada
        """
    )
    
    # Ações principais
    parser.add_argument('--gerar-dados', action='store_true',
                        help='Gera arquivos de dados de exemplo')
    parser.add_argument('--otimizar', action='store_true',
                        help='Executa a otimização')
    parser.add_argument('--validar', action='store_true',
                        help='Apenas valida os dados sem otimizar')
    
    # Arquivos de entrada
    parser.add_argument('--salas', default='salas.json',
                        help='Arquivo JSON com dados das salas (padrão: salas.json)')
    parser.add_argument('--laboratorios', default='laboratorios.json',
                        help='Arquivo JSON com dados dos laboratórios (padrão: laboratorios.json)')
    parser.add_argument('--disciplinas', default='disciplinas.json',
                        help='Arquivo JSON com dados das disciplinas (padrão: disciplinas.json)')
    
    # Parâmetros de otimização
    parser.add_argument('--temp-inicial', type=float, default=10000,
                        help='Temperatura inicial do SA (padrão: 10000)')
    parser.add_argument('--temp-final', type=float, default=0.0001,
                        help='Temperatura final do SA (padrão: 0.0001)')
    parser.add_argument('--taxa-resfriamento', type=float, default=0.9985,
                        help='Taxa de resfriamento do SA (padrão: 0.9985)')
    parser.add_argument('--iteracoes', type=int, default=100000,
                        help='Número máximo de iterações (padrão: 100000)')
    
    # Saída
    parser.add_argument('--exportar', default='solucao_otimizada.json',
                        help='Arquivo para exportar a solução (padrão: solucao_otimizada.json)')
    parser.add_argument('--silencioso', action='store_true',
                        help='Execução silenciosa (menos logs)')
    
    return parser

def verificar_arquivos_existem(arquivos: List[str]) -> bool:
    """Verifica se todos os arquivos necessários existem"""
    arquivos_faltando = []
    for arquivo in arquivos:
        if not os.path.exists(arquivo):
            arquivos_faltando.append(arquivo)
    
    if arquivos_faltando:
        print("❌ Arquivos não encontrados:")
        for arquivo in arquivos_faltando:
            print(f"   • {arquivo}")
        return False
    
    return True

def executar_geracao_dados(args):
    """Executa a geração de arquivos de dados"""
    print("🏗️  GERANDO ARQUIVOS DE DADOS")
    print("=" * 50)
    
    try:
        GeradorDados.gerar_todos_arquivos()
        print("✅ Todos os arquivos foram gerados com sucesso!")
        return True
    except Exception as e:
        print(f"❌ Erro ao gerar dados: {e}")
        return False

def executar_validacao_dados(args):
    """Executa apenas a validação dos dados"""
    print("🔍 VALIDANDO DADOS")
    print("=" * 50)
    
    arquivos = [args.salas, args.laboratorios, args.disciplinas]
    if not verificar_arquivos_existem(arquivos):
        return False
    
    try:
        salas, laboratorios, disciplinas = CarregadorDados.carregar_todos_dados()
        return validar_dados(salas, laboratorios, disciplinas)
    except Exception as e:
        print(f"❌ Erro ao validar dados: {e}")
        return False

def executar_otimizacao(args):
    """Executa o processo completo de otimização"""
    print("\n🚀 SISTEMA DE ALOCAÇÃO DE SALAS - SIMULATED ANNEALING")
    print("=" * 70)
    
    # Verifica se os arquivos existem
    arquivos = [args.salas, args.laboratorios, args.disciplinas]
    if not verificar_arquivos_existem(arquivos):
        print("\n💡 Dica: Use --gerar-dados para criar arquivos de exemplo")
        return False
    
    try:
        # Marca tempo de início
        tempo_inicio = time.time()
        
        # Carrega os dados
        print("\n📥 Carregando dados dos arquivos...")
        salas, laboratorios, disciplinas = CarregadorDados.carregar_todos_dados()
        
        # Valida os dados
        print("\n🔍 Validando dados...")
        if not validar_dados(salas, laboratorios, disciplinas):
            print("\n❌ Dados inválidos. Corrija os problemas antes de continuar.")
            return False
        
        print("✅ Dados válidos! Prosseguindo com otimização...\n")
        
        # Exibe informações dos parâmetros
        if not args.silencioso:
            print("⚙️  PARÂMETROS DE OTIMIZAÇÃO:")
            print(f"   🌡️  Temperatura inicial: {args.temp_inicial}")
            print(f"   ❄️  Temperatura final: {args.temp_final}")
            print(f"   📉 Taxa de resfriamento: {args.taxa_resfriamento}")
            print(f"   🔄 Máximo de iterações: {args.iteracoes:,}")
            print()
        
        # Cria o otimizador
        otimizador = OtimizadorSalas(salas, laboratorios, disciplinas)
        
        # Executa a otimização
        print("🔥 INICIANDO OTIMIZAÇÃO...\n")
        melhor_solucao = otimizador.simulated_annealing(
            temperatura_inicial=args.temp_inicial,
            temperatura_final=args.temp_final,
            taxa_resfriamento=args.taxa_resfriamento,
            max_iteracoes=args.iteracoes,
            verbose=not args.silencioso
        )
        
        # Calcula tempo total
        tempo_total = time.time() - tempo_inicio
        
        # Exibe informações de desempenho
        print("\n" + "=" * 70)
        print("📊 INFORMAÇÕES DE DESEMPENHO")
        print("=" * 70)
        print(f"⏱️  Tempo total de execução: {tempo_total:.2f} segundos")
        print(f"💰 Custo da solução inicial: {otimizador.historico_custos[0]:.2f}")
        print(f"🎯 Custo da solução final: {otimizador.melhor_custo:.2f}")
        print(f"📈 Melhoria obtida: {((otimizador.historico_custos[0] - otimizador.melhor_custo) / otimizador.historico_custos[0] * 100):.1f}%")
        print(f"🔄 Total de iterações executadas: {len(otimizador.historico_custos):,}")
        
        # Exibe a solução
        if not args.silencioso:
            otimizador.imprimir_solucao(melhor_solucao)
        
        # Exporta a solução
        if args.exportar:
            print(f"\n💾 Exportando solução para {args.exportar}...")
            otimizador.exportar_solucao(melhor_solucao, args.exportar)
        
        return True
        
    except FileNotFoundError as e:
        print(f"❌ Arquivo não encontrado: {e}")
        return False
    except KeyboardInterrupt:
        print("\n\n⏹️  Otimização interrompida pelo usuário.")
        return False
    except Exception as e:
        print(f"❌ Erro durante a otimização: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Função principal"""
    parser = configurar_argumentos()
    
    # Verifica se está rodando em modo debug (sem argumentos)
    if len(sys.argv) == 1:
        print("🐛 Modo Debug/Desenvolvimento detectado")
        print("🚀 Executando otimização com configuração padrão...\n")
        
        # Cria argumentos padrão para debug
        args = argparse.Namespace(
            gerar_dados=False,
            otimizar=True,
            validar=False,
            salas='salas.json',
            laboratorios='laboratorios.json',
            disciplinas='disciplinas.json',
            temp_inicial=10000,
            temp_final=0.0001,
            taxa_resfriamento=0.9985,
            iteracoes=100000,
            exportar='solucao_otimizada.json',
            silencioso=False
        )
        
        # Verifica se precisa gerar dados
        if not all(os.path.exists(f) for f in ['salas.json', 'laboratorios.json', 'disciplinas.json']):
            print("📁 Arquivos de dados não encontrados. Gerando automaticamente...\n")
            args.gerar_dados = True
    else:
        args = parser.parse_args()
    
    # Se nenhuma ação foi especificada (após verificar debug), mostra ajuda
    if not any([args.gerar_dados, args.otimizar, args.validar]):
        print("🏫 SISTEMA DE ALOCAÇÃO DE SALAS")
        print("=" * 40)
        print("Nenhuma ação especificada.")
        print("\n💡 Exemplos de uso:")
        print("   python main.py --gerar-dados         # Gera dados de exemplo")
        print("   python main.py --otimizar            # Otimiza alocação")
        print("   python main.py --gerar-dados --otimizar  # Gera e otimiza")
        print("\nUse --help para ver todas as opções")
        sys.exit(0)
    
    sucesso = True
    
    # Executa geração de dados se solicitado
    if args.gerar_dados:
        sucesso = executar_geracao_dados(args)
        if not sucesso:
            sys.exit(1)
        print()  # Linha em branco
    
    # Executa validação se solicitado
    if args.validar and not args.otimizar:
        sucesso = executar_validacao_dados(args)
    
    # Executa otimização se solicitado
    if args.otimizar:
        sucesso = executar_otimizacao(args)
    
    if sucesso:
        print("\n" + "=" * 70)
        print("🎉 PROCESSO CONCLUÍDO COM SUCESSO!")
        print("=" * 70)
        sys.exit(0)
    else:
        print("\n" + "=" * 70)
        print("💥 PROCESSO FINALIZADO COM ERROS")
        print("=" * 70)
        sys.exit(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⏹️  Processo interrompido pelo usuário.")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Erro inesperado: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)