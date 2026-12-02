"""Generación automática de horarios.

SRP: esta clase solo orquesta la generación; antes esta lógica vivía dentro
de `Sistema`, que mezclaba validación, creación y algoritmos.
DIP: depende de `IEstrategiaAsignacion`, no de un algoritmo concreto.
"""
from __future__ import annotations

from typing import NamedTuple, Sequence

from INTERFAZ.soha_modelo import Docente, Espacio, GestorHorarios, Paralelo
from clases.interfaces import IEstrategiaAsignacion


class ResultadoGeneracion(NamedTuple):
    creadas: int
    pendientes: list[str]


class GeneradorHorarios:
    def __init__(self, estrategia: IEstrategiaAsignacion):
        self.estrategia = estrategia

    @property
    def estrategia(self) -> IEstrategiaAsignacion:
        return self._estrategia

    @estrategia.setter
    def estrategia(self, valor: IEstrategiaAsignacion) -> None:
        if not isinstance(valor, IEstrategiaAsignacion):
            raise TypeError("Se esperaba una IEstrategiaAsignacion")
        self._estrategia = valor

    @staticmethod
    def horas_faltantes(paralelo: Paralelo, gestor: GestorHorarios) -> float:
        return paralelo.materia.horas_semanales - gestor.horas_asignadas(paralelo)

    def generar(
        self,
        paralelos: Sequence[Paralelo],
        docentes: Sequence[Docente],
        espacios: Sequence[Espacio],
        gestor: GestorHorarios,
    ) -> ResultadoGeneracion:
        creadas, pendientes = 0, []
        for paralelo in paralelos:
            while self.horas_faltantes(paralelo, gestor) > 0:
                horario = self._estrategia.buscar_hueco(paralelo, docentes, espacios, gestor)
                if horario is None:
                    pendientes.append(f"{paralelo.materia.codigo}-{paralelo.codigo}")
                    break
                gestor.agregar(horario)
                creadas += 1
        return ResultadoGeneracion(creadas, pendientes)
