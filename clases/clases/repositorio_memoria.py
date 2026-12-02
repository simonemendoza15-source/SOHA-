"""Segunda implementación de las interfaces de persistencia (en memoria).

Demuestra polimorfismo con interfaces, OCP y LSP: `FachadaSOHA` funciona
igual con este repositorio o con `RepositorioHorarios` (JSON). Útil para
pruebas porque no toca el disco.
"""
from __future__ import annotations

from typing import Sequence

from INTERFAZ.soha_modelo import Docente, Espacio, GestorHorarios, Horario, Paralelo
from clases.interfaces import ICargarHorarios, IGuardarHorarios, ILectorHorarios


class RepositorioMemoria(IGuardarHorarios, ICargarHorarios):

    def __init__(self):
        self._instantanea: list[Horario] = []

    def guardar(self, gestor: ILectorHorarios) -> None:
        self._instantanea = list(gestor.horarios)

    def cargar(
        self,
        docentes: Sequence[Docente],
        espacios: Sequence[Espacio],
        paralelos: Sequence[Paralelo],
    ) -> GestorHorarios:
        gestor = GestorHorarios()
        for h in self._instantanea:
            # Mismo contrato de error que el repositorio JSON (LSP).
            if h.docente not in docentes or h.espacio not in espacios or h.paralelo not in paralelos:
                raise ValueError("Falta un dato o recurso necesario para reconstruir el horario")
            gestor.agregar(h)
        return gestor