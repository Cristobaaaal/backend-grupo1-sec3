"""Fallo intencional de Cristóbal para evidenciar el CI. No integrar en main."""

import pytest

pytestmark = pytest.mark.unit


def test_ci_bloquea_una_expectativa_incorrecta(caso_pokemon):
    """El caso crea Pikachu; exigir Charmander provoca un fallo verificable."""
    caso_pokemon.repo.save.side_effect = lambda pokemon: pokemon
    resultado = caso_pokemon.servicio.crear_pokemon(caso_pokemon.datos)

    assert resultado.nombre == "Charmander", (
        "Fallo intencional de Cristóbal para la evidencia 5.8/E6. "
        "El caso usa Pikachu; este PR debe cerrarse sin merge."
    )
