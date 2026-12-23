"""Tests for comfy_api.py's UI-to-API conversion, against a made-up object_info: no ComfyUI.

usage: python -m unittest test_comfy_api -v
"""
import os
import sys
import unittest
from unittest import mock

CODE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'optional', 'comfy')
sys.path.insert(0, CODE)
import comfy_api as C  # noqa: E402


def widget(typ):
    return [typ, {}]


SAMPLING_ON = {
    "required": {name: widget("FLOAT") for name in ("temperature", "top_p")} | {"seed": widget("INT")},
    # a socket among the optional sub-inputs: it has no saved value
    "optional": {"image": widget("IMAGE"), "presence_penalty": widget("FLOAT")},
}
TEXT_GENERATE = {"TextGenerate": {"input": {
    "required": {
        "clip": widget("CLIP"),
        "prompt": widget("STRING"),
        "sampling_mode": ["COMFY_DYNAMICCOMBO_V3", {"options": [{"key": "on", "inputs": SAMPLING_ON}]}],
    },
    "optional": {
        "thinking": widget("BOOLEAN"),
        "use_default_template": widget("BOOLEAN"),
        "mtp": ["COMBO", {"default": "auto"}],
    },
}}}


class DynamicComboOptionalWidgets(unittest.TestCase):
    """Saved values hold a chosen option's optional sub-widgets after its required ones."""
    # prompt, sampling_mode, temperature, top_p, seed, presence_penalty, thinking, use_default_template
    SAVED = ["a cat", "on", 0.7, 0.95, 1234, 1.5, True, False]
    EXPECTED = {"prompt": "a cat", "sampling_mode": "on", "sampling_mode.temperature": 0.7,
                "sampling_mode.top_p": 0.95, "sampling_mode.seed": 1234,
                "sampling_mode.presence_penalty": 1.5, "thinking": True, "use_default_template": False}

    def convert(self, values):
        node = {"id": 1, "type": "TextGenerate", "widgets_values": values}
        with mock.patch.object(C, "_object_info", TEXT_GENERATE):
            return C.to_api({"nodes": [node], "links": []})["1"]["inputs"]

    def test_a_save_without_mtp_sends_none(self):
        self.assertEqual(self.convert(self.SAVED), self.EXPECTED)

    def test_a_saved_mtp_lands_in_mtp(self):
        self.assertEqual(self.convert(self.SAVED + ["off"]), dict(self.EXPECTED, mtp="off"))


if __name__ == "__main__":
    unittest.main()
