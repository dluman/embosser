from embosser import *
from graffito import graffiti

nonce = graffiti

class This:

    @nonce
    def that(s):
        pass

emboss(__file__, "that", "123414")
