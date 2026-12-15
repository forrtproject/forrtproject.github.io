+++
# A Demo section created with the Blank widget.
# Any elements can be added in the body: https://sourcethemes.com/academic/docs/writing-markdown-latex/
# Add more sections by duplicating this file and customizing to your requirements.

widget = "blank"  # See https://sourcethemes.com/academic/docs/page-builder/
headless = true  # This file represents a page section.
active = true  # Activate this widget? true/false
weight = 2  # Order that this section will appear.

title = "Lesson Plans"
subtitle = ""

[design]
  # Choose how many columns the section has. Valid values: 1 or 2.
  columns = "1"

[design.background]
  # Apply a background color, gradient, or image.
  #   Uncomment (by removing `#`) an option to apply it.
  #   Choose a light or dark text color by setting `text_color_light`.
  #   Any HTML color name or Hex value is valid.

  # Background color.
  # color = "#fefdf6"
  # color = "#69b3a2" # greenish
  
  # Background gradient.
  # gradient_start = "DeepSkyBlue"
  # gradient_end = "SkyBlue"
  
  # Background image.
  # image = "headers/bubbles-wide.webp"  # Name of image in `static/img/`.
  # image_darken = 0.6  # Darken the image? Range 0-1 where 0 is transparent and 1 is opaque.
  # image_size = "cover"  #  Options are `cover` (default), `contain`, or `actual` size.
  # image_position = "center"  # Options include `left`, `center` (default), or `right`.
  # image_parallax = true  # Use a fun parallax-like fixed background effect? true/false

  # Text color (true=light or false=dark).
  text_color_light = false

[design.spacing]
  # Customize the section spacing. Order is top, right, bottom, left.
  padding = ["60px", "0", "60px", "0"]

[advanced]
 # Custom CSS. 
 css_style = ""
 
 # CSS class.
 css_class = ""
+++

<!-- Layout (assets/css/sections.css, "Lesson plans"): on a wide screen the introduction, with a pale education
     panel beside it holding the way into the whole collection and the quieter routes for writing a plan and for
     feedback; on a phone the lessons follow the introduction straight away and that panel comes after them. The
     effect sizes plan leads the OSF plans with its teaching sequence, taken from LessonPlans1.pdf, and its first page.
     Then the external plans beside the PhD workshop, contributing beside feedback, the filterable pedagogical
     activities with their credit and additional resources, and the background. -->
<div class="lesson-plan-top">
<div class="lesson-plan-intro">

## Topics

You can find *all lesson plans* in FORRT's OSF repository, and here's one example about [Interpreting effect sizes and confidence intervals](LessonPlans1.pdf) and another on [Prediction Markets](LessonPlans2.pdf).

Each has suitable context: (e.g., entry-level/undergraduate/postgraduate), total time: (e.g., 1 hour, 2 hours, 1 day, etc.), pre-requisites, related resources (e.g. slides, assignment materials, lecture recordings, etc), learning outcomes, broken down per activity length (10min, 30min, etc.). Here are all the topics for which we have prepared Lesson Plans so far:

</div>
<aside class="lesson-plan-routes" aria-label="Ways in">

{{< area_plate "education" >}}

{{< action_cards >}}
Browse all lesson plans | The full collection in FORRT's OSF repository | https://osf.io/th254/
{{< /action_cards >}}

<p class="lesson-plan-route"><strong>Writing a lesson plan?</strong> <a href="https://docs.google.com/document/d/1OMyhKBUUceJHvZRJ0lNSclDXBcoYpQQDCn-zJ_2teXI/edit">Use the template <i class="fas fa-external-link-alt" aria-hidden="true"></i><span class="visually-hidden"> (another website)</span></a> or <a href="https://docs.google.com/spreadsheets/d/1LGdBFlOCFqyfV7NUx11oUjkqR-aVZpWVGCn8RTiQQuk">add your idea to the Table of Activities <i class="fas fa-external-link-alt" aria-hidden="true"></i><span class="visually-hidden"> (another website)</span></a>. <a href="#contribute">How to contribute</a></p>
<p class="lesson-plan-route"><strong>Taught with one?</strong> <a href="#feedback">Give us feedback</a></p>

</aside>
<div class="lesson-plan-list">

<section class="lesson-plan-group lesson-plan-osf" aria-labelledby="in-the-osf-repository">

### In the OSF repository

<div class="lesson-plan-feature">
<div class="lesson-plan-feature-main">
<p class="lesson-plan-feature-title"><a href="https://osf.io/8jmbu/" target="_blank" rel="noopener">Interpreting effect sizes and confidence intervals</a></p>
<dl class="lesson-plan-facts">
<div><dt>Suitable context</dt><dd>Undergraduate students/possibly postgraduate</dd></div>
<div><dt>Total time</dt><dd>~ 1 hour</dd></div>
</dl>
<p class="lesson-plan-open"><a href="LessonPlans1.pdf">Open the whole plan (PDF)</a></p>
</div>
<div class="lesson-plan-sequence">
<h4>Teaching sequence</h4>
<ol>
<li><span class="lesson-plan-time">20 minutes</span><span>Introduction to effect sizes</span></li>
<li><span class="lesson-plan-time">10 minutes</span><span>Visualize effect sizes using the shiny app for Cohen’s d</span></li>
<li><span class="lesson-plan-time">20 minutes</span><span>Introduction to confidence intervals</span></li>
<li><span class="lesson-plan-time">10 minutes</span><span>Visualize confidence intervals using the shiny app</span></li>
</ol>
<p class="lesson-plan-extra"><strong>Extra seminar (e.g. 1 hour):</strong> Tutorial on how to compute Cohen’s d and confidence intervals in R</p>
</div>
<figure class="lesson-plan-sample"><a href="LessonPlans1.pdf"><img src="LessonPlansTemplate.webp" alt="The first page of the lesson plan on interpreting effect sizes and confidence intervals: a table giving the suitable context, total time, prerequisites, related resources and learning outcomes, then the activities with their timings and instructor notes." width="1218" height="1530" loading="lazy"></a><figcaption>The first page, in the template’s format.</figcaption></figure>
</div>

- [Registered Replication Report](https://osf.io/2znr4/)
- [How to be critical not cynical](https://osf.io/7qz38/)
- [Intro to Open Science lesson plan](https://osf.io/d8ctf)
- [Understanding the replication crisis with app activities](https://osf.io/cwaqj/)
- [Dodgy papers](https://osf.io/hrzwj/)
- [Research paradigms and open science](https://osf.io/r8ymj/)
- [Open Data and Qualitative Research](https://osf.io/nyfqx/)
- [Diversity and inclusion in (br)open science](https://osf.io/r6qsw/)
- [Differentiating between correlation vs causation](https://osf.io/fvnj5)

</section>
<section class="lesson-plan-group lesson-plan-nd" aria-labelledby="in-the-neurodiversity-lesson-bank">

### In the Neurodiversity lesson bank

<div class="lesson-plan-nd-split">
<div class="lesson-plan-nd-online">

#### Online lessons

- [Implicit Bias](../neurodiversity-lessonbank/implicit_bias/)
- [Diversity as one of the core values of Open Science](../neurodiversity-lessonbank/community-psychology-diversity/)
- [Diversity and research](../neurodiversity-lessonbank/diversity-and-research/)
- [Oppression and Power](../neurodiversity-lessonbank/masterstools/)
- [Generalizability Crisis](../neurodiversity-lessonbank/generalizability/)

</div>
<div class="lesson-plan-nd-pdfs">

#### Lesson plans (PDF) with companion texts

- [The myth of the normality: How neurodiversity dismantles the generalisability crisis](../neurodiversity-lessonbank/Lesson_Plans/The_myth_of_the_normality_How_neurodiversity_dismantles_the_generalisability_crisis.pdf)
  <span class="lesson-plan-texts">Companion texts: [AMA Journal of Ethics](https://journalofethics.ama-assn.org/article/myth-normal-brain-embracing-neurodiversity/2015-04) · [Behavioral and Brain Sciences](https://www.cambridge.org/core/journals/behavioral-and-brain-sciences/article/abs/generalizability-crisis/AD386115BA539A759ACB3093760F4824)</span>
- [Neurodiversity Culture and Teaching](../neurodiversity-lessonbank/Lesson_Plans/Neuro_para.pdf)
  <span class="lesson-plan-texts">Companion text: [Academic Exchange Quarterly](http://web.archive.org/web/20240802211120/https://www.rapidintellect.com/AEQweb/ed-5971.pdf)</span>
- [Avoiding ableist language to diversify OS](../neurodiversity-lessonbank/Lesson_Plans/Avoiding_ableist%20language_to_diversify_open_scholarship.pdf)
  <span class="lesson-plan-texts">Companion text: [Autism in Adulthood](https://doi.org/10.1089/aut.2020.0014)</span>
- [How can Open Scholarship address structural ableism and racism?](../neurodiversity-lessonbank/Lesson_Plans/How_can_we_Open%20Scholarship_to_address_the%20structural_ableism_and_racism_in_our_society.pdf)
  <span class="lesson-plan-texts">Companion texts: [Psychological Science Agenda](https://web.archive.org/web/20210603040606/https://www.apa.org/science/about/psa/2019/02/open-science) · [Disability and Rehabilitation](https://doi.org/10.1080/09638288.2023.2173315)</span>
- [Diversity in open scholarship from a neurodivergent perspective](../neurodiversity-lessonbank/Lesson_Plans/Diversity_open%20scholarship_with_a_neurodivergent_perspective.pdf)
  <span class="lesson-plan-texts">Companion text: [Bridging Neurodiversity and Open Scholarship (MetaArXiv)](https://doi.org/10.31222/osf.io/k7a9p)</span>

</div>
</div>

</section>
<div class="lesson-plan-row">
<section class="lesson-plan-group lesson-plan-phd" id="open-research-phd" aria-labelledby="for-phd-researchers">

### For PhD researchers

- [Open Research in Practice: Building Confidence to Act, Community to Thrive and Skills for Life](LessonPlan_OpenResearchPhD.pdf) <span class="lesson-plan-kind">Lesson plan (PDF)</span>
  <span class="lesson-plan-texts">Also: [editable Word version](LessonPlan_OpenResearchPhD.docx) · [workshop slides on OSF](https://osf.io/82t9c/overview) · Abbie Cahoon describes how the workshop was designed and evaluated in [an Educators' Corner post](/educators-corner/025-active-learning-open-research-phd/)</span>

</section>
<section class="lesson-plan-group lesson-plan-external" aria-labelledby="relevant-external-lesson-plans">

### Relevant External Lesson Plans

* United Nations' Sustainable Development Goals (SDG) [Open Pedagogy](https://tru.arcabc.ca/islandora/object/unsdg%3Aroot) has several lesson plans on how to teach about the UN's SDGs (e.g., SDG 04: Quality Education, SDG 05: Gender Equality, SDG 08: Decent Work and Economic Growth, SDG 10: Reduced Inequalities, SDG 16: Peace, Justice, and Strong Institutions and more.)

</section>
</div>
</div>
</div>

<div class="lesson-plan-pair">
<div>

## Contribute

You can contribute to the collection of Lesson Plans by adding your ideas to the [Activities tab of our Google sheet](https://docs.google.com/spreadsheets/d/1LGdBFlOCFqyfV7NUx11oUjkqR-aVZpWVGCn8RTiQQuk/edit#gid=0). Furthermore, if you would like your lesson plans to be included among the several others [in this OSF repository](https://osf.io/th254/), please use the [Lesson Plan's template](https://docs.google.com/document/d/1OMyhKBUUceJHvZRJ0lNSclDXBcoYpQQDCn-zJ_2teXI/edit) and contact Madeleine Pownall or Flavio Azevedo at FORRT's slack channel. Or feel free to email [info@forrt.org](mailto:info@forrt.org).

We hope to keep producing more Lesson Plans, so please check this space. Your ideas help empower educators and stakeholders with high quality and accessible lesson plans (and educational materials) to accelerate institutional change towards the integration of open and reproducible science into Higher Education curricula!

</div>
<div class="lesson-plan-panel">

## Feedback

Please consider [giving us your feedback (critical or otherwise) when using these materials so that we can learn how to improve these resources](https://docs.google.com/forms/d/e/1FAIpQLSckPkeCR6_hsmxqV9yQ66oLgLOhnnHBrk4ejgIBTsOQ0mZ6gg/viewform?usp=sf_link). 

{{< gform src="1FAIpQLSckPkeCR6_hsmxqV9yQ66oLgLOhnnHBrk4ejgIBTsOQ0mZ6gg" width="100%" height="700px" alt="Loading..." >}}

</div>
</div>

<div class="lesson-plan-sheet">

## Pedagogical Activities

Suggest an activity in [FORRT's Table of Activities (Google Sheets)](https://docs.google.com/spreadsheets/d/1LGdBFlOCFqyfV7NUx11oUjkqR-aVZpWVGCn8RTiQQuk/edit#gid=0); reviewed suggestions are added here.

{{< lesson_activities >}}

<div class="lesson-plan-pair lesson-plan-sheet-foot">
<section class="lesson-plan-additional" aria-labelledby="additional-resources">

### Additional resources

- [Course syllabi for open and reproducible methods <i class="fas fa-external-link-alt" aria-hidden="true"></i><span class="visually-hidden"> (another website)</span>](https://osf.io/vkhbt/)
- [Introduction to preregistration lecture by SIOS <i class="fas fa-external-link-alt" aria-hidden="true"></i><span class="visually-hidden"> (another website)</span>](https://osf.io/p4g53/)
- [Presentation with open science teaching formats <i class="fas fa-external-link-alt" aria-hidden="true"></i><span class="visually-hidden"> (another website)</span>](https://docs.google.com/presentation/d/1KbysZCt7C-RDE7v8Sa_aIB14ZQGTwhe5k2TZrJOHCM0/edit)
- [FAIRsharing](https://fairsharing.org/), a registry of repositories, standards and data policies
- Journals on teaching psychology: Teaching of Psychology (Scholarly Teaching Corner), Scholarship of Teaching and Learning in Psychology, Psychology Teaching Review and Psychology Learning and Teaching

</section>
<div class="lesson-plan-panel">

### Contributorship

In line with principles enshrined in FORRT, this google-sheet is an open online contributorship project. The work of all contributors is valued and formally recognized. With this, we hope to expand the scope and diversity of FORRT’s mission and its team.

These resources were created as part of the Society for Improving Psychological Science (SIPS) hackathon at the 2021 Annual Conference, and we detail this collaborative process in the [article](https://doi.org/10.1037/stl0000307).

</div>
</div>

</div>

## Motivation

<div class="lesson-plan-motivation">

Developing educational resources is essential to facilitate engagement with, adherence to, and learning of research transparency, {{< term "Replicability" "replicability" >}}, openness, and {{< term "Reproducibility" "reproducibility" >}}. Despite the growing awareness of the benefits of training reproducible methods within undergraduate and postgraduate curricula, there remains a lack of systematic incorporation of open scholarship practices in taught courses across Higher Education. While many pedagogical resources are regularly developed for this purpose, they are not often openly and actively shared with the wider community. While the potential reasons for this are diverse, one reason may be the dearth of available ready-to-use educational resources. 

To support instructors aiming to bridge that gap, FORRT's community built open educational resources that can be integrated into taught courses ‘out of the box’. As creating or changing course content can be onerous and time-consuming, we aimed to make evidence-based, high-quality lesson plans and activities available to teaching faculty, thus reducing the labour required to develop and implement open scholarship content.

We compiled lesson plans and activities, and categorized them based on their theme, learning outcome, and method of delivery, which are made publicly available here.

<aside class="lesson-plan-article">

Lastly, accompanying the Lesson Plans, FORRT’s team wrote a short manuscript entitled ["Embedding open and reproducible teaching into undergraduate training"](https://psyarxiv.com/fgv79) [(OA Postprint)](https://doi.org/10.31234/osf.io/fgv79) which was published in the APA's [Scholarship of Teaching and Learning in Psychology](https://doi.org/10.1037/stl0000307), where we describe and openly share a bank of teaching resources and lesson plans on the broad topics of open scholarship, open science, replication, and reproducibility that can be readily integrated into taught courses.

{{< expand "Read the article's abstract" >}}

<br>
<div style="text-align: justify">
<ul>

Recently, there has been a growing emphasis on embedding open and reproducible approaches into research. One essential step in accomplishing this larger goal is to embed such practices into undergraduate and postgraduate research training. However, this often requires substantial time and resources to implement. Also, while many pedagogical resources are regularly developed for this purpose, they are not often openly and actively shared with the wider community. The creation and public sharing of open educational resources is useful for educators who wish to embed open scholarship and reproducibility into their teaching and learning. In this article, we describe and openly share a bank of teaching resources and lesson plans on the broad topics of open scholarship, open science, replication, and reproducibility that can be integrated into taught courses, to support educators and instructors. These resources were created as part of the Society for Improving Psychological Science (SIPS) hackathon at the 2021 Annual Conference, and we detail this collaborative process in the article. By sharing these open pedagogical resources, we aim to reduce the labour required to develop and implement open scholarship content to further the open scholarship and open educational materials movement.

</ul></div>

{{< /expand >}}

</aside>

</div>
