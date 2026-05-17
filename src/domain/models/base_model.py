from abc import ABC, abstractmethod
from datetime import datetime


class BaseModel(ABC):
    """Classe base abstracta para todas as entidades do sistema."""

    def __init__(self):
        self.id: int | None = None
        self.criado_em: datetime = datetime.now()
        self.actualizado_em: datetime = datetime.now()

    @abstractmethod
    def to_dict(self) -> dict:
        """Converte a entidade num dicionário."""
        pass

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__} id={self.id}>"
