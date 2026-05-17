# Excepções customizadas do Sistema de Gestão de Inventário


class InventarioException(Exception):
    """Excepção base do sistema. Todas as outras herdam desta."""
    pass


# --- Produto ---

class ProdutoNaoEncontradoError(InventarioException):
    """Lançada quando um produto não existe na base de dados."""
    def __init__(self, produto_id: int):
        super().__init__(f"Produto com ID {produto_id} não encontrado.")


class StockInsuficienteError(InventarioException):
    """Lançada quando se tenta registar uma saída maior que o stock disponível."""
    def __init__(self, produto_id: int, stock_atual: int, quantidade: int):
        super().__init__(
            f"Stock insuficiente para o produto ID {produto_id}. "
            f"Disponível: {stock_atual} | Solicitado: {quantidade}."
        )


class PrecoInvalidoError(InventarioException):
    """Lançada quando o preço de um produto é negativo."""
    def __init__(self, preco: float):
        super().__init__(f"Preço inválido: {preco}. O preço deve ser maior ou igual a 0.")


# --- Utilizador ---

class UtilizadorNaoEncontradoError(InventarioException):
    """Lançada quando um utilizador não existe na base de dados."""
    def __init__(self, identificador: str):
        super().__init__(f"Utilizador '{identificador}' não encontrado.")


class CredenciaisInvalidasError(InventarioException):
    """Lançada quando o email ou password estão incorrectos."""
    def __init__(self):
        super().__init__("Email ou password incorrectos.")


class PermissaoNegadaError(InventarioException):
    """Lançada quando um utilizador tenta aceder a uma funcionalidade sem permissão."""
    def __init__(self, role: str, accao: str):
        super().__init__(
            f"Utilizador com role '{role}' não tem permissão para: {accao}."
        )


# --- Validação Geral ---

class CampoObrigatorioError(InventarioException):
    """Lançada quando um campo obrigatório está vazio ou nulo."""
    def __init__(self, campo: str):
        super().__init__(f"O campo '{campo}' é obrigatório e não pode estar vazio.")


class QuantidadeInvalidaError(InventarioException):
    """Lançada quando a quantidade de um movimento é zero ou negativa."""
    def __init__(self, quantidade: int):
        super().__init__(f"Quantidade inválida: {quantidade}. Deve ser maior que 0.")
