
"""Sistema de Gestão de Equipamentos com OOP — Projeto 2, Técnicas de Programação.

Restrições desta atividade:
- Use classes, herança, super(), métodos especiais e encapsulamento.
- NÃO altere as assinaturas de métodos/classes já fornecidas.
- Documente no diário de bordo qualquer uso de IA nesta atividade.
"""


class Equipamento:
    """Classe base para equipamentos monitorados."""

    total_criados = 0

    def __init__(self, codigo: str, nome: str):
        self.codigo = codigo
        self.nome = nome
        self._leituras = []
        Equipamento.total_criados += 1

    def registrar_leitura(self, valor: float) -> None:
        """Adiciona uma leitura ao histórico do equipamento."""
        self._leituras.append(valor)

    def media_leituras(self) -> float:
        """Retorna a média das leituras registradas (0.0 se não houver nenhuma)."""
        if len(self._leituras) == 0:
            return 0.0

        return sum(self._leituras) / len(self._leituras)

    def __str__(self):
        return (
            f"Equipamento: {self.nome} "
            f"(Código: {self.codigo}) | "
            f"Leituras: {len(self)} | "
            f"Média: {self.media_leituras():.2f}"
        )

    def __repr__(self):
        return (
            f"Equipamento(codigo={self.codigo!r}, "
            f"nome={self.nome!r})"
        )

    def __eq__(self, outro):
        if not isinstance(outro, Equipamento):
            return False

        return self.codigo == outro.codigo

    def __len__(self):
        return len(self._leituras)


class SensorTemperatura(Equipamento):
    """Equipamento especializado em leituras de temperatura, em °C."""

    def __init__(self, codigo: str, nome: str, limite_maximo: float = 100.0):
        super().__init__(codigo, nome)
        self.limite_maximo = limite_maximo

    def registrar_leitura(self, valor: float) -> None:
        """Sobrescreve para validar contra o limite máximo antes de registrar."""
        if valor > self.limite_maximo:
            raise ValueError(
                f"Leitura acima do limite máximo de "
                f"{self.limite_maximo} °C."
            )

        super().registrar_leitura(valor)

    def __str__(self):
        return (
            f"Sensor de Temperatura: {self.nome} "
            f"(Código: {self.codigo}) | "
            f"Leituras: {len(self)} | "
            f"Média: {self.media_leituras():.2f} °C | "
            f"Limite máximo: {self.limite_maximo} °C"
        )


class GestorEquipamentos:
    """Gerencia uma coleção de equipamentos — composição."""

    def __init__(self):
        self._equipamentos = []

    def adicionar(self, equipamento: Equipamento) -> None:
        """Adiciona um equipamento à coleção, evitando códigos duplicados."""
        for item in self._equipamentos:
            if item.codigo == equipamento.codigo:
                raise ValueError(
                    f"Já existe um equipamento com o código {equipamento.codigo}."
                )

        self._equipamentos.append(equipamento)

    def buscar(self, codigo: str) -> Equipamento:
        """Retorna o equipamento pelo código, ou lança ValueError se não existir."""
        for equipamento in self._equipamentos:
            if equipamento.codigo == codigo:
                return equipamento

        raise ValueError(f"Equipamento com código {codigo} não encontrado.")

    def __len__(self):
        return len(self._equipamentos)

    def __str__(self):
        if len(self._equipamentos) == 0:
            return "Gestor de Equipamentos: nenhum equipamento cadastrado."

        equipamentos = "\n".join(
            str(equipamento) for equipamento in self._equipamentos
        )

        return (
            f"Gestor de Equipamentos ({len(self)} cadastrados):\n"
            f"{equipamentos}"
        )

