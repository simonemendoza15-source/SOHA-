"""Patrón CREACIONAL: Factory Method (fábrica simple con registro).

OCP: un rol nuevo se agrega con `FabricaUsuarios.registrar_tipo(...)`
sin modificar el método `crear`.
"""
from __future__ import annotations

from INTERFAZ.soha_modelo import Administrador, Docente, Estudiante, Usuario


class FabricaUsuarios:
    _tipos: dict[str, type[Usuario]] = {
        "administrador": Administrador,
        "docente": Docente,
        "estudiante": Estudiante,
    }

    @classmethod
    def registrar_tipo(cls, rol: str, clase: type[Usuario]) -> None:
        if not (isinstance(clase, type) and issubclass(clase, Usuario)):
            raise TypeError("La clase debe heredar de Usuario")
        cls._tipos[rol.strip().lower()] = clase

    @classmethod
    def crear(cls, rol: str, id_usuario: int, nombre: str, email: str,
              contrasena: str, **extra) -> Usuario:
        """Crea el usuario del rol indicado. `extra` son los datos propios del rol
        (carrera/paralelos para Estudiante, disponibilidad para Docente, etc.)."""
        try:
            clase = cls._tipos[rol.strip().lower()]
        except KeyError:
            raise ValueError(
                f"Rol desconocido '{rol}'. Disponibles: {', '.join(cls._tipos)}"
            ) from None
        return clase(id_usuario, nombre, email, contrasena, **extra)