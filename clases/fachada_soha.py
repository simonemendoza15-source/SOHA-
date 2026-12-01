# Patrón estructural: Facade (Fachada).
# DIP: depende de interfaces, no del repositorio concreto.
# OCP: admite diferentes implementaciones de almacenamiento.
from INTERFAZ.soha_modelo import (
    Horario,
    Docente,
    Espacio,
    Paralelo,
    GestorHorarios
)

from clases.interfaces import (
    IGuardarHorarios,
    ICargarHorarios
)

from clases.grupo_academico import GrupoAcademico
from clases.periodo_academico import PeriodoAcademico
class FachadaSOHA:

    def __init__(
        self,
        guardado: IGuardarHorarios,
        carga: ICargarHorarios
    ):

        self._guardado = guardado
        self._carga = carga

    def consultar_horario(
        self,
        grupo: GrupoAcademico,
        periodo: PeriodoAcademico
    ) -> list[Horario]:

        return grupo.consultar_horario(
            periodo.gestor.horarios
        )

    def guardar_horarios(self, periodo: PeriodoAcademico):

        self._guardado.guardar(periodo.gestor)

    def cargar_horarios(
        self,
        docentes: list[Docente],
        espacios: list[Espacio],
        paralelos: list[Paralelo]
    ) -> GestorHorarios:

        return self._carga.cargar(
            docentes,
            espacios,
            paralelos
        )