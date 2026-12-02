"""Patrón ESTRUCTURAL: Facade (Fachada).

Ofrece a la interfaz una API simple (consultar, guardar, cargar) y oculta
los detalles de persistencia y de consulta por grupo.
DIP: depende de interfaces, no del repositorio concreto.
OCP: admite cualquier almacenamiento que cumpla los contratos.
"""
from __future__ import annotations

from typing import Sequence

from INTERFAZ.soha_modelo import Docente, Espacio, GestorHorarios, Horario, Paralelo
from clases.grupo_academico import GrupoAcademico
from clases.interfaces import ICargarHorarios, IGuardarHorarios
from clases.periodo_academico import PeriodoAcademico


class FachadaSOHA:

    def __init__(self, guardado: IGuardarHorarios, carga: ICargarHorarios):
        self._guardado = guardado
        self._carga = carga

    def consultar_horario(self, grupo: GrupoAcademico, periodo: PeriodoAcademico) -> list[Horario]:
        return grupo.consultar_horario(periodo.gestor.horarios)

    def guardar_horarios(self, periodo: PeriodoAcademico) -> None:
        self._guardado.guardar(periodo.gestor)

    def cargar_horarios(
        self,
        docentes: Sequence[Docente],
        espacios: Sequence[Espacio],
        paralelos: Sequence[Paralelo],
    ) -> GestorHorarios:
        return self._carga.cargar(docentes, espacios, paralelos)