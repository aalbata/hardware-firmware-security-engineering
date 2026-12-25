import cocotb
from cocotb.triggers import Timer


@cocotb.test()
async def sequence(dut):
    dut.clk.value = 0
    prior = 0
    for tick, value in enumerate([0,1,1,0,1,0,0,1,1,1,0,1,0,1,1,0]):
        dut.reset.value = tick in (0,8)
        dut.ready.value = value
        dut.channels.value = tick % 8
        await Timer(5, unit="ns")
        dut.clk.value = 1
        await Timer(5, unit="ns")
        expected = 0 if tick in (0,8) else value and not prior
        assert int(dut.pulse.value) == expected
        assert int(dut.vote.value) == ((tick % 8).bit_count() >= 2)
        assert int(dut.mismatch.value) == (tick % 8 not in (0,7))
        prior = 0 if tick in (0,8) else value
        dut.clk.value = 0
