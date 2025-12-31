"""
optimizer.py - Implementação do algoritmo Simulated Annealing para alocação de salas
"""

import random
import math
import copy
import json
from typing import List, Dict, Optional, Set, Tuple
from models import Sala, Laboratorio, Disciplina, Alocacao

class EstatisticasSolucao:
    """Classe para armazenar estatísticas de uma solução"""
    
    def __init__(self, solucao: List[Alocacao]):
        self.total_alocacoes = len(solucao)
        self.alocacoes_validas = sum(1 for a in solucao if a.eh_valida())
        self.alocacoes_invalidas = self.total_alocacoes - self.alocacoes_validas
        self.conflitos = self._contar_conflitos(solucao)
        self.utilizacao_media = self._calcular_utilizacao_media(solucao)
        self.desperdicio_capacidade = self._calcular_desperdicio_total(solucao)
        self.disciplinas_atendidas = len(set(a.disciplina.id for a in solucao))
    
    def _contar_conflitos(self, solucao: List[Alocacao]) -> int:
        """Conta o número total de conflitos"""
        conflitos = 0
        for i, alocacao1 in enumerate(solucao):
            for alocacao2 in solucao[i+1:]:
                if alocacao1.tem_conflito_com(alocacao2):
                    conflitos += 1
        return conflitos
    
    def _calcular_utilizacao_media(self, solucao: List[Alocacao]) -> float:
        """Calcula a utilização média dos espaços"""
        if not solucao:
            return 0.0
        utilizacoes = [a.calcular_utilizacao() for a in solucao if a.eh_valida()]
        return sum(utilizacoes) / len(utilizacoes) if utilizacoes else 0.0
    
    def _calcular_desperdicio_total(self, solucao: List[Alocacao]) -> float:
        """Calcula o desperdício total de capacidade"""
        desperdicio = 0.0
        for alocacao in solucao:
            if alocacao.eh_valida():
                capacidade = alocacao.get_capacidade_local()
                uso = alocacao.disciplina.quantidade_alunos
                desperdicio += max(0, capacidade - uso)
        return desperdicio

class OtimizadorSalas:
    """Implementação do algoritmo Simulated Annealing para alocação de salas"""
    
    def __init__(self, salas: List[Sala], laboratorios: List[Laboratorio], disciplinas: List[Disciplina]):
        self.salas = salas
        self.laboratorios = laboratorios
        self.disciplinas = disciplinas
        self.melhor_solucao = None
        self.melhor_custo = float('inf')
        self.historico_custos = []
        
        # Cache para otimizações
        self._salas_por_capacidade = self._ordenar_salas_por_capacidade()
        self._labs_por_tipo = self._agrupar_labs_por_tipo()
    
    def _ordenar_salas_por_capacidade(self) -> List[Sala]:
        """Ordena salas por capacidade (menores primeiro para minimizar desperdício)"""
        return sorted(self.salas, key=lambda s: s.capacidade_maxima)
    
    def _agrupar_labs_por_tipo(self) -> Dict:
        """Agrupa laboratórios por tipo para busca eficiente"""
        grupos = {}
        for lab in self.laboratorios:
            if lab.tipo not in grupos:
                grupos[lab.tipo] = []
            grupos[lab.tipo].append(lab)
        
        # Ordena cada grupo por capacidade
        for tipo in grupos:
            grupos[tipo].sort(key=lambda l: l.capacidade_maxima)
        
        return grupos
    
    def gerar_solucao_inicial(self) -> List[Alocacao]:
        """Gera uma solução inicial tentando alocar todas as disciplinas"""
        solucao = []
        
        print("🔄 Gerando solução inicial completa...")
        
        # Conta total de alocações necessárias
        total_alocacoes = sum(len(d.dias_semana) * len(d.horarios) for d in self.disciplinas)
        alocadas = 0
        
        for disciplina in self.disciplinas:
            for dia in disciplina.dias_semana:
                for horario in disciplina.horarios:
                    # Tenta múltiplas vezes encontrar uma alocação válida
                    alocacao = None
                    
                    # Primeira tentativa: heurística
                    alocacao = self._alocar_disciplina_heuristica(disciplina, dia, horario)
                    
                    # Segunda tentativa: aleatória se heurística falhou
                    if not alocacao or not alocacao.eh_valida():
                        for tentativa in range(10):  # 10 tentativas aleatórias
                            temp_alocacao = self._alocar_disciplina_aleatoria(disciplina, dia, horario)
                            if temp_alocacao and temp_alocacao.eh_valida():
                                alocacao = temp_alocacao
                                break
                    
                    if alocacao:
                        solucao.append(alocacao)
                        if alocacao.eh_valida():
                            alocadas += 1
                    else:
                        # Cria alocação inválida como placeholder
                        solucao.append(Alocacao(disciplina, None, None, dia, horario))
        
        stats = EstatisticasSolucao(solucao)
        custo_inicial = self.calcular_custo(solucao)
        
        print(f"✅ Solução inicial gerada:")
        print(f"   Total de alocações: {stats.total_alocacoes}")
        print(f"   Alocações válidas: {stats.alocacoes_validas} ({stats.alocacoes_validas/stats.total_alocacoes*100:.1f}%)")
        print(f"   Conflitos: {stats.conflitos}")
        print(f"   💰 Custo inicial: {custo_inicial:.2f}\n")
        
        return solucao
    
    def _alocar_disciplina_sem_conflito(self, disciplina: Disciplina, dia: str, horario: str, 
                                        ocupacao: dict) -> Optional[Alocacao]:
        """Aloca uma disciplina evitando conflitos de horário"""
        
        if disciplina.eh_teorica:
            # Busca salas disponíveis (ordenadas por capacidade)
            for sala in self._salas_por_capacidade:
                if sala.capacidade_maxima >= disciplina.quantidade_alunos:
                    # Verifica se não há conflito
                    local_id = f"SALA_{sala.id}"
                    if (local_id, dia, horario) not in ocupacao:
                        return Alocacao(disciplina, sala, None, dia, horario)
        else:
            # Busca laboratórios disponíveis
            labs_candidatos = []
            
            if disciplina.laboratorio_especifico:
                if disciplina.laboratorio_especifico in self._labs_por_tipo:
                    labs_candidatos = self._labs_por_tipo[disciplina.laboratorio_especifico]
            else:
                labs_candidatos = sorted(self.laboratorios, key=lambda l: l.capacidade_maxima)
            
            for lab in labs_candidatos:
                if lab.capacidade_maxima >= disciplina.quantidade_alunos:
                    # Verifica se não há conflito
                    local_id = f"LAB_{lab.id}"
                    if (local_id, dia, horario) not in ocupacao:
                        return Alocacao(disciplina, None, lab, dia, horario)
        
        return None
    
    def _alocar_disciplina_heuristica(self, disciplina: Disciplina, dia: str, horario: str) -> Optional[Alocacao]:
        """Aloca uma disciplina usando heurística (menor capacidade adequada primeiro)"""
        
        if disciplina.eh_teorica:
            # Busca a menor sala adequada
            for sala in self._salas_por_capacidade:
                if sala.capacidade_maxima >= disciplina.quantidade_alunos:
                    return Alocacao(disciplina, sala, None, dia, horario)
        else:
            # Busca o menor laboratório adequado
            labs_candidatos = []
            
            if disciplina.laboratorio_especifico:
                # Laboratório específico requerido
                if disciplina.laboratorio_especifico in self._labs_por_tipo:
                    labs_candidatos = self._labs_por_tipo[disciplina.laboratorio_especifico]
            else:
                # Qualquer laboratório serve
                labs_candidatos = self.laboratorios
            
            for lab in labs_candidatos:
                if lab.capacidade_maxima >= disciplina.quantidade_alunos:
                    return Alocacao(disciplina, None, lab, dia, horario)
        
        return None
    
    def _alocar_disciplina_aleatoria(self, disciplina: Disciplina, dia: str, horario: str) -> Optional[Alocacao]:
        """Aloca uma disciplina de forma aleatória respeitando as restrições"""
        
        if disciplina.eh_teorica:
            # Busca salas disponíveis
            salas_validas = [s for s in self.salas if s.capacidade_maxima >= disciplina.quantidade_alunos]
            if salas_validas:
                sala = random.choice(salas_validas)
                return Alocacao(disciplina, sala, None, dia, horario)
        else:
            # Busca laboratórios disponíveis
            labs_validos = [l for l in self.laboratorios 
                          if l.capacidade_maxima >= disciplina.quantidade_alunos]
            
            if disciplina.laboratorio_especifico:
                labs_validos = [l for l in labs_validos 
                              if l.tipo == disciplina.laboratorio_especifico]
            
            if labs_validos:
                lab = random.choice(labs_validos)
                return Alocacao(disciplina, None, lab, dia, horario)
        
        return None
    
    def calcular_custo(self, solucao: List[Alocacao]) -> float:
        """Calcula o custo de uma solução (menor é melhor)"""
        stats = EstatisticasSolucao(solucao)
        
        # Componentes do custo com pesos ajustados
        custo_conflitos = stats.conflitos * 100000  # Conflitos são EXTREMAMENTE ruins
        custo_invalidas = stats.alocacoes_invalidas * 10000  # Alocações inválidas são muito ruins
        custo_desperdicio = stats.desperdicio_capacidade * 5  # Desperdício tem peso baixo
        custo_subutilizacao = (1.0 - stats.utilizacao_media) * 50  # Incentiva melhor utilização
        
        custo_total = custo_conflitos + custo_invalidas + custo_desperdicio + custo_subutilizacao
        
        return custo_total
    
    def gerar_vizinho(self, solucao: List[Alocacao]) -> List[Alocacao]:
        """Gera uma solução vizinha usando diferentes estratégias"""
        nova_solucao = copy.deepcopy(solucao)
        
        if not nova_solucao:
            return nova_solucao
        
        # Verifica quantas inválidas existem
        invalidas_count = sum(1 for a in nova_solucao if not a.eh_valida())
        total = len(nova_solucao)
        taxa_invalidas = invalidas_count / total if total > 0 else 0
        
        # Se mais de 20% são inválidas, foca MUITO em corrigir
        if taxa_invalidas > 0.2:
            estrategia = random.choices(
                ['corrigir_invalidas', 'realocar', 'trocar', 'otimizar_local'],
                weights=[0.7, 0.15, 0.1, 0.05],
                k=1
            )[0]
        else:
            # Distribuição normal quando solução está razoável
            estrategia = random.choices(
                ['corrigir_invalidas', 'realocar', 'trocar', 'otimizar_local'],
                weights=[0.4, 0.3, 0.2, 0.1],
                k=1
            )[0]
        
        if estrategia == 'realocar':
            return self._vizinho_realocar(nova_solucao)
        elif estrategia == 'trocar':
            return self._vizinho_trocar(nova_solucao)
        elif estrategia == 'corrigir_invalidas':
            return self._vizinho_corrigir_invalidas(nova_solucao)
        else:
            return self._vizinho_otimizar_local(nova_solucao)
    
    def _vizinho_corrigir_invalidas(self, solucao: List[Alocacao]) -> List[Alocacao]:
        """Foca em corrigir alocações inválidas com múltiplas tentativas"""
        # Encontra todas as alocações inválidas
        invalidas = [(i, aloc) for i, aloc in enumerate(solucao) if not aloc.eh_valida()]
        
        if not invalidas:
            # Se não há inválidas, faz realocação normal
            return self._vizinho_realocar(solucao)
        
        # Escolhe uma alocação inválida aleatória
        idx, alocacao = random.choice(invalidas)
        
        # Tenta encontrar uma alocação válida com múltiplas estratégias
        melhor_alocacao = None
        
        # Estratégia 1: Heurística
        nova_alocacao = self._alocar_disciplina_heuristica(
            alocacao.disciplina, alocacao.dia, alocacao.horario
        )
        if nova_alocacao and nova_alocacao.eh_valida():
            melhor_alocacao = nova_alocacao
        
        # Estratégia 2: Várias tentativas aleatórias
        if not melhor_alocacao:
            for _ in range(10):
                nova_alocacao = self._alocar_disciplina_aleatoria(
                    alocacao.disciplina, alocacao.dia, alocacao.horario
                )
                if nova_alocacao and nova_alocacao.eh_valida():
                    melhor_alocacao = nova_alocacao
                    break
        
        # Estratégia 3: Tenta salas/labs maiores se problema é capacidade
        if not melhor_alocacao:
            if alocacao.disciplina.eh_teorica:
                # Tenta salas maiores
                salas_ordenadas = sorted(self.salas, key=lambda s: s.capacidade_maxima, reverse=True)
                for sala in salas_ordenadas:
                    if sala.capacidade_maxima >= alocacao.disciplina.quantidade_alunos:
                        temp_aloc = Alocacao(alocacao.disciplina, sala, None, alocacao.dia, alocacao.horario)
                        if temp_aloc.eh_valida():
                            melhor_alocacao = temp_aloc
                            break
            else:
                # Tenta labs maiores
                labs_candidatos = self.laboratorios
                if alocacao.disciplina.laboratorio_especifico:
                    labs_candidatos = self._labs_por_tipo.get(alocacao.disciplina.laboratorio_especifico, [])
                
                labs_ordenados = sorted(labs_candidatos, key=lambda l: l.capacidade_maxima, reverse=True)
                for lab in labs_ordenados:
                    if lab.capacidade_maxima >= alocacao.disciplina.quantidade_alunos:
                        temp_aloc = Alocacao(alocacao.disciplina, None, lab, alocacao.dia, alocacao.horario)
                        if temp_aloc.eh_valida():
                            melhor_alocacao = temp_aloc
                            break
        
        if melhor_alocacao:
            solucao[idx] = melhor_alocacao
        
        return solucao
    
    def _vizinho_realocar(self, solucao: List[Alocacao]) -> List[Alocacao]:
        """Realoca uma disciplina aleatória, priorizando inválidas"""
        if not solucao:
            return solucao
        
        # Encontra alocações inválidas
        invalidas = [i for i, a in enumerate(solucao) if not a.eh_valida()]
        
        # 70% de chance de focar em inválidas se existirem
        if invalidas and random.random() < 0.7:
            idx = random.choice(invalidas)
        else:
            idx = random.randint(0, len(solucao) - 1)
        
        alocacao = solucao[idx]
        
        # Tenta múltiplas realocações
        melhor_alocacao = None
        melhor_validade = alocacao.eh_valida()
        
        for _ in range(5):  # 5 tentativas
            nova_alocacao = self._alocar_disciplina_aleatoria(
                alocacao.disciplina, alocacao.dia, alocacao.horario
            )
            
            if nova_alocacao:
                # Prefere válidas sobre inválidas
                if nova_alocacao.eh_valida() and not melhor_validade:
                    melhor_alocacao = nova_alocacao
                    melhor_validade = True
                    break
                elif not melhor_alocacao:
                    melhor_alocacao = nova_alocacao
        
        if melhor_alocacao:
            solucao[idx] = melhor_alocacao
        
        return solucao
    
    def _vizinho_trocar(self, solucao: List[Alocacao]) -> List[Alocacao]:
        """Troca os locais de duas disciplinas compatíveis, verificando conflitos"""
        if len(solucao) < 2:
            return solucao
        
        # Escolhe duas alocações aleatórias
        idx1, idx2 = random.sample(range(len(solucao)), 2)
        aloc1, aloc2 = solucao[idx1], solucao[idx2]
        
        # Verifica se a troca é possível (mesmo tipo: teórica/prática)
        if aloc1.disciplina.eh_teorica == aloc2.disciplina.eh_teorica:
            # Tenta trocar os locais
            if aloc1.sala and aloc2.sala:
                nova_aloc1 = Alocacao(aloc1.disciplina, aloc2.sala, None, aloc1.dia, aloc1.horario)
                nova_aloc2 = Alocacao(aloc2.disciplina, aloc1.sala, None, aloc2.dia, aloc2.horario)
                
                # Verifica se a troca não cria conflitos
                if not self._troca_cria_conflito(solucao, idx1, idx2, nova_aloc1, nova_aloc2):
                    solucao[idx1] = nova_aloc1
                    solucao[idx2] = nova_aloc2
                    
            elif aloc1.laboratorio and aloc2.laboratorio:
                # Verifica compatibilidade de laboratório
                if (aloc1.disciplina.laboratorio_especifico is None or 
                    aloc1.disciplina.laboratorio_especifico == aloc2.laboratorio.tipo) and \
                   (aloc2.disciplina.laboratorio_especifico is None or 
                    aloc2.disciplina.laboratorio_especifico == aloc1.laboratorio.tipo):
                    
                    nova_aloc1 = Alocacao(aloc1.disciplina, None, aloc2.laboratorio, aloc1.dia, aloc1.horario)
                    nova_aloc2 = Alocacao(aloc2.disciplina, None, aloc1.laboratorio, aloc2.dia, aloc2.horario)
                    
                    # Verifica se a troca não cria conflitos
                    if not self._troca_cria_conflito(solucao, idx1, idx2, nova_aloc1, nova_aloc2):
                        solucao[idx1] = nova_aloc1
                        solucao[idx2] = nova_aloc2
        
        return solucao
    
    def _troca_cria_conflito(self, solucao: List[Alocacao], idx1: int, idx2: int, 
                            nova_aloc1: Alocacao, nova_aloc2: Alocacao) -> bool:
        """Verifica se uma troca criaria conflitos com outras alocações"""
        for i, alocacao in enumerate(solucao):
            if i != idx1 and i != idx2:
                if nova_aloc1.tem_conflito_com(alocacao) or nova_aloc2.tem_conflito_com(alocacao):
                    return True
        return False
    
    def _vizinho_otimizar_local(self, solucao: List[Alocacao]) -> List[Alocacao]:
        """Otimiza localmente buscando melhor ajuste de capacidade"""
        if not solucao:
            return solucao
        
        # Foca em alocações com muito desperdício
        idx = random.randint(0, len(solucao) - 1)
        alocacao = solucao[idx]
        
        if not alocacao.eh_valida():
            # Tenta corrigir alocação inválida
            nova_alocacao = self._alocar_disciplina_heuristica(
                alocacao.disciplina, alocacao.dia, alocacao.horario
            )
            if nova_alocacao:
                solucao[idx] = nova_alocacao
        else:
            # Tenta encontrar local com melhor ajuste
            melhor_alocacao = self._encontrar_melhor_ajuste(alocacao)
            if melhor_alocacao:
                solucao[idx] = melhor_alocacao
        
        return solucao
    
    def _encontrar_melhor_ajuste(self, alocacao: Alocacao) -> Optional[Alocacao]:
        """Encontra o local com melhor ajuste de capacidade"""
        disciplina = alocacao.disciplina
        melhor_opcao = None
        menor_desperdicio = float('inf')
        
        if disciplina.eh_teorica:
            for sala in self.salas:
                if sala.capacidade_maxima >= disciplina.quantidade_alunos:
                    desperdicio = sala.capacidade_maxima - disciplina.quantidade_alunos
                    if desperdicio < menor_desperdicio:
                        menor_desperdicio = desperdicio
                        melhor_opcao = Alocacao(disciplina, sala, None, alocacao.dia, alocacao.horario)
        else:
            labs_candidatos = self.laboratorios
            if disciplina.laboratorio_especifico:
                labs_candidatos = self._labs_por_tipo.get(disciplina.laboratorio_especifico, [])
            
            for lab in labs_candidatos:
                if lab.capacidade_maxima >= disciplina.quantidade_alunos:
                    desperdicio = lab.capacidade_maxima - disciplina.quantidade_alunos
                    if desperdicio < menor_desperdicio:
                        menor_desperdicio = desperdicio
                        melhor_opcao = Alocacao(disciplina, None, lab, alocacao.dia, alocacao.horario)
        
        return melhor_opcao
    
    def simulated_annealing(self, 
                          temperatura_inicial: float = 2000, 
                          temperatura_final: float = 0.1, 
                          taxa_resfriamento: float = 0.98,
                          max_iteracoes: int = 20000,
                          verbose: bool = True) -> List[Alocacao]:
        """Executa o algoritmo Simulated Annealing"""
        
        if verbose:
            print("🚀 Iniciando Simulated Annealing...")
            print(f"   Temperatura: {temperatura_inicial} → {temperatura_final}")
            print(f"   Taxa resfriamento: {taxa_resfriamento}")
            print(f"   Máximo de iterações: {max_iteracoes:,}\n")
        
        # Gera solução inicial
        solucao_atual = self.gerar_solucao_inicial()
        custo_atual = self.calcular_custo(solucao_atual)
        
        # Inicializa melhor solução
        self.melhor_solucao = copy.deepcopy(solucao_atual)
        self.melhor_custo = custo_atual
        self.historico_custos = [custo_atual]
        
        temperatura = temperatura_inicial
        iteracao = 0
        iteracoes_sem_melhoria = 0
        max_sem_melhoria = 10000
        
        melhorias_encontradas = 0
        
        if verbose:
            print("🔥 Otimizando (aguarde, pode levar alguns minutos)...\n")
        
        # Barra de progresso simples
        marcos = [10, 25, 50, 75, 90, 100]
        proximo_marco = 0
        
        while (temperatura > temperatura_final and 
               iteracao < max_iteracoes and 
               iteracoes_sem_melhoria < max_sem_melhoria):
            
            # Gera solução vizinha
            nova_solucao = self.gerar_vizinho(solucao_atual)
            novo_custo = self.calcular_custo(nova_solucao)
            
            # Calcula diferença de custo
            delta_custo = novo_custo - custo_atual
            
            # Decide se aceita a nova solução
            aceitar = False
            if delta_custo < 0:
                aceitar = True
            elif temperatura > 0:
                probabilidade = math.exp(-abs(delta_custo) / temperatura)
                aceitar = random.random() < probabilidade
            
            if aceitar:
                solucao_atual = nova_solucao
                custo_atual = novo_custo
                self.historico_custos.append(custo_atual)
                
                if custo_atual < self.melhor_custo:
                    self.melhor_solucao = copy.deepcopy(solucao_atual)
                    self.melhor_custo = custo_atual
                    iteracoes_sem_melhoria = 0
                    melhorias_encontradas += 1
                else:
                    iteracoes_sem_melhoria += 1
            else:
                iteracoes_sem_melhoria += 1
            
            # Resfria a temperatura
            temperatura *= taxa_resfriamento
            iteracao += 1
            
            # Mostra progresso simples
            if verbose and proximo_marco < len(marcos):
                percentual = (iteracao / max_iteracoes) * 100
                if percentual >= marcos[proximo_marco]:
                    print(f"   ⏳ Progresso: {marcos[proximo_marco]}% ({iteracao:,}/{max_iteracoes:,} iterações)")
                    proximo_marco += 1
        
        if verbose:
            print(f"\n{'='*70}")
            print(f"🏁 OTIMIZAÇÃO CONCLUÍDA")
            print(f"{'='*70}")
            print(f"   📊 Total de iterações executadas: {iteracao:,}")
            print(f"   🌟 Melhorias encontradas: {melhorias_encontradas}")
            print(f"   🌡️  Temperatura final: {temperatura:.6f}")
        
        return self.melhor_solucao
    
    def imprimir_solucao(self, solucao: List[Alocacao]) -> None:
        """Imprime a solução agrupada por dia da semana"""
        print(f"\n{'='*100}")
        print("📅 GRADE HORÁRIA OTIMIZADA")
        print(f"{'='*100}")
        
        if not solucao:
            print("❌ Nenhuma solução para exibir")
            return
        
        # Agrupa alocações por dia
        por_dia = {}
        for alocacao in solucao:
            if alocacao.dia not in por_dia:
                por_dia[alocacao.dia] = []
            por_dia[alocacao.dia].append(alocacao)
        
        # Ordem dos dias da semana
        dias_ordem = ["segunda", "terca", "quarta", "quinta", "sexta", "sabado", "domingo"]
        dias_traduzidos = {
            "segunda": "SEGUNDA-FEIRA",
            "terca": "TERÇA-FEIRA",
            "quarta": "QUARTA-FEIRA",
            "quinta": "QUINTA-FEIRA",
            "sexta": "SEXTA-FEIRA",
            "sabado": "SÁBADO",
            "domingo": "DOMINGO"
        }
        
        # Exibe alocações por dia
        for dia_chave in dias_ordem:
            if dia_chave not in por_dia:
                continue
            
            alocacoes_dia = por_dia[dia_chave]
            alocacoes_dia_ordenadas = sorted(alocacoes_dia, key=lambda a: a.horario)
            
            print(f"\n📅 {dias_traduzidos[dia_chave]}")
            print("─" * 100)
            print(f"{'Horário':<15} │ {'Disciplina':<35} │ {'Local':<30} │ {'Alunos':<10} │ {'Status':<8}")
            print("─" * 100)
            
            for alocacao in alocacoes_dia_ordenadas:
                status = "✅" if alocacao.eh_valida() else "❌"
                horario = alocacao.horario
                disciplina_nome = alocacao.disciplina.nome[:33]
                qtd_alunos = alocacao.disciplina.quantidade_alunos
                
                if alocacao.sala:
                    local = f"Sala {alocacao.sala.id}"
                    capacidade = alocacao.sala.capacidade_maxima
                    local_str = f"{local} (Cap: {capacidade})"[:28]
                elif alocacao.laboratorio:
                    local = f"Lab {alocacao.laboratorio.id}"
                    capacidade = alocacao.laboratorio.capacidade_maxima
                    local_str = f"{local} (Cap: {capacidade})"[:28]
                else:
                    local_str = "NÃO ALOCADO"
                    capacidade = 0
                
                if capacidade > 0:
                    util_str = f"{qtd_alunos}/{capacidade}"
                else:
                    util_str = f"{qtd_alunos}/--"
                
                print(f"{horario:<15} │ {disciplina_nome:<35} │ {local_str:<30} │ {util_str:<10} │ {status:<8}")
            
            # Resumo do dia
            validas_dia = sum(1 for a in alocacoes_dia if a.eh_valida())
            print("─" * 100)
            print(f"Resumo: {validas_dia}/{len(alocacoes_dia)} válidas\n")
        
        print(f"{'='*100}")
    
    def _imprimir_conflitos(self, solucao: List[Alocacao]) -> None:
        """Imprime detalhes dos conflitos encontrados"""
        conflitos_encontrados = []
        
        for i, alocacao1 in enumerate(solucao):
            for alocacao2 in solucao[i+1:]:
                if alocacao1.tem_conflito_com(alocacao2):
                    conflitos_encontrados.append((alocacao1, alocacao2))
        
        for i, (aloc1, aloc2) in enumerate(conflitos_encontrados, 1):
            local = aloc1.get_local()
            print(f"   {i}. {local} em {aloc1.dia} {aloc1.horario}:")
            print(f"      • {aloc1.disciplina.nome} ({aloc1.disciplina.quantidade_alunos} alunos)")
            print(f"      • {aloc2.disciplina.nome} ({aloc2.disciplina.quantidade_alunos} alunos)")
    
    def exportar_solucao(self, solucao: List[Alocacao], filename: str = "solucao_otimizada.json") -> None:
        """Exporta a solução para um arquivo JSON"""
        dados_export = []
        
        for alocacao in solucao:
            item = {
                "disciplina_id": alocacao.disciplina.id,
                "disciplina_nome": alocacao.disciplina.nome,
                "dia": alocacao.dia,
                "horario": alocacao.horario,
                "eh_valida": alocacao.eh_valida(),
                "quantidade_alunos": alocacao.disciplina.quantidade_alunos
            }
            
            if alocacao.sala:
                item["tipo_local"] = "sala"
                item["local_id"] = alocacao.sala.id
                item["capacidade_local"] = alocacao.sala.capacidade_maxima
            elif alocacao.laboratorio:
                item["tipo_local"] = "laboratorio"
                item["local_id"] = alocacao.laboratorio.id
                item["capacidade_local"] = alocacao.laboratorio.capacidade_maxima
                item["tipo_laboratorio"] = alocacao.laboratorio.tipo.value
            else:
                item["tipo_local"] = "nao_alocado"
                item["local_id"] = None
                item["capacidade_local"] = 0
            
            dados_export.append(item)
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(dados_export, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Solução exportada para {filename}")