# -*- coding: utf-8 -*-
"""Streamlit 진입점(app.py).

실제 앱은 하위 폴더의 ``daily_english_2024/daily_english_2024.py`` 에 있으며,
이 파일은 저장소 루트에 ``app.py`` 하나만 지정해도 그대로 실행되도록 연결만 한다.
(원본 파일은 그대로 유지)

- 원본 앱은 ``from config import DATA_PATH, AUDIO_DIR`` 로 같은 폴더의 config.py 를
  불러오므로, 실행 전에 그 폴더를 import 경로에 추가한다.
- Streamlit 은 화면을 갱신할 때마다 이 파일을 다시 실행하기 때문에
  ``import`` 대신 ``runpy.run_path`` 로 원본 스크립트를 매번 새로 실행한다.
"""

import os
import runpy
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.join(BASE_DIR, "daily_english_2024")

if APP_DIR not in sys.path:
    sys.path.insert(0, APP_DIR)

runpy.run_path(os.path.join(APP_DIR, "daily_english_2024.py"), run_name="__main__")
