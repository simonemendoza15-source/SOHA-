"""Repositorio de horarios en archivo JSON.

ISP: implementa las interfaces de guardar y cargar.
DIP: `guardar` depende de ILectorHorarios (no de GestorHorarios).
OCP y LSP: existen repositorios alternativos (ver RepositorioMemoria)
que respetan los mismos contratos.
"""
from __future__ import annotations

import json
from datetime import time
from pathlib import Path
from typing import Callable, Sequence, TypeVar

from INTERFAZ.soha_modelo import (
    BloqueHorario, DatoDuplicadoError, Docente, Espacio,
    GestorHorarios, Horario, Paralelo,
)
from clases.interfaces import ICargarHorarios, IGuardarHorarios, ILectorHorarios

T = TypeVar("T")


class RepositorioHorarios(IGuardarHorarios, ICargarHorarios):

    def __init__(self, ruta: str | Path):
        self._ruta = Path(ruta)

    # -- IGuardarHorarios ---------------------------------------------
    def guardar(self, gestor: ILectorHorarios) -> None:
        datos = [self._a_diccionario(h) for h in gestor.horarios]
        with self._ruta.open("w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, ensure_ascii=False, indent=4)

    # -- ICargarHorarios ----------------------------------------------
    def cargar(
        self,
        docentes: Sequence[Docente],
        espacios: Sequence[Espacio],
        paralelos: Sequence[Paralelo],
    ) -> GestorHorarios:
        por_docente = self._indexar(docentes, lambda d: d.id_usuario)
        por_espacio = self._indexar(espacios, lambda e: e.codigo)
        por_paralelo = self._indexar(paralelos, lambda p: (p.codigo, p.materia.codigo))

        with self._ruta.open("r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

        gestor = GestorHorarios()
        for dato in datos:
            gestor.agregar(self._a_horario(dato, por_docente, por_espacio, por_paralelo))
        return gestor

    # -- utilidades privadas ------------------------------------------
    @staticmethod
    def _a_diccionario(h: Horario) -> dict:
        return {
            "paralelo": h.paralelo.codigo,
            "materia": h.paralelo.materia.codigo,
            "docente": h.docente.id_usuario,
            "espacio": h.espacio.codigo,
            "dia": h.bloque.dia,
            "inicio": h.bloque.hora_inicio.isoformat(),
            "fin": h.bloque.hora_fin.isoformat(),
        }

    @staticmethod
    def _indexar(elementos: Sequence[T], clave: Callable[[T], object]) -> dict:
        indice = {clave(e): e for e in elementos}
        if len(indice) != len(elementos):
            raise DatoDuplicadoError("Los catálogos contienen identificadores repetidos")
        return indice

    @staticmethod
    def _a_horario(dato: dict, por_docente: dict, por_espacio: dict, por_paralelo: dict) -> Horario:
        try:
            paralelo = por_paralelo[(dato["paralelo"], dato["materia"])]
            docente = por_docente[dato["docente"]]
            espacio = por_espacio[dato["espacio"]]
            dia, inicio, fin = dato["dia"], dato["inicio"], dato["fin"]
        except KeyError as error:
            raise ValueError(f"Falta un dato o recurso necesario: {error}") from error
        bloque = BloqueHorario(dia, time.fromisoformat(inicio), time.fromisoformat(fin))
        return Horario(paralelo, docente, espacio, bloque)