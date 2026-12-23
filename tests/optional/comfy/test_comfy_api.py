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
# an option with a required socket, a seed (its control value is saved after it) and a string
PAID_ON = {"required": {"images": widget("COMFY_AUTOGROW_V3"), "seed": widget("INT")},
           "optional": {"negative_prompt": widget("STRING")}}
GENERATE = {"Generate": {"input": {"required": {
    "model": ["COMFY_DYNAMICCOMBO_V3", {"options": [{"key": "m", "inputs": PAID_ON}]}]}}}}
# a combo inside an option, with its own option's widget, and one more widget after it
FORMAT = ["COMFY_DYNAMICCOMBO_V3", {"options": [{"key": "glb", "inputs": {"required": {"fps": widget("INT")}}}]}]
EXPORT = {"Export": {"input": {"required": {"model": ["COMFY_DYNAMICCOMBO_V3", {"options": [
    {"key": "m", "inputs": {"required": {"format": FORMAT}}}]}], "after": widget("STRING")}}}}
# a widget type the converter does not name, known by its options, then a list value and one more
CUSTOM = {"Custom": {"input": {"required": {
    "frame_rate": ["FLOAT,INT", {"default": 25.0, "widgetType": "FLOAT"}],
    "color_palette": ["COLORS", {"default": []}],
    "after": widget("INT")}}}}


class DynamicComboOptionalWidgets(unittest.TestCase):
    """Saved values hold a chosen option's optional sub-widgets after its required ones."""
    # prompt, sampling_mode, temperature, top_p, seed, presence_penalty, thinking, use_default_template
    SAVED = ["a cat", "on", 0.7, 0.95, 1234, 1.5, True, False]
    EXPECTED = {"prompt": "a cat", "sampling_mode": "on", "sampling_mode.temperature": 0.7,
                "sampling_mode.top_p": 0.95, "sampling_mode.seed": 1234,
                "sampling_mode.presence_penalty": 1.5, "thinking": True, "use_default_template": False}

    def convert(self, values, info=TEXT_GENERATE):
        node = {"id": 1, "type": next(iter(info)), "widgets_values": values}
        with mock.patch.object(C, "_object_info", info):
            return C.to_api({"nodes": [node], "links": []})["1"]["inputs"]

    def test_a_save_without_mtp_sends_none(self):
        self.assertEqual(self.convert(self.SAVED), self.EXPECTED)

    def test_a_saved_mtp_lands_in_mtp(self):
        self.assertEqual(self.convert(self.SAVED + ["off"]), dict(self.EXPECTED, mtp="off"))

    def test_an_options_sockets_and_control_values_are_read_as_a_nodes_own(self):
        self.assertEqual(self.convert(["m", 42, "randomize", "blurry"], GENERATE),
                         {"model": "m", "model.seed": 42, "model.negative_prompt": "blurry"})

    def test_a_combo_inside_an_option_is_opened_too(self):
        self.assertEqual(self.convert(["m", "glb", 24, "x"], EXPORT),
                         {"model": "m", "model.format": "glb", "model.format.fps": 24, "after": "x"})


class CustomWidgetTypes(unittest.TestCase):
    def test_their_saved_values_are_sent_and_a_list_is_not_read_as_a_link(self):
        node = {"id": 1, "type": "Custom", "widgets_values": [24.0, ["#000000", "#ffffff"], 1]}
        with mock.patch.object(C, "_object_info", CUSTOM):
            sent = C.to_api({"nodes": [node], "links": []})["1"]["inputs"]
        self.assertEqual(sent, {"frame_rate": 24.0, "color_palette": {"__value__": ["#000000", "#ffffff"]},
                                "after": 1})


if __name__ == "__main__":
    unittest.main()
