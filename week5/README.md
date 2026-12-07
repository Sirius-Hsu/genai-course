# Week 5 — The Dreaming City

![Scene 1: City of Dreams](storybook_scene1.jpg)

GPT-4o supplies a three-scene story about machines learning to dream. Bark generates the narration, and SDXL illustrates each scene. Scene 2 uses Canny ControlNet. Streamlit reads the saved story and presents its images, narration, and audio players.

## Files

| File | Content |
|---|---|
| `notebook.ipynb` | Generation workflow, saved outputs, and reflection |
| `story.json` | Scene titles, narration, image prompts, voices, cues, and seeds |
| `scene1_audio.wav`–`scene3_audio.wav` | Three Bark narrations |
| `scene1_image.png`–`scene3_image.png` | Three SDXL illustrations, each 1024 × 768 pixels |
| `storybook_app.py`, `requirements.txt` | Streamlit application and its dependency |
| `reflection.md` | Alignment analysis, synchronization design, prompt revision, and cost estimates |
| `storybook_scene1.jpg`–`storybook_scene3.jpg` | Screenshots of the three displayed scenes |

## View the Storybook

Keep the files together and run these commands from the `week5` folder:

```bash
python -m pip install -r requirements.txt
python -m streamlit run storybook_app.py
```

The application reads the supplied files without generating new content. The notebook records the generation process using a CUDA GPU and the Colab secret `OpenAI`. Its story cell calls GPT-4o and writes `story.json`; subsequent media cells save the corresponding audio and images.

## Results

| Scene | Title | Audio duration |
|---|---|---:|
| 1 | City of Dreams | 4.44 s |
| 2 | Awakening Vision | 7.53 s |
| 3 | Stories of Tomorrow | 13.75 s |

Scene 3 exceeds the required 2–8-second audio range. Its requested `[music]` cue produced no audible music. Its image shows the book resting on a surface, conflicting with the floating action in the narration. The reflection analyzes these limitations.

![Scene 2: Awakening Vision](storybook_scene2.jpg)

![Scene 3: Stories of Tomorrow](storybook_scene3.jpg)
