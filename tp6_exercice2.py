import unittest
from film import Film, FavorisFilms


class TestFilm(unittest.TestCase):
    def test_creation_et_classique(self):
        f = Film("Le Fabuleux Destin d'Amélie Poulain", "Jean-Pierre Jeunet", 2001, 8.3)
        self.assertFalse(f.est_classique())
        self.assertIn("Amélie Poulain", f.to_json())

    def test_immutabilite(self):
        f = Film("Heat", "Michael Mann", 1995, 8.3)
        with self.assertRaises(AttributeError):
            f.note = 9.0  # type: ignore[misc]

    def test_bornes_note_et_types_invalides(self):
        with self.assertRaises(ValueError):
            Film("Test", "Réalisateur", 2020, -0.1)
        with self.assertRaises(ValueError):
            Film("Test", "Réalisateur", 2020, 10.1)
        with self.assertRaises(ValueError):
            Film("", "Réalisateur", 2020, 7.0)
        with self.assertRaises(TypeError):
            Film("Test", "Réalisateur", "2020", 7.0)  # type: ignore[arg-type]

    def test_tri_et_json_favoris(self):
        a = Film("A", "R1", 1990, 9.0)
        b = Film("B", "R2", 2010, 6.5)
        favoris = FavorisFilms([a, b])
        self.assertEqual([f.titre for f in favoris.tries_par_note()], ["B", "A"])
        restored = FavorisFilms.from_json(favoris.to_json())
        self.assertEqual(restored.films, favoris.films)


if __name__ == "__main__":
    unittest.main()