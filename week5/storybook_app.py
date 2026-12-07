import json as Json
from pathlib import Path

import streamlit as St

Root = Path(__file__).resolve().parent
Story = Json.loads((Root / 'story.json').read_text(encoding='utf-8'))

St.set_page_config(page_title='The Dreaming City', layout='wide')
St.title('The Dreaming City')
St.caption('A three-scene story generated with GPT-4o, SDXL, and Bark')

for Scene in Story['scenes']:
    Left, Right = St.columns([1, 1])
    with Left:
        St.image(str(Root / f"scene{Scene['id']}_image.png"), width='stretch')
    with Right:
        St.subheader(f"{Scene['id']}. {Scene['title']}")
        St.write(Scene['narration'])
        St.audio(str(Root / f"scene{Scene['id']}_audio.wav"), format='audio/wav')
    St.divider()
