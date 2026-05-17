from abc import ABC, abstractmethod
from src.domain.models.base_model import BaseModel


class AbstractRepository(ABC):
    """Classe base abstracta para todos os repositórios do sistema."""

    @abstractmethod
    def adicionar(self, entidade: BaseModel) -> None:
        """Adiciona uma nova entidade à base de dados."""
        pass

    @abstractmethod
    def buscar_por_id(self, id: int) -> BaseModel | None:
        """Busca uma entidade pelo seu ID."""
        pass

    @abstractmethod
    def listar_todos(self) -> list[BaseModel]:
        """Retorna todas as entidades."""
        pass

    @abstractmethod
    def actualizar(self, entidade: BaseModel) -> None:
        """Actualiza uma entidade existente."""
        pass

    @abstractmethod
    def remover(self, id: int) -> None:
        """Remove uma entidade pelo seu ID."""
        pass
