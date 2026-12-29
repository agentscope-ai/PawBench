import unittest
from unittest.mock import patch

from pawbench.utils import token_counter


class TokenCounterTest(unittest.TestCase):
    @unittest.skipUnless(token_counter._TIKTOKEN_AVAILABLE, "requires tiktoken")
    def test_special_token_literals_in_tool_output_are_text(self):
        # A local vocabulary keeps this test independent of encoding downloads.
        encoder = token_counter._tiktoken.Encoding(
            name="test", pat_str=r".+", mergeable_ranks={bytes([i]): i for i in range(256)},
            special_tokens={"<|endoftext|>": 256},
        )
        output = "example: <|endoftext|>"
        with patch.object(token_counter, "_get_encoder", return_value=encoder):
            usage = token_counter.estimate_usage_from_transcript([
                {"role": "tool", "content": output},
                {"role": "assistant", "content": "ok"},
            ])
        self.assertEqual(usage["prompt_tokens"], len(output))
        self.assertEqual(usage["completion_tokens"], 2)
        self.assertEqual(usage["total_tokens"], len(output) + 2)
