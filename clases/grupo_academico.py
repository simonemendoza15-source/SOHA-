from INTERFAZ.soha_modelo import DatoDuplicadoError, Horario, Paralelo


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
    def paralelos(self) -> tuple[Paralelo, ...]:
        return tuple(self._paralelos)

    def agregar_paralelo(self, paralelo: Paralelo) -> None:
        for existente in self._paralelos:
            if (existente.codigo == paralelo.codigo
                    and existente.materia.codigo == paralelo.materia.codigo):
                raise DatoDuplicadoError(
                    "Ese paralelo de la materia ya pertenece al grupo"
                )

        self._paralelos.append(paralelo)

    def consultar_horario(self, horarios: list[Horario]) -> list[Horario]:
        claves = {
            (p.codigo, p.materia.codigo)
            for p in self._paralelos
        }

        return [
            h for h in horarios
            if (h.paralelo.codigo, h.paralelo.materia.codigo) in claves
        ]

    def __str__(self) -> str:
        return (
            f"{self._codigo} | {self._carrera} | "
            f"Semestre {self._semestre}"
        )