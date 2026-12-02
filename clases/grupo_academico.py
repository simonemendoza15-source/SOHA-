"""Grupo académico: conjunto de paralelos de una carrera y semestre.

Relación de agregación con `Paralelo` (los paralelos existen sin el grupo).
"""
from __future__ import annotations

from typing import Iterable

from INTERFAZ.soha_modelo import DatoDuplicadoError, Horario, Paralelo


# SRP: se encarga de administrar los grupos académicos.
class GrupoAcademico:

    def __init__(self, codigo: str, carrera: str, semestre: int):

        if semestre <= 0:
            raise ValueError("El semestre debe ser mayor que cero")

        self._codigo = codigo
        self._carrera = carrera
        self._semestre = semestre
        self._paralelos: list[Paralelo] = []

    @property
    def codigo(self) -> str:
        return self._codigo

    @property
    def carrera(self) -> str:
        return self._carrera

    @property
    def semestre(self) -> int:
        return self._semestre

    @property
    def paralelos(self) -> tuple[Paralelo, ...]:
        return tuple(self._paralelos)

    def agregar_paralelo(self, paralelo: Paralelo) -> None:

        if not isinstance(paralelo, Paralelo):
            raise TypeError("Se esperaba un Paralelo")

        for existente in self._paralelos:

            if (existente.codigo == paralelo.codigo
                    and existente.materia.codigo == paralelo.materia.codigo):

                raise DatoDuplicadoError(
                    "Ese paralelo de la materia ya pertenece al grupo"
                )

        self._paralelos.append(paralelo)

    def consultar_horario(
        self, horarios: Iterable[Horario]
    ) -> list[Horario]:

        return ConsultaHorariosGrupo.consultar(self, horarios)

    def __str__(self) -> str:

        return (
            f"{self._codigo} | {self._carrera} | "
            f"Semestre {self._semestre}"
        )


# SRP: clase independiente para consultar horarios.
class ConsultaHorariosGrupo:

    @staticmethod
    def consultar(
        grupo: GrupoAcademico,
        horarios: Iterable[Horario]
    ) -> list[Horario]:

        claves = {
            (p.codigo, p.materia.codigo)
            for p in grupo.paralelos
        }

        return [
            h for h in horarios
            if (h.paralelo.codigo, h.paralelo.materia.codigo)
            in claves
        ]