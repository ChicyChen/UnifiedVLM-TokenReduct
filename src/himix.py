"""
HiMix (Understanding) placeholder.

HiMix reduces understanding-time compute by removing image tokens from the query
stream while retaining them in key/value projections.
"""


class HiMix:
    def __init__(self, *args, **kwargs) -> None:
        # TODO: wire into your model implementation.
        self.args = args
        self.kwargs = kwargs

    def forward(self, *args, **kwargs):
        raise NotImplementedError("HiMix implementation TODO.")

