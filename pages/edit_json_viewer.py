# -*- coding: utf-8 -*-
"""멀티페이지 'JSON 편집기' 진입점.

실제 편집기는 ``daily_english_2024/pages/edit_json_viewer.py`` 에 있다.
루트 ``app.py`` 로 배포해도 사이드바의 편집기 페이지가 그대로 동작하도록 연결만 한다.
"""

import os
import runpy
import sys

import streamlit as st

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP_DIR = os.path.join(ROOT_DIR, "daily_english_2024")

if APP_DIR not in sys.path:
    sys.path.insert(0, APP_DIR)

# 원본 편집기는 st.experimental_rerun() 을 쓰는데, 이 함수는 Streamlit 1.37 부터
# 없어졌다. 원본 파일은 손대지 않고, 없을 때만 st.rerun 으로 연결해 준다.
if not hasattr(st, "experimental_rerun"):
    st.experimental_rerun = st.rerun

runpy.run_path(os.path.join(APP_DIR, "pages", "edit_json_viewer.py"), run_name="__main__")
