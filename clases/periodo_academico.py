"""Periodo académico: rango de fechas con su gestor de horarios.

Relación de composición con `GestorHorarios` (el periodo es dueño de su gestor).
"""
from __future__ import annotations

# SRP: administra la información del periodo académico.
from datetime import date

from INTERFAZ.soha_modelo import GestorHorarios


class PeriodoAcademico:

    def __init__(
        self,
        codigo: str,
        fecha_inicio: date,
        fecha_fin: date,
        gestor: GestorHorarios | None = None
    ):

        if not isinstance(fecha_inicio, date):
            raise TypeError("fecha_inicio debe ser datetime.date")

        if not isinstance(fecha_fin, date):
            raise TypeError("fecha_fin debe ser datetime.date")

        if fecha_inicio > fecha_fin:
            raise ValueError(
                "La fecha inicial no puede ser posterior a la final"
            )

        self._codigo = codigo
        self._fecha_inicio = fecha_inicio
        self._fecha_fin = fecha_fin

        # Inyección de dependencia.
        self._gestor = (
            gestor if gestor is not None else GestorHorarios()
        )

    @property
    def codigo(self) -> str:
        return self._codigo

    @property
    def fecha_inicio(self) -> date:
        return self._fecha_inicio

    @property
    def fecha_fin(self) -> date:
        return self._fecha_fin

    @property
    def gestor(self) -> GestorHorarios:
        return self._gestor

    def reemplazar_gestor(self, gestor: GestorHorarios) -> None:
        if not isinstance(gestor, GestorHorarios):
            raise TypeError("Se esperaba un GestorHorarios")
        self._gestor = gestor

    def contiene_fecha(self, fecha: date) -> bool:

        return self._fecha_inicio <= fecha <= self._fecha_fin

    def __str__(self) -> str:

        return (
            f"{self._codigo}: "
            f"{self._fecha_inicio} hasta {self._fecha_fin}"
        )