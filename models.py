"""
models.py - Definições das classes de modelo do sistema
"""

from dataclasses import dataclass
from typing import List, Optional
from enum import Enum

class TipoLaboratorio(Enum):
    """Enum para tipos de laboratório disponíveis"""
    INFORMATICA = "informatica"
    MAQUINAS_ELETRICAS = "maquinas_eletricas"
    QUIMICA = "quimica"
    FISICA = "fisica"
    BIOLOGIA = "biologia"
    ELETRONICA = "eletronica"
    # Tipos adicionais do CEFET-MG Nepomuceno
    HIDRAULICA = "hidraulica"
    INSTALACOES_ELETRICAS = "instalacoes_eletricas"
    ACION = "acion"
    MECANICA = "mecanica"
    METR = "metr"
    CLP = "clp"

@dataclass
class Sala:
    """Classe para representar uma sala de aula comum"""
    id: str
    capacidade_maxima: int
    referencial: str
    
    def __str__(self):
        return f"Sala {self.id} (Cap: {self.capacidade_maxima})"
    
    def __repr__(self):
        return f"Sala(id='{self.id}', capacidade={self.capacidade_maxima})"

@dataclass
class Laboratorio:
    """Classe para representar um laboratório especializado"""
    id: str
    capacidade_maxima: int
    tipo: TipoLaboratorio
    referencial: str
    
    def __str__(self):
        return f"Lab {self.id} - {self.tipo.value} (Cap: {self.capacidade_maxima})"
    
    def __repr__(self):
        return f"Laboratorio(id='{self.id}', tipo='{self.tipo.value}', capacidade={self.capacidade_maxima})"

@dataclass
class Disciplina:
    """Classe para representar uma disciplina com suas características"""
    id: str
    nome: str
    dias_semana: List[str]  # ["segunda", "terca", "quarta", "quinta", "sexta"]
    horarios: List[str]     # ["07:30-09:10", "09:20-11:00", etc.]
    eh_teorica: bool
    laboratorio_especifico: Optional[TipoLaboratorio]
    quantidade_alunos: int
    
    def __str__(self):
        tipo = "Teórica" if self.eh_teorica else "Prática"
        return f"{self.nome} ({self.quantidade_alunos} alunos - {tipo})"
    
    def __repr__(self):
        return f"Disciplina(id='{self.id}', nome='{self.nome}', alunos={self.quantidade_alunos})"
    
    def requer_laboratorio_especifico(self) -> bool:
        """Verifica se a disciplina requer um laboratório específico"""
        return not self.eh_teorica and self.laboratorio_especifico is not None
    
    def total_aulas_semana(self) -> int:
        """Calcula o total de aulas por semana"""
        return len(self.dias_semana) * len(self.horarios)

@dataclass
class Alocacao:
    """Classe para representar uma alocação de disciplina em sala/laboratório"""
    disciplina: Disciplina
    sala: Optional[Sala]
    laboratorio: Optional[Laboratorio]
    dia: str
    horario: str
    
    def __str__(self):
        if self.sala:
            local = f"🏫 {self.sala}"
        elif self.laboratorio:
            local = f"🔬 {self.laboratorio}"
        else:
            local = "❌ Não alocado"
        
        return f"{self.disciplina.nome} - {self.dia.capitalize()} {self.horario} - {local}"
    
    def __repr__(self):
        return f"Alocacao(disciplina='{self.disciplina.id}', dia='{self.dia}', horario='{self.horario}')"
    
    def eh_valida(self) -> bool:
        """Verifica se a alocação é válida baseada nas regras de negócio"""
        
        # Disciplina teórica deve usar sala comum
        if self.disciplina.eh_teorica:
            if not self.sala or self.laboratorio:
                return False
            return self.sala.capacidade_maxima >= self.disciplina.quantidade_alunos
        
        # Disciplina prática deve usar laboratório
        else:
            if not self.laboratorio or self.sala:
                return False
            
            # Verifica se o laboratório tem capacidade suficiente
            if self.laboratorio.capacidade_maxima < self.disciplina.quantidade_alunos:
                return False
            
            # Verifica se o tipo de laboratório é compatível
            if self.disciplina.laboratorio_especifico:
                if self.laboratorio.tipo != self.disciplina.laboratorio_especifico:
                    return False
            
            return True
    
    def get_local(self) -> str:
        """Retorna uma string identificando o local da alocação"""
        if self.sala:
            return f"SALA_{self.sala.id}"
        elif self.laboratorio:
            return f"LAB_{self.laboratorio.id}"
        else:
            return "NAO_ALOCADO"
    
    def get_capacidade_local(self) -> int:
        """Retorna a capacidade do local alocado"""
        if self.sala:
            return self.sala.capacidade_maxima
        elif self.laboratorio:
            return self.laboratorio.capacidade_maxima
        else:
            return 0
    
    def calcular_utilizacao(self) -> float:
        """Calcula a taxa de utilização do local (0.0 a 1.0)"""
        capacidade = self.get_capacidade_local()
        if capacidade == 0:
            return 0.0
        return min(1.0, self.disciplina.quantidade_alunos / capacidade)
    
    def tem_conflito_com(self, outra_alocacao: 'Alocacao') -> bool:
        """Verifica se há conflito de horário com outra alocação"""
        if self.dia != outra_alocacao.dia or self.horario != outra_alocacao.horario:
            return False
        
        # Verifica se usam o mesmo local
        return self.get_local() == outra_alocacao.get_local() and self.get_local() != "NAO_ALOCADO"
