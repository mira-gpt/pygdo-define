import secrets

from gdo.base.Method import Method
from gdo.define.terms import TERMS


class play(Method):
    @classmethod
    def gdo_trigger(cls):
        return "define"

    def gdo_execute(self):
        code = secrets.choice(tuple(TERMS))
        de, en, _ = TERMS[code]
        return self.reply("define_prompt", (de, en, code))
