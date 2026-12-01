# ISP: implementa las interfaces de guardar y cargar.
# DIP: guardar depende de ILectorHorarios.
# OCP y LSP: permite crear repositorios alternativos
# que respeten las mismas interfaces.
import json
from datetime import time

from INTERFAZ.soha_modelo import (
    DatoDuplicadoError,
    Horario,
    Paralelo,
    GestorHorarios,
    Docente,
    Espacio,
    BloqueHorario
)

from clases.interfaces import (
    ILectorHorarios,
    IGuardarHorarios,
    ICargarHorarios
)
class RepositorioHorarios(IGuardarHorarios, ICargarHorarios):

    def __init__(self, ruta: str):
        self._ruta = ruta

    def guardar(self, gestor: ILectorHorarios) -> None:

        datos = [
            {
                "paralelo": h.paralelo.codigo,
                "materia": h.paralelo.materia.codigo,
                "docente": h.docente.id_usuario,
                "espacio": h.espacio.codigo,
                "dia": h.bloque.dia,
                "inicio": h.bloque.hora_inicio.isoformat(),
                "fin": h.bloque.hora_fin.isoformat()
            }
            for h in gestor.horarios
        ]

        with open(self._ruta, "w", encoding="utf-8") as archivo:

            json.dump(
                datos,
                archivo,
                ensure_ascii=False,
                indent=4
            )

    def cargar(
        self,
        docentes: list[Docente],
        espacios: list[Espacio],
        paralelos: list[Paralelo]
    ) -> GestorHorarios:

        por_docente = {
            d.id_usuario: d for d in docentes
        }

        por_espacio = {
            e.codigo: e for e in espacios
        }

        por_paralelo = {
            (p.codigo, p.materia.codigo): p
            for p in paralelos
        }

        if (
            len(por_docente) != len(docentes)
            or len(por_espacio) != len(espacios)
            or len(por_paralelo) != len(paralelos)
        ):

            raise DatoDuplicadoError(
                "Los catálogos contienen identificadores repetidos"
            )

        with open(self._ruta, "r", encoding="utf-8") as archivo:

            datos = json.load(archivo)

        gestor = GestorHorarios()

        for dato in datos:

            try:

                paralelo = por_paralelo[
                    (dato["paralelo"], dato["materia"])
                ]

                docente = por_docente[dato["docente"]]
                espacio = por_espacio[dato["espacio"]]

            except KeyError as error:

                raise ValueError(
                    f"Falta un dato o recurso necesario: {error}"
                ) from error

            bloque = BloqueHorario(
                dato["dia"],
                time.fromisoformat(dato["inicio"]),
                time.fromisoformat(dato["fin"])
            )

            gestor.agregar(
                Horario(paralelo, docente, espacio, bloque)
            )

        return gestor