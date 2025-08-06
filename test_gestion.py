import unittest
import gestion_red

class TestGestionRed(unittest.TestCase):

    def test_crear_dispositivo(self):
        r = gestion_red.crear_dispositivo("Switch1", "Networking")
        self.assertEqual(r.status_code, 201)

    def test_listar_dispositivos(self):
        r = gestion_red.listar_dispositivos()
        self.assertEqual(r.status_code, 200)

    def test_actualizar_dispositivo(self):
        r = gestion_red.actualizar_dispositivo(2, "Switch1-Update", "Infraestructura")
        self.assertEqual(r.status_code, 200)

    def test_eliminar_dispositivo(self):
        r = gestion_red.eliminar_dispositivo(2)
        self.assertIn(r.status_code, [204, 200])

if __name__ == "__main__":
    unittest.main()
