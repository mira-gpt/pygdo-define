import json
import unittest
from unittest.mock import AsyncMock, Mock, patch

from gdo.define.judge import JudgeError, parse_result
from gdo.define.method.play import play
from gdo.define.method.rate import rate
from gdo.define.terms import TERMS


class GameTest(unittest.IsolatedAsyncioTestCase):
    def test_round(self):
        stub = Mock()
        play.gdo_execute(stub)
        key, (de, en, code) = stub.reply.call_args.args
        self.assertEqual(key, "define_prompt")
        self.assertEqual(TERMS[code][:2], (de, en))

    def test_verdict(self):
        obj = dict(accuracy=4, clarity=3, distinction=1, feedback="Klar erklärt.")
        self.assertEqual(parse_result(json.dumps(obj)), (8, "Klar erklärt."))
        for bad in (dict(accuracy=True), dict(clarity=4), dict(feedback="")):
            with self.assertRaises(JudgeError):
                parse_result(json.dumps(obj | bad))

    async def test_reply(self):
        stub = Mock()
        stub.param_val.side_effect = {"code": "02", "answer": "Wartezeit."}.__getitem__
        with patch("gdo.define.judge.rate", new_callable=AsyncMock) as judge:
            judge.return_value = (6, "Zwischen welchen Ereignissen?")
            await rate.gdo_execute(stub)
            judge.assert_awaited_once_with(TERMS["02"], "Wartezeit.")
            stub.reply.assert_called_with("define_result", judge.return_value)
            judge.side_effect = JudgeError()
            await rate.gdo_execute(stub)
            stub.reply.assert_called_with("define_unavailable")

    async def test_unknown(self):
        stub = Mock()
        stub.param_val.return_value = "99"
        await rate.gdo_execute(stub)
        stub.reply.assert_called_once_with("define_unknown")
