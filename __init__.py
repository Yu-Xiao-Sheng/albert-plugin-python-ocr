# -*- coding: utf-8 -*-
"""
Extract text from screen captures, clipboard images, or files using Tesseract OCR.

Synopsis: ocr [image_file_path]
"""

import os
import subprocess
import tempfile
from pathlib import Path
from time import sleep

from albert import *

md_iid = "5.0"
md_version = "1.1.0"
md_name = "OCR"
md_description = "Extract text from images using Tesseract OCR"
md_license = "CC-BY-NC-SA-4.0"
md_url = "https://github.com/Yu-Xiao-Sheng/albert-plugin-python-ocr"
md_authors = ["@Yu-Xiao-Sheng"]
md_exec_dependencies = ["tesseract", "xclip"]


class Plugin(PluginInstance, GeneratorQueryHandler):

    def __init__(self):
        PluginInstance.__init__(self)
        GeneratorQueryHandler.__init__(self)

        self._lang = self.readConfig('lang', str)
        if self._lang is None:
            self._lang = 'chi_sim+eng'

    @staticmethod
    def screenIcon():
        return Icon.image(Path(__file__).parent / "ocr_screen.png")

    @staticmethod
    def clipboardIcon():
        return Icon.image(Path(__file__).parent / "ocr_clipboard.png")

    @property
    def lang(self):
        return self._lang

    @lang.setter
    def lang(self, value):
        self._lang = value
        self.writeConfig('lang', value)

    def defaultTrigger(self):
        return 'ocr '

    def synopsis(self, s):
        return "[image_file_path]"

    def configWidget(self):
        return [
            {
                'type': 'label',
                'text': __doc__.strip(),
                'widget_properties': {'textFormat': 'Qt::MarkdownText'}
            },
            {
                'type': 'lineedit',
                'property': 'lang',
                'label': 'Tesseract language (e.g., chi_sim+eng, eng)',
            }
        ]

    def items(self, ctx):
        query = ctx.query.strip()

        if not query:
            yield self._capture_items()
            return

        for _ in range(30):
            sleep(0.01)
            if not ctx.isValid:
                return

        expanded = os.path.expanduser(query)
        if os.path.isfile(expanded):
            yield self._ocr_file_items(expanded)
        else:
            yield self._capture_items()

    def _capture_items(self):
        capture_actions = []
        clipboard_actions = []

        if havePasteSupport():
            capture_actions.append(
                Action("capture_paste", "Capture & Paste",
                       self._do_capture_paste))
            clipboard_actions.append(
                Action("clip_paste", "OCR & Paste",
                       self._do_clipboard_paste))

        capture_actions.append(
            Action("capture_copy", "Capture & Copy to clipboard",
                   self._do_capture_copy))
        clipboard_actions.append(
            Action("clip_copy", "OCR & Copy to clipboard",
                   self._do_clipboard_copy))

        return [
            StandardItem(
                id="ocr-capture",
                text="OCR Screen Area",
                subtext="Select an area on screen to capture and extract text",
                icon_factory=Plugin.screenIcon,
                actions=capture_actions,
            ),
            StandardItem(
                id="ocr-clipboard",
                text="OCR Clipboard Image",
                subtext="Extract text from image currently in clipboard",
                icon_factory=Plugin.clipboardIcon,
                actions=clipboard_actions,
            ),
        ]

    def _ocr_file_items(self, filepath):
        try:
            result = subprocess.run(
                ['tesseract', filepath, 'stdout', '-l', self._lang],
                capture_output=True, text=True, timeout=30,
            )
            text = result.stdout.strip()

            if text:
                actions = []
                if havePasteSupport():
                    actions.append(Action(
                        "paste", "Copy & Paste",
                        lambda t=text: setClipboardTextAndPaste(t)))
                actions.append(Action(
                    "copy", "Copy to clipboard",
                    lambda t=text: setClipboardText(t)))

                return [StandardItem(
                    id="ocr-file-result",
                    text=text.split('\n')[0][:100],
                    subtext=f"{len(text)} characters extracted",
                    icon_factory=Plugin.screenIcon,
                    actions=actions,
                )]

            return [StandardItem(
                id="ocr-file-empty",
                text="No text detected",
                subtext="Tesseract found no text in the image",
                icon_factory=Plugin.screenIcon,
            )]

        except Exception as e:
            return [StandardItem(
                id="ocr-file-error",
                text="OCR Error",
                subtext=str(e)[:100],
                icon_factory=Plugin.screenIcon,
            )]

    def _do_capture_copy(self):
        self._run_pipeline('capture', paste=False)

    def _do_capture_paste(self):
        self._run_pipeline('capture', paste=True)

    def _do_clipboard_copy(self):
        self._run_pipeline('clipboard', paste=False)

    def _do_clipboard_paste(self):
        self._run_pipeline('clipboard', paste=True)

    def _run_pipeline(self, mode, paste=False):
        tmpimg = os.path.join(tempfile.gettempdir(), 'albert_ocr_img.png')
        tmpout = os.path.join(tempfile.gettempdir(), 'albert_ocr_out')
        lang = self._lang

        if mode == 'capture':
            capture = (
                f'sleep 0.3 && '
                f'if command -v maim >/dev/null 2>&1; then '
                f'maim -s -b 3 -c 0.5,0.8,1.0,0.8 {tmpimg}; '
                f'else scrot --select {tmpimg}; fi'
            )
        else:
            capture = f'xclip -selection clipboard -t image/png -o > {tmpimg}'

        paste_cmd = ' && xdotool key ctrl+v' if paste else ''

        success_notify = (
            f'notify-send "OCR 识别完成 · 已复制到剪贴板" '
            f'"$(head -c 500 {tmpout}.txt | head -5)" -t 8000'
        )
        error_notify = 'notify-send "OCR 失败" "操作已取消或识别失败" -t 3000'

        script = (
            f'{{ '
            f'{capture} && '
            f'tesseract {tmpimg} {tmpout} -l {lang} 2>/dev/null && '
            f'xclip -selection clipboard < {tmpout}.txt'
            f'{paste_cmd} && '
            f'{success_notify}; '
            f'}} || {error_notify}; '
            f'rm -f {tmpimg} {tmpout}.txt'
        )

        subprocess.Popen(['bash', '-c', script], start_new_session=True)
