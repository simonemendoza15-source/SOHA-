"""Contratos (interfaces) del sistema SOHA, definidos con typing.Protocol.

Principios aplicados
--------------------
- ISP: interfaces pequeñas y separadas (leer, guardar, cargar, asignar).
- DIP: las clases de alto nivel (Fachada, Generador) dependen de estas
  abstracciones y no de implementaciones concretas.
- Polimorfismo con interfaces: cada contrato tiene más de una implementación
  (RepositorioHorarios / RepositorioMemoria, AsignacionRepartida /
  AsignacionPrimeraHora).

Los tipos del modelo se importan solo para anotaciones (TYPE_CHECKING),
así se evitan importaciones circulares con `soha_modelo`.
"""
from __future__ import annotations

from typing import TYPE_CHECKING, Iterable, Protocol, Sequence, runtime_checkable

if TYPE_CHECKING:
    from INTERFAZ.soha_modelo import (
        Docente, Espacio, GestorHorarios, Horario, Paralelo,
    )


@runtime_checkable
class ILectorHorarios(Protocol):
    """Quien puede exponer una colección de horarios en modo lectura."""

    @property
    def horarios(self) -> Iterable[Horario]:
        ...


@runtime_checkable
class IGuardarHorarios(Protocol):
    """Capacidad de persistir horarios."""

    def guardar(self, gestor: ILectorHorarios) -> None:
        ...


@runtime_checkable
class ICargarHorarios(Protocol):
    """Capacidad de reconstruir un gestor de horarios desde un almacenamiento."""

    def cargar(
        self,
        docentes: Sequence[Docente],
        espacios: Sequence[Espacio],
        paralelos: Sequence[Paralelo],
    ) -> GestorHorarios:
        ...


@runtime_checkable
class IEstrategiaAsignacion(Protocol):
    """Patrón Strategy: algoritmo intercambiable para encontrar un hueco libre."""

    def buscar_hueco(
        self,
        paralelo: Paralelo,
        docentes: Sequence[Docente],
        espacios: Sequence[Espacio],
        gestor: ILectorHorarios,
    ) -> Horario | None:
        """Devuelve un Horario válido para el paralelo o None si no hay hueco."""
        ...