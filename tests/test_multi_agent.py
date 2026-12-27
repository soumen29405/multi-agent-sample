import json, unittest
from unittest.mock import Mock
from multi_agent import run

class AgentTests(unittest.TestCase):
    def test_handoff(self):
        client = Mock()
        client.responses.create.side_effect = [Mock(output_text=x) for x in ("notes","analysis","answer")]
        result = run("task", client, "test-model")
        self.assertEqual(result["reviewer"], "answer")
        self.assertEqual(client.responses.create.call_count, 3)
        self.assertEqual(json.loads(client.responses.create.call_args_list[1].kwargs["input"]), {"researcher":"notes"})
        self.assertEqual(json.loads(client.responses.create.call_args_list[2].kwargs["input"]), {"researcher":"notes","analyst":"analysis"})
    def test_empty(self):
        with self.assertRaises(ValueError): run(" ", Mock())
if __name__ == "__main__": unittest.main()
