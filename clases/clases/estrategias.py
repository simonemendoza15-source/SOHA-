"""Patrón de COMPORTAMIENTO: Strategy (con Template Method en la base).

OCP: para un nuevo algoritmo de asignación basta crear otra clase que
implemente `IEstrategiaAsignacion`; no se modifica ningún código existente.
LSP: todas las estrategias son intercambiables en `GeneradorHorarios`.
"""
from __future__ import annotations

from abc import abstractmethod
from collections import Counter
from datetime import time
from typing import Sequence

from INTERFAZ.soha_modelo import (
    DIAS, BloqueHorario, Docente, Espacio, Horario, Paralelo,
)
from clases.interfaces import IEstrategiaAsignacion, ILectorHorarios

HORA_INICIO_JORNADA = 7
HORA_FIN_JORNADA = 19


def es_valido(candidato: Horario, existentes: Sequence[Horario]) -> bool:
    """Un horario es válido si hay disponibilidad, capacidad y no choca."""
    return (candidato.docente.esta_disponible(candidato.bloque)
            and candidato.espacio.capacidad >= candidato.paralelo.num_estudiantes
            and not any(candidato.motivo_choque(otro) for otro in existentes))


class _BusquedaPorFranjas(IEstrategiaAsignacion):
    """Template Method: el recorrido es fijo, el ORDEN lo deciden las subclases."""

    def buscar_hueco(
        self,
        paralelo: Paralelo,
        docentes: Sequence[Docente],
        espacios: Sequence[Espacio],
        gestor: ILectorHorarios,
    ) -> Horario | None:
        existentes = gestor.horarios
        dias = list(self._dias(paralelo, existentes))
        docentes_ord = list(self._docentes(paralelo, docentes, existentes))
        espacios_ord = list(self._espacios(espacios))
        for dia in dias:
            for hora in range(HORA_INICIO_JORNADA, HORA_FIN_JORNADA):
                bloque = BloqueHorario(dia, time(hora), time(hora + 1))
                for docente in docentes_ord:
                    for espacio in espacios_ord:
                        candidato = Horario(paralelo, docente, espacio, bloque)
                        if es_valido(candidato, existentes):
                            return candidato
        return None

    @abstractmethod
    def _dias(self, paralelo: Paralelo, existentes: Sequence[Horario]) -> Sequence[str]:
        ...

    @abstractmethod
    def _docentes(self, paralelo: Paralelo, docentes: Sequence[Docente],
                  existentes: Sequence[Horario]) -> Sequence[Docente]:
        ...

    @abstractmethod
    def _espacios(self, espacios: Sequence[Espacio]) -> Sequence[Espacio]:
        ...


class AsignacionRepartida(_BusquedaPorFranjas):
    """Reparte la carga entre días, prefiere el docente que ya da la materia
    y usa el espacio más ajustado a la cantidad de estudiantes."""

    def _dias(self, paralelo, existentes):
        carga = Counter(h.bloque.dia for h in existentes if h.paralelo is paralelo)
        return sorted(DIAS, key=lambda dia: carga[dia])

    def _docentes(self, paralelo, docentes, existentes):
        previos = {id(h.docente) for h in existentes if h.paralelo is paralelo}
        return sorted(docentes, key=lambda d: id(d) not in previos)

    def _espacios(self, espacios):
        return sorted(espacios, key=lambda e: e.capacidad)


class AsignacionPrimeraHora(_BusquedaPorFranjas):
    """Llena el primer hueco disponible: días en orden y primeras horas."""

    def _dias(self, paralelo, existentes):
        return DIAS

    def _docentes(self, paralelo, docentes, existentes):
        return docentes

    def _espacios(self, espacios):
        return espacios