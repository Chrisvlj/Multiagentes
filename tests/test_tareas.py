import unittest
from tareas import agregar, pendientes, filtrar_por_prioridad


class TestTareas(unittest.TestCase):
    # --- pruebas base (regresión) ---
    def test_agregar(self):
        tareas = []
        self.assertEqual(agregar(tareas, "Leer")["id"], 1)

    def test_titulo_vacio(self):
        with self.assertRaises(ValueError):
            agregar([], " ")

    # --- pruebas nuevas de prioridad ---
    def test_prioridad_por_defecto(self):
        self.assertEqual(agregar([], "Leer")["prioridad"], "media")

    def test_prioridad_valida(self):
        self.assertEqual(agregar([], "Leer", "alta")["prioridad"], "alta")

    def test_prioridad_invalida(self):
        with self.assertRaises(ValueError):
            agregar([], "Leer", "urgente")

    def test_filtrar_por_prioridad(self):
        tareas = []
        agregar(tareas, "A", "alta")
        agregar(tareas, "B", "baja")
        agregar(tareas, "C", "alta")
        filtradas = filtrar_por_prioridad(tareas, "alta")
        self.assertEqual([t["titulo"] for t in filtradas], ["A", "C"])

    def test_filtrar_prioridad_invalida(self):
        with self.assertRaises(ValueError):
            filtrar_por_prioridad([], "urgente")

    def test_regresion_pendientes(self):
        tareas = []
        agregar(tareas, "Leer")
        self.assertEqual(len(pendientes(tareas)), 1)


if __name__ == "__main__":
    unittest.main()