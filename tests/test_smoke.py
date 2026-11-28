"""Teste de fumaça: garante que o ambiente de testes funciona.

Ele documenta o problema central do legado: getTripsByUser chama a sessão real
diretamente, então não dá para testá-lo sem quebrar essa dependência.
Os testes de caracterização de verdade são o trabalho das issues da Etapa 3.
"""

import pytest

from trip_service.trip_service import (
    DependendClassCallDuringUnitTestException,
    User,
    getTripsByUser,
)


def test_legado_chama_sessao_real_e_quebra_em_teste_unitario():
    with pytest.raises(DependendClassCallDuringUnitTestException):
        getTripsByUser(User())
