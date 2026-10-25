class PeriodoAcademico:
    def __init__(self, codigo: str, fecha_inicio, fecha_fin):
        from datetime import date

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
        self._gestor = GestorHorarios()

    @property
    def codigo(self) -> str:
        return self._codigo

    @property
    def gestor(self) -> GestorHorarios:
        return self._gestor

    def contiene_fecha(self, fecha) -> bool:
        return self._fecha_inicio <= fecha <= self._fecha_fin

    def __str__(self) -> str:
        return (
            f"{self._codigo}: "
            f"{self._fecha_inicio} hasta {self._fecha_fin}"
        )