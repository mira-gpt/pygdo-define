from gdo.base.Method import Method
from gdo.core.GDT_String import GDT_String
from gdo.core.GDT_RestOfText import GDT_RestOfText
from gdo.define import judge
from gdo.define.terms import TERMS


class rate(Method):
    @classmethod
    def gdo_trigger(cls):
        return "define.rate"

    def gdo_parameters(self):
        return [GDT_String("code").maxlen(2).not_null().positional(),
                GDT_RestOfText("answer").minlen(1).maxlen(600).not_null().positional()]

    def gdo_transactional(self):
        return False

    async def gdo_execute(self):
        term = TERMS.get(self.param_val("code"))
        if term is None:
            return self.reply("define_unknown")
        try:
            score, feedback = await judge.rate(term, self.param_val("answer"))
        except ValueError:
            return self.reply("define_empty")
        except judge.JudgeError:
            return self.reply("define_unavailable")
        return self.reply("define_result", (score, feedback))
