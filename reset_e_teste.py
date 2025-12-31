"""
teste_melhorias.py - Testa se o algoritmo está gerando melhorias
"""

from data_manager import CarregadorDados
from optimizer import OtimizadorSalas, EstatisticasSolucao

def teste_rapido():
    """Executa um teste rápido para verificar melhorias"""
    
    print("="*70)
    print("🧪 TESTE DE MELHORIAS DO ALGORITMO")
    print("="*70)
    print()
    
    # Carrega dados
    print("📥 Carregando dados...")
    salas, laboratorios, disciplinas = CarregadorDados.carregar_todos_dados()
    
    print(f"   Salas: {len(salas)}")
    print(f"   Laboratórios: {len(laboratorios)}")
    print(f"   Disciplinas: {len(disciplinas)}")
    
    # Calcula total de alocações esperadas
    total_esperado = sum(len(d.dias_semana) * len(d.horarios) for d in disciplinas)
    print(f"   Total de alocações esperadas: {total_esperado}\n")
    
    # Cria otimizador
    print("🔧 Criando otimizador...")
    otimizador = OtimizadorSalas(salas, laboratorios, disciplinas)
    
    # Teste com parâmetros moderados
    print("\n🚀 Executando otimização de teste...")
    print("   (5000 iterações para teste rápido)\n")
    
    solucao = otimizador.simulated_annealing(
        temperatura_inicial=5000,
        temperatura_final=0.1,
        taxa_resfriamento=0.98,
        max_iteracoes=5000,
        verbose=True
    )
    
    # Análise dos resultados
    print("\n" + "="*70)
    print("📊 ANÁLISE DOS RESULTADOS")
    print("="*70)
    
    stats = EstatisticasSolucao(solucao)
    
    print(f"\n✅ Alocações:")
    print(f"   Total: {stats.total_alocacoes}")
    print(f"   Válidas: {stats.alocacoes_validas} ({stats.alocacoes_validas/stats.total_alocacoes*100:.1f}%)")
    print(f"   Inválidas: {stats.alocacoes_invalidas}")
    
    print(f"\n⚠️  Problemas:")
    print(f"   Conflitos: {stats.conflitos}")
    
    print(f"\n📈 Histórico de custos:")
    print(f"   Custo inicial: {otimizador.historico_custos[0]:.2f}")
    print(f"   Custo final: {otimizador.melhor_custo:.2f}")
    print(f"   Melhorias registradas: {len([c for i, c in enumerate(otimizador.historico_custos[1:], 1) if c < otimizador.historico_custos[i-1]])}")
    
    melhoria_total = ((otimizador.historico_custos[0] - otimizador.melhor_custo) / otimizador.historico_custos[0]) * 100
    print(f"   Melhoria total: {melhoria_total:.1f}%")
    
    # Diagnóstico
    print(f"\n🔍 DIAGNÓSTICO:")
    
    if stats.alocacoes_invalidas > stats.total_alocacoes * 0.3:
        print(f"   ⚠️  CRÍTICO: {stats.alocacoes_invalidas/stats.total_alocacoes*100:.1f}% de alocações inválidas")
        print(f"   💡 Possíveis causas:")
        print(f"      • Capacidade insuficiente das salas/laboratórios")
        print(f"      • Falta de laboratórios de tipos específicos")
        print(f"      • Muitas disciplinas para poucos recursos")
        
        # Analisa capacidades
        cap_salas = sum(s.capacidade_maxima for s in salas)
        cap_labs = sum(l.capacidade_maxima for l in laboratorios)
        demanda_teoricas = sum(d.quantidade_alunos * len(d.dias_semana) * len(d.horarios) 
                              for d in disciplinas if d.eh_teorica)
        demanda_praticas = sum(d.quantidade_alunos * len(d.dias_semana) * len(d.horarios) 
                              for d in disciplinas if not d.eh_teorica)
        
        print(f"\n   📊 Análise de capacidade:")
        print(f"      Capacidade total salas: {cap_salas}")
        print(f"      Demanda teóricas (total): {demanda_teoricas}")
        print(f"      Capacidade total labs: {cap_labs}")
        print(f"      Demanda práticas (total): {demanda_praticas}")
    
    if melhoria_total < 5:
        print(f"   ⚠️  Poucas melhorias encontradas ({melhoria_total:.1f}%)")
        print(f"   💡 Sugestões:")
        print(f"      • Aumentar temperatura inicial (>10000)")
        print(f"      • Aumentar número de iterações (>50000)")
        print(f"      • Verificar se solução inicial já está boa")
    else:
        print(f"   ✅ Algoritmo está melhorando! ({melhoria_total:.1f}% de melhoria)")
    
    if stats.conflitos > 0:
        print(f"   ⚠️  Ainda existem {stats.conflitos} conflitos")
    else:
        print(f"   ✅ Nenhum conflito detectado!")
    
    print("\n" + "="*70)
    print("✅ Teste concluído!")
    print("="*70)
    
    # Recomendações
    if stats.alocacoes_invalidas > 0:
        print("\n💡 RECOMENDAÇÕES:")
        print("   Para melhor resultado, execute:")
        print("   python main.py --otimizar --temp-inicial 10000 --iteracoes 50000")

if __name__ == "__main__":
    try:
        teste_rapido()
    except KeyboardInterrupt:
        print("\n\n⏹️  Teste interrompido pelo usuário.")
    except Exception as e:
        print(f"\n❌ Erro durante teste: {e}")
        import traceback
        traceback.print_exc()