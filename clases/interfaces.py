from typing import Protocol, Iterable

from INTERFAZ.soha_modelo import (
    Horario,
    Docente,
    Espacio,
    Paralelo,
    GestorHorarios
)


class ILectorHorarios(Protocol):

    @property
    def horarios(self) -> Iterable[Horario]:
        ...


class IGuardarHorarios(Protocol):

    def guardar(self, gestor: ILectorHorarios) -> None:
        ...


class ICargarHorarios(Protocol):

    def cargar(
        self,
        docentes: list[Docente],
        espacios: list[Espacio],
        paralelos: list[Paralelo]
    ) -> GestorHorarios:
        ...