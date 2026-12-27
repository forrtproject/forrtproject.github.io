+++
widget = "blank"
headless = true
active = true
weight = 5

title = "JUST-OS Chatbot"
subtitle = ""

[design]
  columns = "1"

[design.background]
  text_color_light = false

[design.spacing]
  padding = ["60px", "0", "60px", "0"]

[advanced]
 css_style = "font-size: 1.25rem;"
 css_class = ""
+++

Ask **JUST-OS** about open science research, teaching materials or FORRT projects. Check the sources before relying on an answer.

{{< just_os_chat >}}

[How JUST-OS uses your data](/privacy/#just-os) · [Report a problem on GitHub](https://github.com/forrtproject/just-os-chatbot/issues). GitHub issues are public. Please leave out transcripts and personal details.

### About JUST-OS

Researchers at the University of Groningen and FORRT started JUST-OS (Judicious User-friendly Support Tool for Open Science) to help people find open science resources. It searches a library of research and FORRT pages and uses Gemma 4 via OpenRouter to write answers.

### Acknowledgements

An earlier version used [OpenScholar](https://huggingface.co/OpenSciLM/Llama-3.1_OpenScholar-8B), hosted by the University of Groningen. We thank Akari Asai and colleagues at the University of Washington and the Allen Institute for AI (Ai2) for releasing the model and its code openly.

### How to cite OpenScholar

If you use or write about the OpenScholar version of JUST-OS, please also cite the original paper.

{{< citation-card key="Asai2026OpenScholar" />}}


--- 

{{< just_os_team >}}
