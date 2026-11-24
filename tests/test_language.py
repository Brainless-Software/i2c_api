import re

from i2c_api import I2CTransaction, I2CTransactionBuilder, ExecResults
from i2c_api.language import I2CMaster


class DummyI2CMaster(I2CMaster):
    def __init__(self):
        self.transactions: list[I2CTransaction] = []

    def exec(self, transaction: "I2CTransaction", device_address: int = -1) -> ExecResults:
        self.transactions.append(transaction)
        return ExecResults([], is_success=True)

    def _exec(self, transaction: "I2CTransaction", device_address: int = -1) -> ExecResults:
        self.transactions.append(transaction)
        return ExecResults([], is_success=True)


def test_language_serialization():
    i2c = I2CTransactionBuilder()
    tr1 = i2c.start().address().write([0x7, 0x11]).restart().address(0x44).read(2).stop()
    assert str(tr1) == "S().Address(auto).W().Data(0x07).Data(0x11).Sr().Address(0x44).Read(2).P()"
    json = I2CTransaction.to_json(tr1)
    tr2 = I2CTransaction.from_json(json)
    assert str(tr1) == str(tr2)

    tr1 = i2c.start().address().write(0x7).stop()
    assert str(tr1) == "S().Address(auto).W().Data(0x07).P()"
    json = I2CTransaction.to_json(tr1)
    tr2 = I2CTransaction.from_json(json)
    assert str(tr1) == str(tr2)


def test_default_address_in_tr_builder():
    dummy_master = DummyI2CMaster()
    i2c = I2CTransactionBuilder(i2c_master=dummy_master, default_device_address=0x7)
    tr = i2c.start().address().write(0x2).stop()
    res = tr.exec()
    assert res.is_success == True
    assert str(dummy_master.transactions) == "[S().Address(0x07).W().Data(0x02).P()]"
    assert str(tr) == "S().Address(auto).W().Data(0x02).P()"


def test_default_address_missing_in_tr_builder():
    dummy_master = DummyI2CMaster()
    i2c = I2CTransactionBuilder(i2c_master=dummy_master)
    tr = i2c.start().address().write(0x2).stop()
    import pytest
    with pytest.raises(
        ValueError,
        match=re.escape(
            "Some Address(...) commands are given without the address. "
            "Thus, argument `device_address` must be provided."
        )
    ):
        tr.exec()
