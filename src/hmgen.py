"""
HMGen (Generation) placeholder.

HMGen preserves autoregressive structure while skipping image-token attention/MLP
updates in designated shallow middle layers. It may also decouple image/text projections
in full layers for more stable hierarchical conditioning.
"""


class HMGen:
    def __init__(self, *args, **kwargs) -> None:
        # TODO: wire into your model implementation.
        self.args = args
        self.kwargs = kwargs

    def forward(self, *args, **kwargs):
        raise NotImplementedError("HMGen implementation TODO.")

