"""Demonstração de uso do módulo equipamentos — Projeto 2."""
from equipamentos import Equipamento, SensorTemperatura, GestorEquipamentos

if __name__ == "__main__":
    gestor = GestorEquipamentos()

    sensor1 = SensorTemperatura("T1", "Sensor Motor A", limite_maximo=90)
    sensor1.registrar_leitura(72.5)
    sensor1.registrar_leitura(75.0)

    gestor.adicionar(sensor1)

    print(gestor)
    print(sensor1)
    print(f"Média de leituras: {sensor1.media_leituras()}")
    print(f"Total de leituras: {len(sensor1)}")

    try:
        sensor1.registrar_leitura(120)
    except ValueError as e:
        print(f"Erro esperado: {e}")

    print(f"Total de equipamentos já criados no sistema: {Equipamento.total_criados}")
