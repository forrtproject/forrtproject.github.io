+++
# A Demo section created with the Blank widget.
# Any elements can be added in the body: https://sourcethemes.com/academic/docs/writing-markdown-latex/
# Add more sections by duplicating this file and customizing to your requirements.

widget = "blank"  # See https://sourcethemes.com/academic/docs/page-builder/
headless = true  # This file represents a page section.
active = true  # Activate this widget? true/false
weight = 10  # Order that this section will appear.

title = "Contributors"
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

  # Choose how many columns the section has. Valid values: '1' or '2'.
# columns = '2'

[design.spacing]
  # Customize the section spacing. Order is top, right, bottom, left.
  padding = ["60px", "0", "60px", "0"]

[advanced]
 # Custom CSS. 
 css_style = ""
 
 # CSS class.
 css_class = ""

+++

<div class="contributors-head">
<div class="contributors-intro clamp-desc" data-clamp-name="FORRT's contributors">

FORRT is driven by a **large and diverse community of contributors** that shape one or more of our projects. Below are everyone's recorded contributions; many people also help run the community. You can find out more about the scale of contributions at FORRT, including an interactive network graph, on our <a href="/contributor-analysis">contributor analysis</a> page. Use the link icon beside any name to copy a direct link to their contributions.

</div>

<div id="filter-menu">
  <h2>Find contributors</h2>
  <div class="filter-grid">
    <div class="filter-field filter-name" hidden>
      <label for="name-search">Name</label>
      <input id="name-search" type="search" autocomplete="off" spellcheck="false" placeholder="Search names" aria-describedby="contributor-count">
    </div>
    <div class="filter-field filter-role">
      <label for="role-select">Role</label>
      <select id="role-select">
        <option value="">All roles</option>
      </select>
    </div>
    <div class="filter-field filter-project">
      <label for="project-select">Project</label>
      <select id="project-select">
        <option value="">All projects</option>
      </select>
    </div>
    <div class="filter-field filter-apply">
      <button id="apply-filter" type="button">Apply filter</button>
    </div>
  </div>
  <div id="active-contributor-filters" class="contributor-active-filters" hidden></div>
  <p id="contributor-count" class="contributor-count" hidden></p>
</div>
</div>

<div id="filtered-view" style="display: none;"></div>

<!-- tenzing.py inserts the letter index and the contributors here -->

<section class="project-board" aria-labelledby="project-board-heading">
<h2 id="project-board-heading">The 12 largest projects</h2>
<p class="project-board-hint">By number of contributors. Choose one to see who worked on it, or search all 110 projects above.</p>
<ul class="project-tiles">
<li><a href="?project=forrt-replication-databases-fred-and-flora#contributor-results" data-project="forrt-replication-databases-fred-and-flora"><span class="project-tile-many">231<span class="visually-hidden"> contributors to</span></span> <span class="project-tile-name">FORRT Replication Databases (FReD and FLoRA)</span><span class="project-tile-bar" style="--share:1.000" aria-hidden="true"></span></a></li>
<li><a href="?project=reversals-and-replications#contributor-results" data-project="reversals-and-replications"><span class="project-tile-many">120<span class="visually-hidden"> contributors to</span></span> <span class="project-tile-name">Reversals &amp; Replications</span><span class="project-tile-bar" style="--share:0.519" aria-hidden="true"></span></a></li>
<li><a href="?project=glossary#contributor-results" data-project="glossary"><span class="project-tile-many">112<span class="visually-hidden"> contributors to</span></span> <span class="project-tile-name">Glossary</span><span class="project-tile-bar" style="--share:0.485" aria-hidden="true"></span></a></li>
<li><a href="?project=impact-on-students#contributor-results" data-project="impact-on-students"><span class="project-tile-many">69<span class="visually-hidden"> contributors to</span></span> <span class="project-tile-name">Impact on students</span><span class="project-tile-bar" style="--share:0.299" aria-hidden="true"></span></a></li>
<li><a href="?project=accessible-feedback-in-academia#contributor-results" data-project="accessible-feedback-in-academia"><span class="project-tile-many">62<span class="visually-hidden"> contributors to</span></span> <span class="project-tile-name">Accessible Feedback in Academia</span><span class="project-tile-bar" style="--share:0.268" aria-hidden="true"></span></a></li>
<li><a href="?project=summaries#contributor-results" data-project="summaries"><span class="project-tile-many">58<span class="visually-hidden"> contributors to</span></span> <span class="project-tile-name">Summaries</span><span class="project-tile-bar" style="--share:0.251" aria-hidden="true"></span></a></li>
<li><a href="?project=open-science-in-developing-countries#contributor-results" data-project="open-science-in-developing-countries"><span class="project-tile-many">45<span class="visually-hidden"> contributors to</span></span> <span class="project-tile-name">Open Science in Developing Countries</span><span class="project-tile-bar" style="--share:0.195" aria-hidden="true"></span></a></li>
<li><a href="?project=educators-corner#contributor-results" data-project="educators-corner"><span class="project-tile-many">42<span class="visually-hidden"> contributors to</span></span> <span class="project-tile-name">Educators' Corner</span><span class="project-tile-bar" style="--share:0.182" aria-hidden="true"></span></a></li>
<li><a href="?project=landscape#contributor-results" data-project="landscape"><span class="project-tile-many">36<span class="visually-hidden"> contributors to</span></span> <span class="project-tile-name">Landscape</span><span class="project-tile-bar" style="--share:0.156" aria-hidden="true"></span></a></li>
<li><a href="?project=paper-positive-changes-from-the-replication-crisis#contributor-results" data-project="paper-positive-changes-from-the-replication-crisis"><span class="project-tile-many">31<span class="visually-hidden"> contributors to</span></span> <span class="project-tile-name">Paper: "Positive Changes from the Replication Crisis"</span><span class="project-tile-bar" style="--share:0.134" aria-hidden="true"></span></a></li>
<li><a href="?project=academic-wheel-of-privilege#contributor-results" data-project="academic-wheel-of-privilege"><span class="project-tile-many">26<span class="visually-hidden"> contributors to</span></span> <span class="project-tile-name">Academic Wheel of Privilege</span><span class="project-tile-bar" style="--share:0.113" aria-hidden="true"></span></a></li>
<li><a href="?project=forrt-s-clusters#contributor-results" data-project="forrt-s-clusters"><span class="project-tile-many">24<span class="visually-hidden"> contributors to</span></span> <span class="project-tile-name">FORRT's Clusters</span><span class="project-tile-bar" style="--share:0.104" aria-hidden="true"></span></a></li>
</ul>
</section>

<nav class="contributor-az" aria-label="Contributors by surname">
<a href="#contributors-other">#</a>
<a href="#contributors-a">A</a>
<a href="#contributors-b">B</a>
<a href="#contributors-c">C</a>
<a href="#contributors-d">D</a>
<a href="#contributors-e">E</a>
<a href="#contributors-f">F</a>
<a href="#contributors-g">G</a>
<a href="#contributors-h">H</a>
<a href="#contributors-i">I</a>
<a href="#contributors-j">J</a>
<a href="#contributors-k">K</a>
<a href="#contributors-l">L</a>
<a href="#contributors-m">M</a>
<a href="#contributors-n">N</a>
<a href="#contributors-o">O</a>
<a href="#contributors-p">P</a>
<a href="#contributors-q">Q</a>
<a href="#contributors-r">R</a>
<a href="#contributors-s">S</a>
<a href="#contributors-t">T</a>
<a href="#contributors-u">U</a>
<a href="#contributors-v">V</a>
<a href="#contributors-w">W</a>
<a href="#contributors-x">X</a>
<a href="#contributors-y">Y</a>
<a href="#contributors-z">Z</a>
</nav>

<div id="contributor-list">

<section class="contributor-letter" id="contributors-other">
<h2 class="contributor-letter-heading">#</h2>
<ul class="contributor-rows">

<li class="contributor-group">
  <h3 class="contributor-name"> </h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="flora-explorer" data-roles="validation"><span class="contribution-project">FLoRA Explorer</span> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-a">
<h2 class="contributor-letter-heading">A</h2>
<ul class="contributor-rows">

<li class="contributor-group">
  <h3 class="contributor-name">Mahdi R. Aben Ahmed</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-arabic-translation" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/glossary/arabic/">Glossary - Arabic Translation</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Luz Acera</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-summaries" data-roles="project-manager"><a href="https://forrt.org/summaries/">Team Summaries</a> <span class="contribution-roles">Project manager</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-9364-4988">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-9364-4988">Balazs Aczel</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-glossary-phase-1" data-roles="project-co-lead"><a href="https://forrt.org/glossary/">Team Glossary | Phase 1</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+1 more project</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0002-8808-2439">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8808-2439">Nadia Adelina</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-3211-6871">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-3211-6871">Susanne Adler</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-editorial-team" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - Editorial Team</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-credit" data-roles="resources,visualization"><a href="https://forrt.org/contributors/">Team Credit</a> <span class="contribution-roles">Resources, Visualization</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Valeria Agostini</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary-italian-translation" data-roles="resources,translation"><span class="contribution-project">Glossary - Italian Translation</span> <span class="contribution-roles">Resources, Translation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Laurence Aitchison</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="reversals-and-replications" data-roles="writing-review-and-editing"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1755-948X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1755-948X">Sriraj Aiyer</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation,validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2415-6662">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2415-6662">Clara Akpan</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-4776-9138">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-4776-9138">Semih C. Aktepe</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Samuel Alarie</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3412-4311">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3412-4311">Nihan Albayrak-Aydemir</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,translation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Translation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,resources,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+3 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0003-1988-0661">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1988-0661">Alaa Aldoh</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-lesson-plans" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/lesson-plans/">FORRT Lesson Plans</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="project-manager,data-curation,investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Project manager, Data curation, Investigation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="project-manager,data-curation,investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Project manager, Data curation, Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-6994-7222">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6994-7222">Hala M. Alghamdi</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-arabic-translation" data-roles="resources,supervision,writing-review-and-editing"><a href="https://forrt.org/glossary/arabic/">Glossary - Arabic Translation</a> <span class="contribution-roles">Resources, Supervision, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3810-5978">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3810-5978">Ali H. Al-Hoorie</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary-arabic-translation" data-roles="resources,supervision,writing-review-and-editing"><a href="https://forrt.org/glossary/arabic/">Glossary - Arabic Translation</a> <span class="contribution-roles">Resources, Supervision, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+4 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="landscape" data-roles="data-curation,investigation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation, Investigation</span></li>
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0002-8021-0344">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8021-0344">Veronica Allen</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources</span></li>
    <li class="contribution" data-projects="neurodiversity-annotated-reading-list" data-roles="investigation"><a href="https://elifesciences.org/articles/102467">Neurodiversity Annotated Reading List</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="team-outreach" data-roles="conceptualization,investigation,methodology,resources,visualization"><span class="contribution-project">Team Outreach</span> <span class="contribution-roles">Conceptualization, Investigation, Methodology, Resources, Visualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0001-1464-4750">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0001-1464-4750">Saad Almajed</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5148-6889">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5148-6889">Joseph Almazan</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-1462-5346">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1462-5346">Ahlam A. Almehmadi</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-arabic-translation" data-roles="formal-analysis,supervision,writing-review-and-editing"><a href="https://forrt.org/glossary/arabic/">Glossary - Arabic Translation</a> <span class="contribution-roles">Formal analysis, Supervision, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3350-1760">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3350-1760">Sarah S. Almutairi</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-arabic-translation" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/arabic/">Glossary - Arabic Translation</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2979-1630">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2979-1630">Nazik N. Alnour</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-arabic-translation" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/arabic/">Glossary - Arabic Translation</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-7476-0561">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-7476-0561">Hiba A. Alomary</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-arabic-translation" data-roles="resources,supervision,writing-review-and-editing"><a href="https://forrt.org/glossary/arabic/">Glossary - Arabic Translation</a> <span class="contribution-roles">Resources, Supervision, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0004-4642-3647">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0004-4642-3647">Amani A. Aloufi</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-arabic-translation" data-roles="resources,supervision,writing-review-and-editing"><a href="https://forrt.org/glossary/arabic/">Glossary - Arabic Translation</a> <span class="contribution-roles">Resources, Supervision, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-0507-9590">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-0507-9590">Awatif K. Alruwaili</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-arabic-translation" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/arabic/">Glossary - Arabic Translation</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-0854-1069">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-0854-1069">Ruwayshid N. Alruwaili</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-arabic-translation" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/glossary/arabic/">Glossary - Arabic Translation</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2154-9460">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2154-9460">Zainab A. Alsuhaibani</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-arabic-translation" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/glossary/arabic/">Glossary - Arabic Translation</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-8466-7328">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-8466-7328">Luisa Altegoer</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="guide-to-carrying-out-replication-studies" data-roles="writing-review-and-editing"><a href="https://lukasroeseler.github.io/replicationresearch_mockup/">Guide to Carrying out Replication Studies</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-6892-4643">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6892-4643">Shilaan Alzahawi</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="project-manager,data-curation,investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Project manager, Data curation, Investigation</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,resources,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="project-manager,data-curation,investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Project manager, Data curation, Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-2558-7779">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-2558-7779">Asma A. Alzahrani</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-arabic-translation" data-roles="resources,supervision,writing-review-and-editing"><a href="https://forrt.org/glossary/arabic/">Glossary - Arabic Translation</a> <span class="contribution-roles">Resources, Supervision, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-4107-8280">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-4107-8280">Hussain M. Alzubaidi</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-arabic-translation" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/arabic/">Glossary - Arabic Translation</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-9822-3648">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-9822-3648">Chimezie O. Amaefule</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="ceres-manuscript" data-roles="writing-review-and-editing"><a href="https://osf.io/preprints/edarxiv/s73xb">CERES Manuscript</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-7322-7412">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-7322-7412">Jamal Amani Rad</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Olavo B. Amaral</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="data-curation,investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Data curation, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0001-8331-9812">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0001-8331-9812">Nora Ammann</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="reversals-and-replications" data-roles="writing-review-and-editing"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-4466-3426">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-4466-3426">Saule Anafinova</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-9511-0496">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-9511-0496">Giorgia Andreolli</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-cohesion" data-roles="project-manager"><span class="contribution-project">Team Cohesion</span> <span class="contribution-roles">Project manager</span></li>
    <li class="contribution" data-projects="team-summaries" data-roles="project-co-lead"><a href="https://forrt.org/summaries/">Team Summaries</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,translation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Translation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="getting-started-with-forrt" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><a href="https://docs.google.com/document/d/17ECRs6J8spO3CU6siheGL8weQ-TzdyAUpXIiIE8cUeI/edit?tab=t.0#heading=h.9uywlkccaw1">Getting Started with FORRT</a> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-cohesion" data-roles="resources,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Team Cohesion</span> <span class="contribution-roles">Resources, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+3 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-educational-resources-chapter" data-roles="writing-review-and-editing"><a href="https://doi.org/10.35542/osf.io/sn693_v2">Open Educational Resources Chapter</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="pedagogies" data-roles="conceptualization,investigation,visualization,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/pedagogies/">Pedagogies</a> <span class="contribution-roles">Conceptualization, Investigation, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="summaries" data-roles="methodology,project-administration,resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Methodology, Project administration, Resources, Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0009-0007-6485-7141">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0007-6485-7141">Timo Angelike</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Farid Anvari</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4433-5622">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4433-5622">Beatrix Arendt</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5766-0489">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5766-0489">Patrícia Arriaga</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="flora-zotero-plugin" data-roles="validation"><a href="https://forrt.org/flora-zotero/">FLoRA Zotero plugin</a> <span class="contribution-roles">Validation</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary-portuguese-translation" data-roles="resources,translation"><span class="contribution-project">Glossary - Portuguese Translation</span> <span class="contribution-roles">Resources, Translation</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+2 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0002-8614-9310">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8614-9310">Sarah Ashcroft-Jones</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="project-co-lead"><a href="https://forrt.org/replication-hub/#:~:text=FORRT%20Replication%20Database%20%28FReD%29">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="adopting-principled-education" data-roles="writing-review-and-editing"><a href="https://forrt.org/adopting/">Adopting Principled Education</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="conceptualization,data-curation,funding-acquisition,project-administration,resources,supervision,validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Conceptualization, Data curation, Funding acquisition, Project administration, Resources, Supervision, Validation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,writing-original-draft"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Writing – original draft</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+3 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="oscars-grant-application" data-roles="conceptualization,investigation,project-administration,resources,validation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">OSCARS Grant Application</span> <span class="contribution-roles">Conceptualization, Investigation, Project administration, Resources, Validation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="open-educational-resources-chapter" data-roles="visualization,writing-review-and-editing"><a href="https://doi.org/10.35542/osf.io/sn693_v2">Open Educational Resources Chapter</a> <span class="contribution-roles">Visualization, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-einstein-2025" data-roles="conceptualization,funding-acquisition,resources,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Team Einstein 2025</span> <span class="contribution-roles">Conceptualization, Funding acquisition, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0003-4717-3438">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4717-3438">Asma A. Assaneea</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-6566-5060">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-6566-5060">Susann Auer</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="german-teaching-network-grant" data-roles="project-lead"><span class="contribution-project">German Teaching Network Grant</span> <span class="contribution-roles">Project lead</span></li>
    <li class="contribution" data-projects="german-teaching-network-grant" data-roles="conceptualization,funding-acquisition,project-administration,supervision,writing-original-draft,writing-review-and-editing"><span class="contribution-project">German Teaching Network Grant</span> <span class="contribution-roles">Conceptualization, Funding acquisition, Project administration, Supervision, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="replication-research-journal-advisory-board" data-roles="conceptualization"><a href="http://replicationresearch.org">Replication Research Journal - Advisory Board</a> <span class="contribution-roles">Conceptualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-1242-4284">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1242-4284">Shaheed Azaad</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="reprocrowd" data-roles="conceptualization"><span class="contribution-project">ReproCrowd</span> <span class="contribution-roles">Conceptualization</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-b">
<h2 class="contributor-letter-heading">B</h2>
<ul class="contributor-rows">

<li class="contributor-group" id="0000-0003-2186-1558">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-2186-1558">Mitja Back</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-advisory-board" data-roles="conceptualization"><a href="http://replicationresearch.org">Replication Research Journal - Advisory Board</a> <span class="contribution-roles">Conceptualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1697-4198">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1697-4198">Bradley J. Baker</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="resources,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="landscape" data-roles="data-curation,investigation,methodology"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation, Investigation, Methodology</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+3 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0009-0008-1341-9456">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0008-1341-9456">Cecilia Baldoni</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="flora-zotero-plugin" data-roles="validation,visualization"><a href="https://forrt.org/flora-zotero/">FLoRA Zotero plugin</a> <span class="contribution-roles">Validation, Visualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4126-0696">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4126-0696">Nick Ballou</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3043-710X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3043-710X">Han-Wu-Shuang Bao</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="data-curation,investigation,visualization,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Data curation, Investigation, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1205-1724">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1205-1724">Ana Barbosa Mendes</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Charlotte L. Barth</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-4191-5245">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-4191-5245">James E. Bartlett</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="getting-started-with-forrt" data-roles="writing-review-and-editing"><a href="https://docs.google.com/document/d/17ECRs6J8spO3CU6siheGL8weQ-TzdyAUpXIiIE8cUeI/edit?tab=t.0#heading=h.9uywlkccaw1">Getting Started with FORRT</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-2444-6982">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-2444-6982">Rafael V. Bastos</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources,translation,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources, Translation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1017-0025">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1017-0025">Lucija Batinović</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="conceptualization,visualization,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Conceptualization, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-1347-8241">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1347-8241">Marcelo C. Batistuzzo</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">David J. Bauer</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1006-3430">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1006-3430">Myriam A. Baum</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0008-1036-0276">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0008-1036-0276">Robin Beckenbach</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0000-6796-9287">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0000-6796-9287">Raymond Becker</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4069-5575">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4069-5575">Anas Bedraoui</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="rep-wikipedia" data-roles="data-curation,validation"><span class="contribution-project">Rep Wikipedia</span> <span class="contribution-roles">Data curation, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-0586-6650">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-0586-6650">Brice Beffara Bret</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0004-2083-5467">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0004-2083-5467">Hamidreza Behbood</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation,investigation,methodology,project-administration,resources,software"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation, Investigation, Methodology, Project administration, Resources, Software</span></li>
    <li class="contribution" data-projects="rep-wikidata" data-roles="conceptualization,investigation,software,validation"><span class="contribution-project">Rep Wikidata</span> <span class="contribution-roles">Conceptualization, Investigation, Software, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-6766-734X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6766-734X">Luiza M. Behrens</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-portuguese-translation" data-roles="resources,translation"><span class="contribution-project">Glossary - Portuguese Translation</span> <span class="contribution-roles">Resources, Translation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2539-7011">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2539-7011">Julia Beitner</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-9657-8496">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-9657-8496">Anabel Belaus</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Amna Ben Amara</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-9570-8973">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-9570-8973">Leonardo Bergmann</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation,validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation, Validation</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4328-3963">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4328-3963">Louise Bezuidenhout</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-advisory-board" data-roles="conceptualization"><a href="http://replicationresearch.org">Replication Research Journal - Advisory Board</a> <span class="contribution-roles">Conceptualization</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Hetvi Bhatt</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1410-4914">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1410-4914">Piyali Bhattacharya</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="data-curation,investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Data curation, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-6289-0737">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6289-0737">Jyoti Bhogal</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5963-9632">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5963-9632">Ashley R. Blake</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0004-5454-9514">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0004-5454-9514">Eliska Blazek</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="flora-notify-preprint-alerts" data-roles="investigation,software"><span class="contribution-project">FLoRA - Notify preprint alerts</span> <span class="contribution-roles">Investigation, Software</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0007-7743-480X">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0007-7743-480X">Ognjen Bobičić</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation,validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-6211-8600">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-6211-8600">Agata Bochynska</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Kathryn Bottitta</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation,validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-8890-2775">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8890-2775">Veronica Boyce</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation,resources,validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation, Resources, Validation</span></li>
    <li class="contribution" data-projects="guide-to-carrying-out-replication-studies" data-roles="writing-review-and-editing"><a href="https://lukasroeseler.github.io/replicationresearch_mockup/">Guide to Carrying out Replication Studies</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2084-461X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2084-461X">Peter Branney</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Ligayaa Breemer</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-0337-7159">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-0337-7159">Jasmin Breitwieser</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="ceres-manuscript" data-roles="writing-review-and-editing"><a href="https://osf.io/preprints/edarxiv/s73xb">CERES Manuscript</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-8976-6808">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8976-6808">Gwen Brekelmans</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-original-draft"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – original draft</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-7824-7650">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-7824-7650">Björn Brembs</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-external-member" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - External Member</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-9129-0415">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-9129-0415">Amélie Bret</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-7174-8193">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-7174-8193">Cameron Brick</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Abel Brodeur</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-external-member" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - External Member</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-7763-4229">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-7763-4229">Hilmar Brohmer</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="guide-to-carrying-out-replication-studies" data-roles="writing-review-and-editing"><a href="https://lukasroeseler.github.io/replicationresearch_mockup/">Guide to Carrying out Replication Studies</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5680-9170">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5680-9170">Benjamin Brummernhenrich</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Emily Budd</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4837-0345">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4837-0345">Niko Busch</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-external-member" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - External Member</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Dora Butkovic</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Anya Butler</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4901-115X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4901-115X">Anna Butters</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="rep-wikipedia" data-roles="data-curation,validation"><span class="contribution-project">Rep Wikipedia</span> <span class="contribution-roles">Data curation, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4332-8789">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4332-8789">Katherine Button</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,methodology,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Methodology, Writing – review &amp; editing</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-c">
<h2 class="contributor-letter-heading">C</h2>
<ul class="contributor-rows">

<li class="contributor-group" id="0000-0002-1893-3920">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1893-3920">Chinchu C.</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-4617-4191">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-4617-4191">Hakan Çakmak</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-6456-5735">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6456-5735">Rickard Carlsson</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-external-member" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - External Member</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-8127-0034">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-8127-0034">Clarissa F. Carneiro</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-portuguese-translation" data-roles="resources,translation"><span class="contribution-project">Glossary - Portuguese Translation</span> <span class="contribution-roles">Resources, Translation</span></li>
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4190-7912">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4190-7912">Aidan G. Cashin</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0000-8170-1455">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0000-8170-1455">Antony Casula</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1490-4903">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1490-4903">Eduarda Centeno</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0006-3380-2458">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0006-3380-2458">Priti Chahal</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-lighthouse" data-roles="software,visualization"><a href="https://www.lighthouse.forrt.org/">FORRT Lighthouse</a> <span class="contribution-roles">Software, Visualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-1601-2439">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1601-2439">Jamie Chan</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Stephanie L. Chan</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-8599-9241">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8599-9241">Subramanya Prasad Chandrashekar</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="pubpeer-repnote" data-roles="data-curation,writing-review-and-editing"><span class="contribution-project">Pubpeer RepNote</span> <span class="contribution-roles">Data curation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="rep-wikipedia" data-roles="conceptualization,investigation,methodology,validation"><span class="contribution-project">Rep Wikipedia</span> <span class="contribution-roles">Conceptualization, Investigation, Methodology, Validation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0007-3939-3672">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0007-3939-3672">Krishna D. Chauhan</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-9317-3047">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-9317-3047">Liangjie Chen</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-chinese-translation" data-roles="methodology,resources,software,validation,translation"><a href="https://forrt.org/glossary/chinese/">Glossary - Chinese Translation</a> <span class="contribution-roles">Methodology, Resources, Software, Validation, Translation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Raphael Chen</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="reprocrowd" data-roles="conceptualization,methodology,software"><span class="contribution-project">ReproCrowd</span> <span class="contribution-roles">Conceptualization, Methodology, Software</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Sau-Chin Chen</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Xiaoli Chen</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-8843-625X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8843-625X">Brendan Ch'ng</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-7503-5131">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-7503-5131">Hu Chuan-Peng</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-open-science-in-developing-countries" data-roles="project-co-lead"><a href="https://forrt.org/mapping-os/">Team Open Science in Developing Countries</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="conceptualization,data-curation,investigation,project-administration,supervision,visualization,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Conceptualization, Data curation, Investigation, Project administration, Supervision, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-0012-8752">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-0012-8752">Kai Li Chung</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2270-2455">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2270-2455">Kait Clark</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-original-draft"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – original draft</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-0637-8851">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-0637-8851">Jamie P. Cockcroft</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2707-4646">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2707-4646">Elizabeth Collins</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-0591-4018">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-0591-4018">Tao Coll-Martín</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-summaries" data-roles="project-manager"><a href="https://forrt.org/summaries/">Team Summaries</a> <span class="contribution-roles">Project manager</span></li>
    <li class="contribution" data-projects="glossary-spanish-translation" data-roles="resources,translation"><span class="contribution-project">Glossary - Spanish Translation</span> <span class="contribution-roles">Resources, Translation</span></li>
    <li class="contribution" data-projects="neurodiversity-annotated-reading-list" data-roles="investigation,writing-original-draft,writing-review-and-editing"><a href="https://elifesciences.org/articles/102467">Neurodiversity Annotated Reading List</a> <span class="contribution-roles">Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="summaries" data-roles="writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-7971-1678">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-7971-1678">Katie Corker</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-s-curated-resources" data-roles="project-administration,resources"><a href="https://forrt.org/resources/">FORRT's Curated Resources</a> <span class="contribution-roles">Project administration, Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1934-0043">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1934-0043">Nadia S. Corral-Frías</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0008-8737-6137">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0008-8737-6137">Harry D. Coulson</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="flora-zotero-plugin" data-roles="validation"><a href="https://forrt.org/flora-zotero/">FLoRA Zotero plugin</a> <span class="contribution-roles">Validation</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Validation</span></li>
    <li class="contribution" data-projects="team-credit" data-roles="resources"><a href="https://forrt.org/contributors/">Team Credit</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-9484-632X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-9484-632X">Daniel J. Cox</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2467-307X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2467-307X">Ann-Marie Creaven</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-original-draft"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – original draft</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0008-2943-233X">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0008-2943-233X">Paul Crowe</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Jamie Cummins</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-d">
<h2 class="contributor-letter-heading">D</h2>
<ul class="contributor-rows">

<li class="contributor-group">
  <h3 class="contributor-name">Adira Daniel</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-summaries" data-roles="project-manager"><a href="https://forrt.org/summaries/">Team Summaries</a> <span class="contribution-roles">Project manager</span></li>
    <li class="contribution" data-projects="adopting-principled-education" data-roles="writing-review-and-editing"><a href="https://forrt.org/adopting/">Adopting Principled Education</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Nishka Dasgupta</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="flora-notify-preprint-alerts" data-roles="data-curation,software"><span class="contribution-project">FLoRA - Notify preprint alerts</span> <span class="contribution-roles">Data curation, Software</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-9641-4157">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-9641-4157">Oliver Deane</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-8921-4547">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-8921-4547">Ymke de Bruijn</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-0472-915X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-0472-915X">Filip Děchtěrenko</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,translation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Translation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-0455-0953">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-0455-0953">Mary DePascale</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="landscape" data-roles="data-curation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-1351-1849">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1351-1849">Teshome Kebede Deressa</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-1572-4709">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1572-4709">Maarten Derksen</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-6875-8083">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6875-8083">Tobias Dienlin</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Resources</span></li>
    <li class="contribution" data-projects="replication-research-journal-advisory-board" data-roles="conceptualization"><a href="http://replicationresearch.org">Replication Research Journal - Advisory Board</a> <span class="contribution-roles">Conceptualization</span></li>
    <li class="contribution" data-projects="replication-research-journal-external-member" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - External Member</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5492-2188">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5492-2188">Bojana Dinić</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources,translation"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources, Translation</span></li>
    <li class="contribution" data-projects="glossary-serbian-translation" data-roles="resources,translation"><a href="https://forrt.org/glossary/">Glossary - Serbian Translation</a> <span class="contribution-roles">Resources, Translation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Riddhi Divanhi</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="ceres-manuscript" data-roles="writing-review-and-editing"><a href="https://osf.io/preprints/edarxiv/s73xb">CERES Manuscript</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5696-8200">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5696-8200">Veronica Diveica</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-summaries" data-roles="project-manager"><a href="https://forrt.org/summaries/">Team Summaries</a> <span class="contribution-roles">Project manager</span></li>
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources,translation,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources, Translation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+1 more project</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="summaries" data-roles="writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Christopher Doetsch</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="project-manager,data-curation,investigation,resources,validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Project manager, Data curation, Investigation, Resources, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-4350-6082">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-4350-6082">Marie Dokovova</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-bulgarian-translation" data-roles="resources,validation,translation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/bulgarian/">Glossary - Bulgarian Translation</a> <span class="contribution-roles">Resources, Validation, Translation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="participatory-research-primer-bps" data-roles="writing-review-and-editing"><a href="https://doi.org/10.53841/bpscog.2023.1.8.23">Participatory Research Primer (BPS)</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0006-0721-0790">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0006-0721-0790">Jasmin Dönicke</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3284-4120">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3284-4120">Andis Draguns</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0008-7228-2162">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0008-7228-2162">Enrico M. Drees</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-credit" data-roles="resources"><a href="https://forrt.org/contributors/">Team Credit</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1960-6788">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1960-6788">Daniela Duca</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0000-0759-7354">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0000-0759-7354">Leonie Dudda</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-glossary-phase-2-translation" data-roles="project-co-lead"><a href="https://forrt.org/glossary/">Team Glossary | Phase 2 | Translation</a> <span class="contribution-roles">Project co-lead</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5761-8536">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5761-8536">Tsvetomira Dumbalska</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Resources</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-3597-7714">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-3597-7714">Daniel J. Dunleavy</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1281-9895">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1281-9895">Mudahera R. Dushime</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-website" data-roles="lead-website-maintainer"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Lead Website Maintainer</span></li>
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources</span></li>
    <li class="contribution" data-projects="flora-notify-preprint-alerts" data-roles="conceptualization,software,visualization"><span class="contribution-project">FLoRA - Notify preprint alerts</span> <span class="contribution-roles">Conceptualization, Software, Visualization</span></li>
    <li class="contribution" data-projects="open-educational-resources-chapter" data-roles="writing-review-and-editing"><a href="https://doi.org/10.35542/osf.io/sn693_v2">Open Educational Resources Chapter</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-website" data-roles="resources"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-e">
<h2 class="contributor-letter-heading">E</h2>
<ul class="contributor-rows">

<li class="contributor-group" id="0000-0001-5881-1680">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5881-1680">Christopher Eaker</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2365-0247">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2365-0247">Emir Efendic</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2945-3279">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2945-3279">Ciara Egan</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="landscape" data-roles="project-manager,data-curation,methodology"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Project manager, Data curation, Methodology</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4975-3372">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4975-3372">Sonja Eisenbeiss</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="german-teaching-network-grant" data-roles="conceptualization,funding-acquisition,writing-original-draft,writing-review-and-editing"><span class="contribution-project">German Teaching Network Grant</span> <span class="contribution-roles">Conceptualization, Funding acquisition, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Malak El Halabi</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-3516-334X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-3516-334X">Lamis Y. Elkheir</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,translation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Translation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-0540-3998">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-0540-3998">Mahmoud M. Elsherif</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-credit" data-roles="project-manager"><a href="https://forrt.org/contributors/">Team Credit</a> <span class="contribution-roles">Project manager</span></li>
    <li class="contribution" data-projects="team-database" data-roles="project-co-lead"><a href="https://forrt.org/resources/">Team Database</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-glossary-phase-1" data-roles="project-co-lead"><a href="https://forrt.org/glossary/">Team Glossary | Phase 1</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-glossary-phase-2-expansion" data-roles="project-co-lead"><a href="https://forrt.org/glossary/">Team Glossary | Phase 2 | Expansion</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-credit" data-roles="resources"><a href="https://forrt.org/contributors/">Team Credit</a> <span class="contribution-roles">Resources</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+24 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-neurodiversity" data-roles="project-co-lead"><a href="https://forrt.org/neurodiversity/">Team Neurodiversity</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-summaries" data-roles="project-co-lead"><a href="https://forrt.org/summaries/">Team Summaries</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="aps-observer" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><a href="https://www.psychologicalscience.org/observer/gs-navigating-academia-as-neurodivergent-researchers">APS Observer</a> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="conceptualization,methodology,writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Conceptualization, Methodology, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="adopting-principled-education" data-roles="data-curation,resources,writing-review-and-editing"><a href="https://forrt.org/adopting/">Adopting Principled Education</a> <span class="contribution-roles">Data curation, Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="autism-and-open-science" data-roles="writing-original-draft,writing-review-and-editing"><span class="contribution-project">Autism &amp; Open Science</span> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="bmc-pedagogical-communities" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://doi.org/10.1186/s13104-022-05944-1">BMC Pedagogical Communities</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-lesson-plans" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/lesson-plans/">FORRT Lesson Plans</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="project-manager,data-curation,investigation,resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Project manager, Data curation, Investigation, Resources</span></li>
    <li class="contribution" data-projects="forrt-self-assessment" data-roles="writing-original-draft,writing-review-and-editing"><span class="contribution-project">FORRT Self Assessment</span> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="data-curation,investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Data curation, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-s-curated-resources" data-roles="writing-review-and-editing"><a href="https://forrt.org/resources/">FORRT's Curated Resources</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary" data-roles="validation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Validation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,methodology,resources,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Methodology, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="landscape" data-roles="project-manager,data-curation,methodology"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Project manager, Data curation, Methodology</span></li>
    <li class="contribution" data-projects="neurodivergent-authors-database" data-roles="conceptualization,funding-acquisition"><a href="https://docs.google.com/spreadsheets/d/1OnfQB1OqC00OflwTuRPBhG5NfX-_oLxxoTM_F_J5t5c/edit?gid=699666261#gid=699666261">Neurodivergent Authors Database</a> <span class="contribution-roles">Conceptualization, Funding acquisition</span></li>
    <li class="contribution" data-projects="neurodiversity-annotated-reading-list" data-roles="conceptualization,data-curation,formal-analysis,investigation,methodology,project-administration,supervision,validation,writing-original-draft,writing-review-and-editing"><a href="https://elifesciences.org/articles/102467">Neurodiversity Annotated Reading List</a> <span class="contribution-roles">Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Project administration, Supervision, Validation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="participatory-research-primer-bps" data-roles="conceptualization,project-administration,writing-original-draft,writing-review-and-editing"><a href="https://doi.org/10.53841/bpscog.2023.1.8.23">Participatory Research Primer (BPS)</a> <span class="contribution-roles">Conceptualization, Project administration, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="project-manager,data-curation,investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Project manager, Data curation, Investigation</span></li>
    <li class="contribution" data-projects="summaries" data-roles="conceptualization,investigation,project-administration,resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Conceptualization, Investigation, Project administration, Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-einstein-2022" data-roles="conceptualization,investigation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Team Einstein 2022</span> <span class="contribution-roles">Conceptualization, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0001-7806-9583">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-7806-9583">Malte Elson</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-germany-verein" data-roles="writing-review-and-editing"><a href="https://forrt.org/about/charity/">FORRT Germany Verein</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5309-0132">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5309-0132">Fabienne Ennigkeit</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,translation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Translation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Sam Enright</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="data-curation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-6670-0718">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6670-0718">Thomas R. Evans</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="promoting-open-science-teaching-a-positive-inclusive-and-participatory-program-for-educators-post-edu" data-roles="project-co-lead"><span class="contribution-project">Promoting Open Science Teaching: A Positive, Inclusive and Participatory Program for
Educators (POST-Edu)</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-feedback" data-roles="project-co-lead"><a href="https://forrt.org/educators-corner/018-accessible-feedback-in-research/">Team Feedback</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-mapping-open-science-organizations" data-roles="project-co-lead"><a href="https://forrt.org/mapping-os/">Team Mapping Open Science Organizations</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-replication-crisis-paper" data-roles="project-co-lead"><a href="https://forrt.org/positive-changes-replication-crisis">Team Replication Crisis Paper</a> <span class="contribution-roles">Project co-lead</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+15 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="adopting-principled-education" data-roles="data-curation,resources,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/adopting/">Adopting Principled Education</a> <span class="contribution-roles">Data curation, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="bmc-pedagogical-communities" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://doi.org/10.1186/s13104-022-05944-1">BMC Pedagogical Communities</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="data-curation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Data curation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,methodology,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Methodology, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="international-initiatives-to-enhance-awareness-and-uptake-of-open-research-in-psychology" data-roles="conceptualization,formal-analysis,validation,writing-review-and-editing"><a href="https://doi.org/10.1098/rsos.241726">International Initiatives to Enhance Awareness and Uptake of Open Research in Psychology</a> <span class="contribution-roles">Conceptualization, Formal analysis, Validation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="mapping-open-science-communities" data-roles="investigation,validation,writing-review-and-editing"><a href="https://forrt.org/mapping-os/">Mapping Open Science Communities</a> <span class="contribution-roles">Investigation, Validation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="nwo-post-edu-grant" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><span class="contribution-project">NWO POST-EDU Grant</span> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="methodology,writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Methodology, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="replication-research-journal-editorial-team" data-roles="writing-original-draft,writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - Editorial Team</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0002-0741-9045">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-0741-9045">Anna Exner</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3452-0306">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3452-0306">Ebuka C. Ezeike</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-outreach" data-roles="conceptualization,software"><span class="contribution-project">Team Outreach</span> <span class="contribution-roles">Conceptualization, Software</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-f">
<h2 class="contributor-letter-heading">F</h2>
<ul class="contributor-rows">

<li class="contributor-group" id="0009-0003-0557-4089">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0003-0557-4089">Cathy Fang</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-chinese-translation" data-roles="resources,translation"><a href="https://forrt.org/glossary/chinese/">Glossary - Chinese Translation</a> <span class="contribution-roles">Resources, Translation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-8912-6133">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-8912-6133">Ben G. Farrar</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-0520-6425">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-0520-6425">Luisa Fassi</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="ceres-manuscript" data-roles="conceptualization,writing-review-and-editing"><a href="https://osf.io/preprints/edarxiv/s73xb">CERES Manuscript</a> <span class="contribution-roles">Conceptualization, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Daniel Fatori</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-0927-0907">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-0927-0907">Luna Fazio</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="reprocrowd" data-roles="conceptualization,methodology,project-administration,resources,software,supervision,visualization"><span class="contribution-project">ReproCrowd</span> <span class="contribution-roles">Conceptualization, Methodology, Project administration, Resources, Software, Supervision, Visualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-2812-6599">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-2812-6599">Gilad Feldman</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="replication-research-journal-external-member" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - External Member</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-0216-7050">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-0216-7050">Lenka Fiala</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-7874-1261">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-7874-1261">Sarahanne M. Field</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="guide-to-carrying-out-replication-studies" data-roles="writing-review-and-editing"><a href="https://lukasroeseler.github.io/replicationresearch_mockup/">Guide to Carrying out Replication Studies</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-6703-3200">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-6703-3200">Isabela Figueira</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="ceres-manuscript" data-roles="writing-review-and-editing"><a href="https://osf.io/preprints/edarxiv/s73xb">CERES Manuscript</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-8324-2715">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-8324-2715">Adrien Fillon</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-8123-5589">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-8123-5589">Zoe M. Flack</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-6712-779X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6712-779X">Pablo E. Flores-Kanter</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="flora-zotero-plugin" data-roles="validation"><a href="https://forrt.org/flora-zotero/">FLoRA Zotero plugin</a> <span class="contribution-roles">Validation</span></li>
    <li class="contribution" data-projects="glossary-spanish-translation" data-roles="resources,translation"><span class="contribution-project">Glossary - Spanish Translation</span> <span class="contribution-roles">Resources, Translation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Jake Floyd</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-6135-1379">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6135-1379">Frankie T. Fong</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0006-0949-6569">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0006-0949-6569">Felipe Fontana Vieira</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-summaries" data-roles="project-co-lead"><a href="https://forrt.org/summaries/">Team Summaries</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="summaries" data-roles="methodology,project-administration,resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Methodology, Project administration, Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3062-4036">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3062-4036">Jesica Formoso</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-7763-3565">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-7763-3565">Patrick Forscher</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Nico Förster</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1784-2920">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1784-2920">Anne Fouilloux</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="flora-zotero-plugin" data-roles="software"><a href="https://forrt.org/flora-zotero/">FLoRA Zotero plugin</a> <span class="contribution-roles">Software</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5873-503X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5873-503X">Kerry Fox</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Shannon Francis</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-7551-4378">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-7551-4378">Michael C. Frank</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-advisory-board" data-roles="conceptualization"><a href="http://replicationresearch.org">Replication Research Journal - Advisory Board</a> <span class="contribution-roles">Conceptualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-9670-8510">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-9670-8510">Michael Franke</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="conceptualization,data-curation,formal-analysis,investigation,methodology,project-administration,resources,software,validation,visualization,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Project administration, Resources, Software, Validation, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-0410-6254">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-0410-6254">Ze Freeman</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="pubpeer-repnote" data-roles="data-curation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Pubpeer RepNote</span> <span class="contribution-roles">Data curation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5871-997X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5871-997X">Joris Frese</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary-german-translation" data-roles="resources,translation"><a href="https://forrt.org/glossary/german/">Glossary - German Translation</a> <span class="contribution-roles">Resources, Translation</span></li>
    <li class="contribution" data-projects="landscape" data-roles="data-curation,investigation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation, Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0001-0917-5398">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0001-0917-5398">Emily Friedel</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt" data-roles="community-manager"><span class="contribution-project">FORRT</span> <span class="contribution-roles">Community manager</span></li>
    <li class="contribution" data-projects="team-credit" data-roles="project-lead"><a href="https://forrt.org/contributors/">Team Credit</a> <span class="contribution-roles">Project lead</span></li>
    <li class="contribution" data-projects="team-summaries" data-roles="project-manager"><a href="https://forrt.org/summaries/">Team Summaries</a> <span class="contribution-roles">Project manager</span></li>
    <li class="contribution" data-projects="adopting-principled-education" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/adopting/">Adopting Principled Education</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-credit" data-roles="data-curation,formal-analysis,investigation,project-administration,resources,supervision,visualization,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/contributors/">Team Credit</a> <span class="contribution-roles">Data curation, Formal analysis, Investigation, Project administration, Resources, Supervision, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+5 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="neurodiversity-annotated-reading-list" data-roles="validation,writing-review-and-editing"><a href="https://elifesciences.org/articles/102467">Neurodiversity Annotated Reading List</a> <span class="contribution-roles">Validation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="oscars-grant-application" data-roles="resources,writing-review-and-editing"><span class="contribution-project">OSCARS Grant Application</span> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="open-educational-resources-chapter" data-roles="project-administration,writing-review-and-editing"><a href="https://doi.org/10.35542/osf.io/sn693_v2">Open Educational Resources Chapter</a> <span class="contribution-roles">Project administration, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,supervision,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Supervision, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-einstein-2025" data-roles="resources,writing-review-and-editing"><span class="contribution-project">Team Einstein 2025</span> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Stephanie Fuller</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="neurodiversity-annotated-reading-list" data-roles="investigation,writing-review-and-editing"><a href="https://elifesciences.org/articles/102467">Neurodiversity Annotated Reading List</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-g">
<h2 class="contributor-letter-heading">G</h2>
<ul class="contributor-rows">

<li class="contributor-group">
  <h3 class="contributor-name">Elis Gabriela</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-4088-8476">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-4088-8476">Carl M. Galang</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Validation</span></li>
    <li class="contribution" data-projects="forrt-self-assessment" data-roles="writing-original-draft,writing-review-and-editing"><span class="contribution-project">FORRT Self Assessment</span> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Mike Galang</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5907-220X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5907-220X">Brett J. Gall</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-3482-6703">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-3482-6703">Tom Gallagher-Mitchell</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5375-2335">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5375-2335">Matheus Gallas-Lopes</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Kevin Gannon</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Sebastian Garcia</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources,translation,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources, Translation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-9662-6547">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-9662-6547">Juan D. García-Castro</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5258-232X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5258-232X">Eduardo Garcia-Garzon</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1533-7760">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1533-7760">Angel A. García O' Diana</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,translation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Translation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-0024-9861">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-0024-9861">Elias Garcia-Pelegrin</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5787-7143">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5787-7143">Mohit Garg</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="just-os" data-roles="validation"><a href="https://www.just-os.org/">JUST-OS</a> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4155-001X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4155-001X">Max C. Gattie</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-7544-2311">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-7544-2311">Helena Gellersen</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-citation-politics" data-roles="project-co-lead"><span class="contribution-project">Team Citation Politics</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0001-9449-7569">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0001-9449-7569">Corinna Gemmecke</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation,validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-6322-4392">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-6322-4392">Oliver Genschow</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-8488-0273">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8488-0273">Sakshi Ghai</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="ceres-manuscript" data-roles="conceptualization"><a href="https://osf.io/preprints/edarxiv/s73xb">CERES Manuscript</a> <span class="contribution-roles">Conceptualization</span></li>
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5627-7007">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5627-7007">Nikita Ghodke</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="data-curation,investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Data curation, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-2176-8986">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-2176-8986">Vaitsa Giannouli</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,translation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Translation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="neurodiversity-annotated-reading-list" data-roles="investigation,writing-review-and-editing"><a href="https://elifesciences.org/articles/102467">Neurodiversity Annotated Reading List</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+2 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0009-0008-1927-3400">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0008-1927-3400">Irene Gil Franco</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5406-2149">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5406-2149">Katie A. Gilligan-Lee</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-1200-6672">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1200-6672">Biljana Gjoneska</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="autism-and-open-science" data-roles="writing-review-and-editing"><span class="contribution-project">Autism &amp; Open Science</span> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,methodology,resources,writing-original-draft"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Methodology, Resources, Writing – original draft</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+6 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="landscape" data-roles="data-curation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation</span></li>
    <li class="contribution" data-projects="neurodiversity-annotated-reading-list" data-roles="investigation,writing-review-and-editing"><a href="https://elifesciences.org/articles/102467">Neurodiversity Annotated Reading List</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0003-1070-6245">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1070-6245">Theofilos Gkinopoulos</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Timo Gnambs</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4310-4793">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4310-4793">Mario Gollwitzer</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-advisory-board" data-roles="conceptualization"><a href="http://replicationresearch.org">Replication Research Journal - Advisory Board</a> <span class="contribution-roles">Conceptualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3087-1002">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3087-1002">Janik Goltermann</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="guide-to-carrying-out-replication-studies" data-roles="writing-review-and-editing"><a href="https://lukasroeseler.github.io/replicationresearch_mockup/">Guide to Carrying out Replication Studies</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="replication-research-journal-editorial-team" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - Editorial Team</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0009-9423-7562">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0009-9423-7562">Susana González-Sahagún</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-website" data-roles="project-manager"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Project manager</span></li>
    <li class="contribution" data-projects="team-website" data-roles="resources"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0004-3059-3633">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0004-3059-3633">Sara Gorgzadeh</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="rep-wikipedia" data-roles="data-curation,validation"><span class="contribution-project">Rep Wikipedia</span> <span class="contribution-roles">Data curation, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-3060-1320">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-3060-1320">Amélie Gourdon-Kanhukamwe</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-neurodiversity" data-roles="project-co-lead"><a href="https://forrt.org/neurodiversity/">Team Neurodiversity</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="aps-observer" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><a href="https://www.psychologicalscience.org/observer/gs-navigating-academia-as-neurodivergent-researchers">APS Observer</a> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+5 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="neurodivergent-authors-database" data-roles="conceptualization,data-curation,funding-acquisition"><a href="https://docs.google.com/spreadsheets/d/1OnfQB1OqC00OflwTuRPBhG5NfX-_oLxxoTM_F_J5t5c/edit?gid=699666261#gid=699666261">Neurodivergent Authors Database</a> <span class="contribution-roles">Conceptualization, Data curation, Funding acquisition</span></li>
    <li class="contribution" data-projects="participatory-research-primer-bps" data-roles="conceptualization,project-administration,writing-original-draft,writing-review-and-editing"><a href="https://doi.org/10.53841/bpscog.2023.1.8.23">Participatory Research Primer (BPS)</a> <span class="contribution-roles">Conceptualization, Project administration, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0001-7906-3925">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-7906-3925">Gisela H. Govaart</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1144-7970">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1144-7970">Christopher J. Graham</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="landscape" data-roles="data-curation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+3 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="neurodiversity-annotated-reading-list" data-roles="formal-analysis,investigation,validation,writing-review-and-editing"><a href="https://elifesciences.org/articles/102467">Neurodiversity Annotated Reading List</a> <span class="contribution-roles">Formal analysis, Investigation, Validation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Bastian Greshake Tzovaras</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-6666-9426">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-6666-9426">Sandra Grinschgl</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,resources,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="landscape" data-roles="project-manager,methodology"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Project manager, Methodology</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0000-6989-0468">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0000-6989-0468">Laura Groot</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-0675-5215">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-0675-5215">Magdalena Grose-Hodge</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-neurodiversity" data-roles="project-co-lead"><a href="https://forrt.org/neurodiversity/">Team Neurodiversity</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-lesson-plans" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/lesson-plans/">FORRT Lesson Plans</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-6990-839X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-6990-839X">Samuel Guay</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-website" data-roles="project-co-lead"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="data-curation,formal-analysis,software,validation,visualization,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Data curation, Formal analysis, Software, Validation, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="resources,software"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Resources, Software</span></li>
    <li class="contribution" data-projects="team-website" data-roles="resources"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Resources</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+1 more project</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0009-0006-3602-1593">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0006-3602-1593">Akanksha Gupta</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="flora-notify-preprint-alerts" data-roles="data-curation,formal-analysis,software,visualization,writing-review-and-editing"><span class="contribution-project">FLoRA - Notify preprint alerts</span> <span class="contribution-roles">Data curation, Formal analysis, Software, Visualization, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="flora-extractor" data-roles="software,validation"><span class="contribution-project">FLoRA Extractor</span> <span class="contribution-roles">Software, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-8395-4357">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8395-4357">Ulrike Gut</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-editorial-team" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - Editorial Team</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-h">
<h2 class="contributor-letter-heading">H</h2>
<ul class="contributor-rows">

<li class="contributor-group" id="0000-0003-4996-3214">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4996-3214">Ahmed H. Hakami</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-arabic-translation" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/arabic/">Glossary - Arabic Translation</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-2816-7251">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-2816-7251">Adelina-Mihaela Halchin</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Pengfeng Hao</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-chinese-translation" data-roles="methodology,resources,software"><a href="https://forrt.org/glossary/chinese/">Glossary - Chinese Translation</a> <span class="contribution-roles">Methodology, Resources, Software</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-1672-9616">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1672-9616">Alexander Hart</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="landscape" data-roles="methodology"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Methodology</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1331-6683">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1331-6683">Helena Hartmann</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="project-co-lead"><a href="https://forrt.org/replication-hub/#:~:text=FORRT%20Replication%20Database%20%28FReD%29">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="promoting-open-science-teaching-a-positive-inclusive-and-participatory-program-for-educators-post-edu" data-roles="project-co-lead"><span class="contribution-project">Promoting Open Science Teaching: A Positive, Inclusive and Participatory Program for
Educators (POST-Edu)</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-ideas" data-roles="project-co-lead"><span class="contribution-project">Team Ideas</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-outreach" data-roles="project-lead"><span class="contribution-project">Team Outreach</span> <span class="contribution-roles">Project lead</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="conceptualization,data-curation,funding-acquisition,investigation,methodology,project-administration,resources,supervision,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Conceptualization, Data curation, Funding acquisition, Investigation, Methodology, Project administration, Resources, Supervision, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-outreach" data-roles="conceptualization,investigation,resources,visualization"><span class="contribution-project">Team Outreach</span> <span class="contribution-roles">Conceptualization, Investigation, Resources, Visualization</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+22 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-replication-hub" data-roles="project-lead"><a href="https://forrt.org/replication-hub/">Team Replication Hub</a> <span class="contribution-roles">Project lead</span></li>
    <li class="contribution" data-projects="team-reversals-and-replication" data-roles="project-co-lead"><a href="https://forrt.org/reversals/">Team Reversals and Replication</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-youth" data-roles="project-co-lead"><span class="contribution-project">Team Youth</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-germany-verein" data-roles="conceptualization,funding-acquisition,writing-original-draft"><a href="https://forrt.org/about/charity/">FORRT Germany Verein</a> <span class="contribution-roles">Conceptualization, Funding acquisition, Writing – original draft</span></li>
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="data-curation,investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Data curation, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="fred-r-package" data-roles="conceptualization"><a href="https://forrt.org/fred/">FReD R package</a> <span class="contribution-roles">Conceptualization</span></li>
    <li class="contribution" data-projects="getting-started-with-forrt" data-roles="writing-review-and-editing"><a href="https://docs.google.com/document/d/17ECRs6J8spO3CU6siheGL8weQ-TzdyAUpXIiIE8cUeI/edit?tab=t.0#heading=h.9uywlkccaw1">Getting Started with FORRT</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary-german-translation" data-roles="project-administration,resources,validation,translation"><a href="https://forrt.org/glossary/german/">Glossary - German Translation</a> <span class="contribution-roles">Project administration, Resources, Validation, Translation</span></li>
    <li class="contribution" data-projects="guide-to-carrying-out-replication-studies" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><a href="https://lukasroeseler.github.io/replicationresearch_mockup/">Guide to Carrying out Replication Studies</a> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="ioi-grant" data-roles="funding-acquisition,writing-review-and-editing"><span class="contribution-project">IOI Grant</span> <span class="contribution-roles">Funding acquisition, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="landscape" data-roles="data-curation,investigation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation, Investigation</span></li>
    <li class="contribution" data-projects="nwo-post-edu-grant" data-roles="conceptualization,visualization,writing-original-draft,writing-review-and-editing"><span class="contribution-project">NWO POST-EDU Grant</span> <span class="contribution-roles">Conceptualization, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="nwo-trackrep-grant" data-roles="conceptualization,visualization,writing-original-draft,writing-review-and-editing"><span class="contribution-project">NWO TRACKREP Grant</span> <span class="contribution-roles">Conceptualization, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="neurodiversity-annotated-reading-list" data-roles="investigation,writing-review-and-editing"><a href="https://elifesciences.org/articles/102467">Neurodiversity Annotated Reading List</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="participatory-research-primer-bps" data-roles="writing-review-and-editing"><a href="https://doi.org/10.53841/bpscog.2023.1.8.23">Participatory Research Primer (BPS)</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="replication-research-journal-external-member" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - External Member</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="conceptualization,data-curation,funding-acquisition,investigation,project-administration,writing-original-draft,writing-review-and-editing,project-coordinator"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Conceptualization, Data curation, Funding acquisition, Investigation, Project administration, Writing – original draft, Writing – review &amp; editing, Project Coordinator</span></li>
    <li class="contribution" data-projects="team-einstein-2023" data-roles="conceptualization,investigation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Team Einstein 2023</span> <span class="contribution-roles">Conceptualization, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0009-0001-7198-0515">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0001-7198-0515">Sarah M. Hassan</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources,translation,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources, Translation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3271-7121">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3271-7121">Jason Hausenloy</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Clove Haviva</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-0966-8739">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-0966-8739">Gillian Hayes</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="ceres-manuscript" data-roles="conceptualization"><a href="https://osf.io/preprints/edarxiv/s73xb">CERES Manuscript</a> <span class="contribution-roles">Conceptualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-6596-3479">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6596-3479">Amy Heather</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="flora-extractor" data-roles="software,validation"><span class="contribution-project">FLoRA Extractor</span> <span class="contribution-roles">Software, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-0889-8524">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-0889-8524">Vera Heininga</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-s-curated-resources" data-roles="resources"><a href="https://forrt.org/resources/">FORRT's Curated Resources</a> <span class="contribution-roles">Resources</span></li>
    <li class="contribution" data-projects="just-os" data-roles="conceptualization,funding-acquisition,investigation,methodology,resources,writing-review-and-editing"><a href="https://www.just-os.org/">JUST-OS</a> <span class="contribution-roles">Conceptualization, Funding acquisition, Investigation, Methodology, Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3939-3852">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3939-3852">Yseult Héjja-Brichard</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources</span></li>
    <li class="contribution" data-projects="neurodiversity-annotated-reading-list" data-roles="investigation,writing-original-draft,writing-review-and-editing"><a href="https://elifesciences.org/articles/102467">Neurodiversity Annotated Reading List</a> <span class="contribution-roles">Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-7649-1358">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-7649-1358">Mai S. Helmy</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-arabic-translation" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/glossary/arabic/">Glossary - Arabic Translation</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5396-2321">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5396-2321">Emma L. Henderson</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2940-600X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2940-600X">Alina Herderich</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0000-4079-9927">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0000-4079-9927">Jane Hergert</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4002-128X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4002-128X">Saida Heshmati</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-7531-4333">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-7531-4333">Rachel Heyard</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="conceptualization,visualization,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Conceptualization, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Leon Hilbert</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1588-7527">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1588-7527">Rink Hoekstra</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-just-os" data-roles="project-co-lead"><a href="https://just-os.web.rug.nl/">Team JUST-OS</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="forrt-s-curated-resources" data-roles="funding-acquisition,resources"><a href="https://forrt.org/resources/">FORRT's Curated Resources</a> <span class="contribution-roles">Funding acquisition, Resources</span></li>
    <li class="contribution" data-projects="just-os" data-roles="conceptualization,data-curation,funding-acquisition,investigation,methodology,project-administration,supervision,visualization,writing-original-draft,writing-review-and-editing"><a href="https://www.just-os.org/">JUST-OS</a> <span class="contribution-roles">Conceptualization, Data curation, Funding acquisition, Investigation, Methodology, Project administration, Supervision, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0009-9744-0320">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0009-9744-0320">Robin R. Hoekstra</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-s-curated-resources" data-roles="resources"><a href="https://forrt.org/resources/">FORRT's Curated Resources</a> <span class="contribution-roles">Resources</span></li>
    <li class="contribution" data-projects="just-os" data-roles="data-curation,resources"><a href="https://www.just-os.org/">JUST-OS</a> <span class="contribution-roles">Data curation, Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4407-1487">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4407-1487">Gabriela Hofer</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="landscape" data-roles="data-curation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0004-2068-3264">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0004-2068-3264">Lotta Höfer</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation,resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation, Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-2869-0085">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-2869-0085">Alex Holcombe</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-advisory-board" data-roles="conceptualization"><a href="http://replicationresearch.org">Replication Research Journal - Advisory Board</a> <span class="contribution-roles">Conceptualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3211-8006">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3211-8006">Darías Holgado</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0006-6006-8498">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0006-6006-8498">Anna Hollis</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="neurodiversity-annotated-reading-list" data-roles="investigation,validation,writing-review-and-editing"><a href="https://elifesciences.org/articles/102467">Neurodiversity Annotated Reading List</a> <span class="contribution-roles">Investigation, Validation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Ruth Horry</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-lesson-plans" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/lesson-plans/">FORRT Lesson Plans</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4553-0542">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4553-0542">Samiul Hossain</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-bengali-translation" data-roles="project-administration,resources,supervision,translation"><span class="contribution-project">Glossary - Bengali Translation</span> <span class="contribution-roles">Project administration, Resources, Supervision, Translation</span></li>
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="data-curation,investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Data curation, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Dilyana Hristova</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-bulgarian-translation" data-roles="resources,validation,translation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/bulgarian/">Glossary - Bulgarian Translation</a> <span class="contribution-roles">Resources, Validation, Translation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0004-8040-0836">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0004-8040-0836">Xuechun Huang</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-6607-1704">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6607-1704">Sa-Kiera Hudson</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-0490-7035">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-0490-7035">Joachim Hüffmeier</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="guide-to-carrying-out-replication-studies" data-roles="writing-review-and-editing"><a href="https://lukasroeseler.github.io/replicationresearch_mockup/">Guide to Carrying out Replication Studies</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-8469-7751">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8469-7751">Abdulsamad Y. Humaidan</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-arabic-translation" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/glossary/arabic/">Glossary - Arabic Translation</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-8906-7559">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-8906-7559">Ian Hussey</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-i">
<h2 class="contributor-letter-heading">I</h2>
<ul class="contributor-rows">

<li class="contributor-group" id="0000-0002-3242-5981">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-3242-5981">Malika Ihle</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="visualization,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Visualization, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1959-5812">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1959-5812">Godfrey Ikahu</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources,translation,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources, Translation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-6682-9952">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-6682-9952">Zlatomira G. Ilchovska</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary-bulgarian-translation" data-roles="resources,validation,translation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/bulgarian/">Glossary - Bulgarian Translation</a> <span class="contribution-roles">Resources, Validation, Translation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,resources,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+2 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0003-3644-0553">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3644-0553">Paul Ilegbusi</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5813-3303">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5813-3303">Bethan Iley</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt" data-roles="operations-coordinator"><a href="https://forrt.org/about/us/">FORRT</a> <span class="contribution-roles">Operations Coordinator</span></li>
    <li class="contribution" data-projects="team-neurodiversity" data-roles="project-co-lead"><a href="https://forrt.org/neurodiversity/">Team Neurodiversity</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="aps-observer" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><a href="https://www.psychologicalscience.org/observer/gs-navigating-academia-as-neurodivergent-researchers">APS Observer</a> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="conceptualization,methodology,project-administration,software,writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Conceptualization, Methodology, Project administration, Software, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+9 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="software,validation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Software, Validation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="data-curation,investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Data curation, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="ioi-grant" data-roles="conceptualization,funding-acquisition,investigation,writing-original-draft"><span class="contribution-project">IOI Grant</span> <span class="contribution-roles">Conceptualization, Funding acquisition, Investigation, Writing – original draft</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,resources,writing-original-draft"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Resources, Writing – original draft</span></li>
    <li class="contribution" data-projects="landscape" data-roles="data-curation,methodology"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation, Methodology</span></li>
    <li class="contribution" data-projects="participatory-research-primer-bps" data-roles="writing-review-and-editing"><a href="https://doi.org/10.53841/bpscog.2023.1.8.23">Participatory Research Primer (BPS)</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-outreach" data-roles="conceptualization,data-curation,funding-acquisition,visualization"><span class="contribution-project">Team Outreach</span> <span class="contribution-roles">Conceptualization, Data curation, Funding acquisition, Visualization</span></li>
    <li class="contribution" data-projects="team-website" data-roles="resources"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Resources</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0003-3604-4155">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3604-4155">Hirotaka Imada</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0004-1390-0021">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0004-1390-0021">Pius Imwene</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Madeleine Ingham</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-6922-3590">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6922-3590">Peder M. Isager</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="guide-to-carrying-out-replication-studies" data-roles="writing-review-and-editing"><a href="https://lukasroeseler.github.io/replicationresearch_mockup/">Guide to Carrying out Replication Studies</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-9870-3825">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-9870-3825">Kamil Izydorczak</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-j">
<h2 class="contributor-letter-heading">J</h2>
<ul class="contributor-rows">

<li class="contributor-group">
  <h3 class="contributor-name">Michelle Jamieson</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3599-1580">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3599-1580">Matt Jaquiery</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Sarah Jaubert</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-9285-2061">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-9285-2061">Alma Jeftić</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="landscape" data-roles="data-curation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation</span></li>
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="data-curation,investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Data curation, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4023-6854">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4023-6854">Xuejun R. Ji</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-chinese-translation" data-roles="resources,translation"><a href="https://forrt.org/glossary/chinese/">Glossary - Chinese Translation</a> <span class="contribution-roles">Resources, Translation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-2209-4311">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-2209-4311">Shuxian Jin</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-chinese-translation" data-roles="methodology,resources,software,supervision,validation,translation"><a href="https://forrt.org/glossary/chinese/">Glossary - Chinese Translation</a> <span class="contribution-roles">Methodology, Resources, Software, Supervision, Validation, Translation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Junlin Jing</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-chinese-translation" data-roles="methodology,resources,software"><a href="https://forrt.org/glossary/chinese/">Glossary - Chinese Translation</a> <span class="contribution-roles">Methodology, Resources, Software</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-k">
<h2 class="contributor-letter-heading">K</h2>
<ul class="contributor-rows">

<li class="contributor-group">
  <h3 class="contributor-name">Leonard Kaiser</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="project-manager,data-curation,investigation,resources,validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Project manager, Data curation, Investigation, Resources, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-1061-1131">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1061-1131">Tamara Kalandadze</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-summaries" data-roles="project-co-lead"><a href="https://forrt.org/summaries/">Team Summaries</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="getting-started-with-forrt" data-roles="writing-review-and-editing"><a href="https://docs.google.com/document/d/17ECRs6J8spO3CU6siheGL8weQ-TzdyAUpXIiIE8cUeI/edit?tab=t.0#heading=h.9uywlkccaw1">Getting Started with FORRT</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+6 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="neurodiversity-annotated-reading-list" data-roles="formal-analysis,investigation,validation,writing-original-draft"><a href="https://elifesciences.org/articles/102467">Neurodiversity Annotated Reading List</a> <span class="contribution-roles">Formal analysis, Investigation, Validation, Writing – original draft</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="participatory-research-primer-bps" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><a href="https://doi.org/10.53841/bpscog.2023.1.8.23">Participatory Research Primer (BPS)</a> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="summaries" data-roles="project-administration,resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Project administration, Resources, Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0002-4606-4179">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-4606-4179">Zhenya Kalenkovich</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,translation,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Translation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-2871-9693">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-2871-9693">Andre Kalmendal</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Kevin Kamermans</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-3746-2327">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-3746-2327">Betul Kan-Kilinc</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="flora-notify-preprint-alerts" data-roles="conceptualization,data-curation,software,visualization,writing-review-and-editing"><span class="contribution-project">FLoRA - Notify preprint alerts</span> <span class="contribution-roles">Conceptualization, Data curation, Software, Visualization, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Iva Kapović</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-4440-1688">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-4440-1688">Steven K. Kapp</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="aps-observer" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><a href="https://www.psychologicalscience.org/observer/gs-navigating-academia-as-neurodivergent-researchers">APS Observer</a> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="autism-and-open-science" data-roles="supervision,writing-review-and-editing"><span class="contribution-project">Autism &amp; Open Science</span> <span class="contribution-roles">Supervision, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="participatory-research-primer-bps" data-roles="writing-review-and-editing"><a href="https://doi.org/10.53841/bpscog.2023.1.8.23">Participatory Research Primer (BPS)</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Pauline Karega</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-website" data-roles="project-manager"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Project manager</span></li>
    <li class="contribution" data-projects="team-website" data-roles="resources"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Veli-Matti Karhulahti</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Leon Kasseckert</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation,validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-6248-7385">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-6248-7385">Alexandros Kastrinogiannis</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5906-1789">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5906-1789">Connor T. Keating</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-outreach" data-roles="conceptualization,resources,visualization"><span class="contribution-project">Team Outreach</span> <span class="contribution-roles">Conceptualization, Resources, Visualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-9247-9781">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-9247-9781">Zoltan Kekecs</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-1591-7236">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1591-7236">Bettina M. Kern</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary-german-translation" data-roles="resources,translation"><a href="https://forrt.org/glossary/german/">Glossary - German Translation</a> <span class="contribution-roles">Resources, Translation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0006-8224-3154">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0006-8224-3154">Susanne Kerschbaumer</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-2946-6456">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-2946-6456">Zahra Khorami</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5787-9034">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5787-9034">Dominik Kiersz</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="ioi-grant" data-roles="funding-acquisition,writing-review-and-editing"><span class="contribution-project">IOI Grant</span> <span class="contribution-roles">Funding acquisition, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-website" data-roles="resources"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-4345-3814">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-4345-3814">Andrea Kis</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-neurodiversity" data-roles="project-co-lead"><a href="https://forrt.org/neurodiversity/">Team Neurodiversity</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="writing-original-draft"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Writing – original draft</span></li>
    <li class="contribution" data-projects="neurodiversity-annotated-reading-list" data-roles="investigation,writing-original-draft,writing-review-and-editing"><a href="https://elifesciences.org/articles/102467">Neurodiversity Annotated Reading List</a> <span class="contribution-roles">Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5835-0981">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5835-0981">Siu Kit Yeung</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="autism-and-open-science" data-roles="conceptualization,project-administration,supervision,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Autism &amp; Open Science</span> <span class="contribution-roles">Conceptualization, Project administration, Supervision, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+5 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="neurodiversity-annotated-reading-list" data-roles="formal-analysis,investigation,writing-review-and-editing"><a href="https://elifesciences.org/articles/102467">Neurodiversity Annotated Reading List</a> <span class="contribution-roles">Formal analysis, Investigation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="participatory-research-primer-bps" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><a href="https://doi.org/10.53841/bpscog.2023.1.8.23">Participatory Research Primer (BPS)</a> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Noah Klett</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="project-manager,data-curation,formal-analysis,software"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Project manager, Data curation, Formal analysis, Software</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-2217-9331">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-2217-9331">Melissa Kline Struhl</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="equity-in-open-scholarship" data-roles="conceptualization,data-curation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Equity in Open Scholarship</span> <span class="contribution-roles">Conceptualization, Data curation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5393-7871">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5393-7871">Maren Klingelhöfer-Jens</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Cosmas Knowen</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-website" data-roles="resources"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-7299-162X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-7299-162X">Halil E. Kocalar</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4981-0437">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4981-0437">Marta Kołczyńska</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation,validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3655-8842">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3655-8842">Laura M. König</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="german-teaching-network-grant" data-roles="funding-acquisition"><span class="contribution-project">German Teaching Network Grant</span> <span class="contribution-roles">Funding acquisition</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,methodology,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Methodology, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-6651-0976">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-6651-0976">Markus Konkol</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-original-draft"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – original draft</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-2075-7732">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-2075-7732">Alicja Koperska</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="neurodiversity-annotated-reading-list" data-roles="investigation,writing-original-draft,writing-review-and-editing"><a href="https://elifesciences.org/articles/102467">Neurodiversity Annotated Reading List</a> <span class="contribution-roles">Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-6302-0047">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6302-0047">Lina Koppel</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-3164-3389">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-3164-3389">Alina Koppold</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="landscape" data-roles="project-manager,data-curation,investigation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Project manager, Data curation, Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-8113-2560">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8113-2560">Max Korbmacher</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-glossary-phase-2-expansion" data-roles="project-co-lead"><a href="https://forrt.org/glossary/">Team Glossary | Phase 2 | Expansion</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-mapping-open-science-organizations" data-roles="project-co-lead"><a href="https://forrt.org/mapping-os/">Team Mapping Open Science Organizations</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-replication-crisis-paper" data-roles="project-co-lead"><a href="https://forrt.org/positive-changes-replication-crisis">Team Replication Crisis Paper</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,translation,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Translation, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+8 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation,resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation, Resources</span></li>
    <li class="contribution" data-projects="international-initiatives-to-enhance-awareness-and-uptake-of-open-research-in-psychology" data-roles="conceptualization,formal-analysis,validation,writing-review-and-editing"><a href="https://doi.org/10.1098/rsos.241726">International Initiatives to Enhance Awareness and Uptake of Open Research in Psychology</a> <span class="contribution-roles">Conceptualization, Formal analysis, Validation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="mapping-open-science-communities" data-roles="investigation,validation,writing-review-and-editing"><a href="https://forrt.org/mapping-os/">Mapping Open Science Communities</a> <span class="contribution-roles">Investigation, Validation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="neurodiversity-annotated-reading-list" data-roles="investigation,writing-review-and-editing"><a href="https://elifesciences.org/articles/102467">Neurodiversity Annotated Reading List</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="open-educational-resources-chapter" data-roles="writing-review-and-editing"><a href="https://doi.org/10.35542/osf.io/sn693_v2">Open Educational Resources Chapter</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="conceptualization,investigation,methodology,project-administration,supervision,visualization,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Conceptualization, Investigation, Methodology, Project administration, Supervision, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="replication-research-journal-editorial-team" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - Editorial Team</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0003-0928-1139">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-0928-1139">Eftychia Koukouraki</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="flora-extractor" data-roles="software"><span class="contribution-project">FLoRA Extractor</span> <span class="contribution-roles">Software</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-8142-8492">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8142-8492">Marton Kovacs</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-9050-1471">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-9050-1471">Marta Kowal</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources,translation,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources, Translation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Josefine Krapp</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="project-manager,data-curation,formal-analysis,software"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Project manager, Data curation, Formal analysis, Software</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0006-8034-0401">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0006-8034-0401">Antonia Krasteva</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="adopting-principled-education" data-roles="data-curation,resources,writing-original-draft"><a href="https://forrt.org/adopting/">Adopting Principled Education</a> <span class="contribution-roles">Data curation, Resources, Writing – original draft</span></li>
    <li class="contribution" data-projects="forrt-s-curated-resources" data-roles="resources"><a href="https://forrt.org/resources/">FORRT's Curated Resources</a> <span class="contribution-roles">Resources</span></li>
    <li class="contribution" data-projects="glossary-bulgarian-translation" data-roles="resources,validation,translation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/bulgarian/">Glossary - Bulgarian Translation</a> <span class="contribution-roles">Resources, Validation, Translation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="open-educational-resources-chapter" data-roles="writing-review-and-editing"><a href="https://doi.org/10.35542/osf.io/sn693_v2">Open Educational Resources Chapter</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+2 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-credit" data-roles="resources"><a href="https://forrt.org/contributors/">Team Credit</a> <span class="contribution-roles">Resources</span></li>
    <li class="contribution" data-projects="team-outreach" data-roles="conceptualization,investigation,resources,visualization"><span class="contribution-project">Team Outreach</span> <span class="contribution-roles">Conceptualization, Investigation, Resources, Visualization</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0003-1578-3098">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1578-3098">Kai Krautter</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Ben Kretzler</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="flora-explorer" data-roles="software,validation,visualization"><span class="contribution-project">FLoRA Explorer</span> <span class="contribution-roles">Software, Validation, Visualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0006-1671-3904">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0006-1671-3904">Vincent Kühn</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Zeno Kujawa</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-9114-9323">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-9114-9323">Pooja Kulkarni</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Luisa Kulke</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0009-7656-7453">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0009-7656-7453">Prince Kumar</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-9451-7814">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-9451-7814">Renu Kumari</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="flora-extractor" data-roles="validation"><span class="contribution-project">FLoRA Extractor</span> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Niclas Kuper</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-7620-4462">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-7620-4462">Sebastian Kurten</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="ceres-manuscript" data-roles="writing-review-and-editing"><a href="https://osf.io/preprints/edarxiv/s73xb">CERES Manuscript</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation,validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation, Validation</span></li>
    <li class="contribution" data-projects="replication-research-journal-editorial-team" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - Editorial Team</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-l">
<h2 class="contributor-letter-heading">L</h2>
<ul class="contributor-rows">

<li class="contributor-group" id="0009-0008-5585-0324">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0008-5585-0324">Radoslaw P. Lach</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation,validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-3993-6127">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-3993-6127">Malgorzata Lagisz</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="landscape" data-roles="data-curation,investigation,methodology"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation, Investigation, Methodology</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-6725-3270">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-6725-3270">Annalise A. LaPlume</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-4252-4668">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-4252-4668">Larrie R. Laporte</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-portuguese-translation" data-roles="resources,translation"><span class="contribution-project">Glossary - Portuguese Translation</span> <span class="contribution-roles">Resources, Translation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-1101-3942">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1101-3942">Catherine Laverty</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft</span></li>
    <li class="contribution" data-projects="team-outreach" data-roles="conceptualization,resources,visualization"><span class="contribution-project">Team Outreach</span> <span class="contribution-roles">Conceptualization, Resources, Visualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-1629-3699">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1629-3699">Ljiljana B. Lazarevic</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-serbian-translation" data-roles="resources,translation"><a href="https://forrt.org/glossary/">Glossary - Serbian Translation</a> <span class="contribution-roles">Resources, Translation</span></li>
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-0433-0483">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-0433-0483">Aleksandra Lazić</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="landscape" data-roles="data-curation,methodology"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation, Methodology</span></li>
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="data-curation,investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Data curation, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-0080-1062">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-0080-1062">Oscar Lecuona</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0002-5600-0336">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0002-5600-0336">Jaeho Lee</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="data-curation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-9298-1488">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-9298-1488">Gavin Leech</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="conceptualization,data-curation,formal-analysis,investigation,software,writing-original-draft"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Conceptualization, Data curation, Formal analysis, Investigation, Software, Writing – original draft</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="conceptualization,data-curation,formal-analysis,investigation,software,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Conceptualization, Data curation, Formal analysis, Investigation, Software, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5839-8010">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5839-8010">Elen Le Foll</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="flora-notify-preprint-alerts" data-roles="data-curation,software"><span class="contribution-project">FLoRA - Notify preprint alerts</span> <span class="contribution-roles">Data curation, Software</span></li>
    <li class="contribution" data-projects="german-teaching-network-grant" data-roles="conceptualization,funding-acquisition,writing-original-draft,writing-review-and-editing"><span class="contribution-project">German Teaching Network Grant</span> <span class="contribution-roles">Conceptualization, Funding acquisition, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="replication-research-journal-editorial-team" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - Editorial Team</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Barbara Leitner</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="leo-waaijers-os-award" data-roles="project-lead"><span class="contribution-project">Leo Waaijers OS Award</span> <span class="contribution-roles">Project lead</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Ekaterina Leksina</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation,resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation, Resources</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Wanyin Li</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0007-2586-1834">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0007-2586-1834">Zelu Li</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-8069-0416">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-8069-0416">Michele C. Lim</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Chun-Yu Lin</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-8323-2699">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-8323-2699">Meng Liu</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-landscape" data-roles="project-lead"><span class="contribution-project">Team Landscape</span> <span class="contribution-roles">Project lead</span></li>
    <li class="contribution" data-projects="bmc-pedagogical-communities" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://doi.org/10.1186/s13104-022-05944-1">BMC Pedagogical Communities</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-lesson-plans" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/lesson-plans/">FORRT Lesson Plans</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="project-manager,data-curation,investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Project manager, Data curation, Investigation</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+7 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="methodology,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Methodology, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="landscape" data-roles="conceptualization,methodology"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Conceptualization, Methodology</span></li>
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="project-manager,data-curation,investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Project manager, Data curation, Investigation</span></li>
    <li class="contribution" data-projects="team-outreach" data-roles="conceptualization,resources"><span class="contribution-project">Team Outreach</span> <span class="contribution-roles">Conceptualization, Resources</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0002-1253-9711">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1253-9711">Ruoting Liu</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-chinese-translation" data-roles="methodology,resources,software,validation,translation"><a href="https://forrt.org/glossary/chinese/">Glossary - Chinese Translation</a> <span class="contribution-roles">Methodology, Resources, Software, Validation, Translation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Yi Liu</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-0420-2342">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-0420-2342">Kelly E. Lloyd</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt" data-roles="community-manager"><span class="contribution-project">FORRT</span> <span class="contribution-roles">Community manager</span></li>
    <li class="contribution" data-projects="team-cohesion" data-roles="project-lead"><span class="contribution-project">Team Cohesion</span> <span class="contribution-roles">Project lead</span></li>
    <li class="contribution" data-projects="team-ideas" data-roles="project-co-lead"><span class="contribution-project">Team Ideas</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-outreach" data-roles="project-lead"><span class="contribution-project">Team Outreach</span> <span class="contribution-roles">Project lead</span></li>
    <li class="contribution" data-projects="team-cohesion" data-roles="project-administration,resources,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Team Cohesion</span> <span class="contribution-roles">Project administration, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-ideas" data-roles="project-administration,resources"><span class="contribution-project">Team Ideas</span> <span class="contribution-roles">Project administration, Resources</span></li>
    <li class="contribution" data-projects="team-outreach" data-roles="conceptualization,investigation,project-administration,resources,visualization"><span class="contribution-project">Team Outreach</span> <span class="contribution-roles">Conceptualization, Investigation, Project administration, Resources, Visualization</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+5 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="getting-started-with-forrt" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><a href="https://docs.google.com/document/d/17ECRs6J8spO3CU6siheGL8weQ-TzdyAUpXIiIE8cUeI/edit?tab=t.0#heading=h.9uywlkccaw1">Getting Started with FORRT</a> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="open-educational-resources-chapter" data-roles="writing-review-and-editing"><a href="https://doi.org/10.35542/osf.io/sn693_v2">Open Educational Resources Chapter</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="summaries" data-roles="writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-curations" data-roles="resources"><a href="https://forrt.org/resources/">Team Curations</a> <span class="contribution-roles">Resources</span></li>
    <li class="contribution" data-projects="team-einstein-2025" data-roles="resources,writing-review-and-editing"><span class="contribution-project">Team Einstein 2025</span> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Feline Lohkamp</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-1501-4846">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1501-4846">Tina B. Lonsdorf</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-1363-833X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1363-833X">Nigel Mantou Lou</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation,resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation, Resources</span></li>
    <li class="contribution" data-projects="landscape" data-roles="data-curation,investigation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation, Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0007-6938-6190">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0007-6938-6190">Willem J. Louter</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="international-coordination-action-research-foundation-flanders-grant" data-roles="writing-review-and-editing"><span class="contribution-project">International Coordination Action Research Foundation - Flanders grant</span> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-credit" data-roles="resources"><a href="https://forrt.org/contributors/">Team Credit</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2603-7341">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2603-7341">Timo Lueke</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-7338-0567">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-7338-0567">Dermot Lynott</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-m">
<h2 class="contributor-letter-heading">M</h2>
<ul class="contributor-rows">

<li class="contributor-group">
  <h3 class="contributor-name">Sean Mackinnon</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3228-6501">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3228-6501">Christopher R. Madan</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Maximilian Maier</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0003-3658-9873">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0003-3658-9873">Sharan Maiya</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-3837-0088">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-3837-0088">Matthew C. Makel</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-lesson-plans" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/lesson-plans/">FORRT Lesson Plans</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="resources,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-1564-8865">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1564-8865">Marie Adrienne R. Manalili</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="neurodiversity-annotated-reading-list" data-roles="investigation,writing-original-draft,writing-review-and-editing"><a href="https://elifesciences.org/articles/102467">Neurodiversity Annotated Reading List</a> <span class="contribution-roles">Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Marta Mangiarulo</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-italian-translation" data-roles="resources,translation"><span class="contribution-project">Glossary - Italian Translation</span> <span class="contribution-roles">Resources, Translation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1912-1764">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1912-1764">Daniel Manrique-Castano</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-6394-7854">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6394-7854">Diego Manríquez-Robles</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-6243-104X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-6243-104X">Ruslana Margova</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,translation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Translation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-8456-4545">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8456-4545">Ana Carolina Marinho</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-credit" data-roles="project-lead"><a href="https://forrt.org/contributors/">Team Credit</a> <span class="contribution-roles">Project lead</span></li>
    <li class="contribution" data-projects="team-credit" data-roles="resources"><a href="https://forrt.org/contributors/">Team Credit</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-6539-5494">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-6539-5494">Tamara Marques</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="pedagogies" data-roles="visualization"><a href="https://forrt.org/pedagogies/">Pedagogies</a> <span class="contribution-roles">Visualization</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Naif A. Masrahi</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-arabic-translation" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/arabic/">Glossary - Arabic Translation</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Lisa Mathes</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-8459-359X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8459-359X">Adrien Mathy</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources,translation,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources, Translation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="neurodiversity-annotated-reading-list" data-roles="investigation,writing-original-draft,writing-review-and-editing"><a href="https://elifesciences.org/articles/102467">Neurodiversity Annotated Reading List</a> <span class="contribution-roles">Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-1695-2498">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1695-2498">Michael S. Matthews</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="landscape" data-roles="data-curation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-9582-842X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-9582-842X">Jennifer Mattschey</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-german-translation" data-roles="resources,translation"><a href="https://forrt.org/glossary/german/">Glossary - German Translation</a> <span class="contribution-roles">Resources, Translation</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="methodology,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Methodology, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-2777-6581">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-2777-6581">Karen Matvienko-Sikar</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="promoting-open-science-teaching-a-positive-inclusive-and-participatory-program-for-educators-post-edu" data-roles="project-co-lead"><span class="contribution-project">Promoting Open Science Teaching: A Positive, Inclusive and Participatory Program for
Educators (POST-Edu)</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="nwo-post-edu-grant" data-roles="conceptualization,writing-review-and-editing"><span class="contribution-project">NWO POST-EDU Grant</span> <span class="contribution-roles">Conceptualization, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-4926-3026">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-4926-3026">Brinna E. Mawhinney</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation,validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4737-2349">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4737-2349">Sarah K. McCann</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-advisory-board" data-roles="conceptualization"><a href="http://replicationresearch.org">Replication Research Journal - Advisory Board</a> <span class="contribution-roles">Conceptualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-3074-7944">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-3074-7944">Joanne McCuaig</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="getting-started-with-forrt" data-roles="writing-review-and-editing"><a href="https://docs.google.com/document/d/17ECRs6J8spO3CU6siheGL8weQ-TzdyAUpXIiIE8cUeI/edit?tab=t.0#heading=h.9uywlkccaw1">Getting Started with FORRT</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="summaries" data-roles="writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-1704-1135">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1704-1135">Ronan McGarrigle</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-lesson-plans" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/lesson-plans/">FORRT Lesson Plans</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-6049-6851">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-6049-6851">Quinnehtukqut McLamore</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="autism-and-open-science" data-roles="writing-review-and-editing"><span class="contribution-project">Autism &amp; Open Science</span> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-7855-6733">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-7855-6733">Kevin McManus</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-advisory-board" data-roles="conceptualization"><a href="http://replicationresearch.org">Replication Research Journal - Advisory Board</a> <span class="contribution-roles">Conceptualization</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">David McSharry</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-9135-6130">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-9135-6130">Kimberly L. Meidenbauer</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5495-713X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5495-713X">Anna Meier</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1655-5479">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1655-5479">Maria Meier</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="flora-zotero-plugin" data-roles="validation"><a href="https://forrt.org/flora-zotero/">FLoRA Zotero plugin</a> <span class="contribution-roles">Validation</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Claire R. Melia</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0009-0908-1998">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0009-0908-1998">Clarin Menezes</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="rep-wikipedia" data-roles="data-curation,validation"><span class="contribution-project">Rep Wikipedia</span> <span class="contribution-roles">Data curation, Validation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Alessio Merighi</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="pedagogies" data-roles="visualization"><a href="https://forrt.org/pedagogies/">Pedagogies</a> <span class="contribution-roles">Visualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1770-7585">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1770-7585">Thomas E. Metherell</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-7115-956X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-7115-956X">Molly A. Metz</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-0066-8222">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-0066-8222">Leticia Micheli</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt" data-roles="community-manager"><span class="contribution-project">FORRT</span> <span class="contribution-roles">Community manager</span></li>
    <li class="contribution" data-projects="promoting-open-science-teaching-a-positive-inclusive-and-participatory-program-for-educators-post-edu" data-roles="project-co-lead"><span class="contribution-project">Promoting Open Science Teaching: A Positive, Inclusive and Participatory Program for
Educators (POST-Edu)</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-cohesion" data-roles="project-co-lead"><span class="contribution-project">Team Cohesion</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-ethics" data-roles="project-co-lead"><a href="https://forrt.org/coc/">Team Ethics</a> <span class="contribution-roles">Project co-lead</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+26 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-ideas" data-roles="project-co-lead"><span class="contribution-project">Team Ideas</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-pedagogies" data-roles="project-lead"><a href="https://forrt.org/pedagogies/">Team Pedagogies</a> <span class="contribution-roles">Project lead</span></li>
    <li class="contribution" data-projects="team-summaries" data-roles="project-co-lead"><a href="https://forrt.org/summaries/">Team Summaries</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="adopting-principled-education" data-roles="data-curation,resources,writing-review-and-editing"><a href="https://forrt.org/adopting/">Adopting Principled Education</a> <span class="contribution-roles">Data curation, Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="bmc-pedagogical-communities" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://doi.org/10.1186/s13104-022-05944-1">BMC Pedagogical Communities</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="educators-corner" data-roles="conceptualization,project-administration,supervision,validation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Conceptualization, Project administration, Supervision, Validation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-germany-verein" data-roles="conceptualization,funding-acquisition,project-administration,writing-review-and-editing"><a href="https://forrt.org/about/charity/">FORRT Germany Verein</a> <span class="contribution-roles">Conceptualization, Funding acquisition, Project administration, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="funding-acquisition,investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Funding acquisition, Investigation</span></li>
    <li class="contribution" data-projects="forrt-self-assessment" data-roles="conceptualization,investigation,software,writing-original-draft,writing-review-and-editing"><span class="contribution-project">FORRT Self Assessment</span> <span class="contribution-roles">Conceptualization, Investigation, Software, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="data-curation,investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Data curation, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-s-manifesto" data-roles="supervision,visualization"><a href="https://osf.io/bnh7p_v1">FORRT's Manifesto</a> <span class="contribution-roles">Supervision, Visualization</span></li>
    <li class="contribution" data-projects="getting-started-with-forrt" data-roles="writing-review-and-editing"><a href="https://docs.google.com/document/d/17ECRs6J8spO3CU6siheGL8weQ-TzdyAUpXIiIE8cUeI/edit?tab=t.0#heading=h.9uywlkccaw1">Getting Started with FORRT</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary" data-roles="software,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Software, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="ioi-grant" data-roles="funding-acquisition,project-administration,supervision,writing-review-and-editing"><span class="contribution-project">IOI Grant</span> <span class="contribution-roles">Funding acquisition, Project administration, Supervision, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="nwo-post-edu-grant" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><span class="contribution-project">NWO POST-EDU Grant</span> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="nwo-trackrep-grant" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><span class="contribution-project">NWO TRACKREP Grant</span> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="oscars-grant-application" data-roles="resources,writing-review-and-editing"><span class="contribution-project">OSCARS Grant Application</span> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="open-educational-resources-chapter" data-roles="writing-review-and-editing"><a href="https://doi.org/10.35542/osf.io/sn693_v2">Open Educational Resources Chapter</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="pedagogies" data-roles="conceptualization,data-curation,investigation,project-administration,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/pedagogies/">Pedagogies</a> <span class="contribution-roles">Conceptualization, Data curation, Investigation, Project administration, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="funding-acquisition,investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Funding acquisition, Investigation</span></li>
    <li class="contribution" data-projects="summaries" data-roles="conceptualization,investigation,project-administration,resources,supervision,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Conceptualization, Investigation, Project administration, Resources, Supervision, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-curations" data-roles="resources"><a href="https://forrt.org/resources/">Team Curations</a> <span class="contribution-roles">Resources</span></li>
    <li class="contribution" data-projects="team-einstein-2023" data-roles="conceptualization,investigation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Team Einstein 2023</span> <span class="contribution-roles">Conceptualization, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-outreach" data-roles="conceptualization,resources,software,visualization"><span class="contribution-project">Team Outreach</span> <span class="contribution-roles">Conceptualization, Resources, Software, Visualization</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0001-5307-8029">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5307-8029">Sara L. Middleton</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-wheel-of-privilege" data-roles="project-co-lead"><a href="https://forrt.org/awop">Team Wheel of Privilege</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="aps-observer" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><a href="https://www.psychologicalscience.org/observer/gs-navigating-academia-as-neurodivergent-researchers">APS Observer</a> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="conceptualization,methodology,project-administration,software,supervision,visualization,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Conceptualization, Methodology, Project administration, Software, Supervision, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+3 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-booklet" data-roles="writing-review-and-editing"><a href="https://forrt.org/booklet/">FORRT Booklet</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0002-3933-6076">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-3933-6076">Nadica Miljković</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-serbian-translation" data-roles="resources,translation"><a href="https://forrt.org/glossary/">Glossary - Serbian Translation</a> <span class="contribution-roles">Resources, Translation</span></li>
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="data-curation,investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Data curation, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-2266-9736">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-2266-9736">Ryan A. Millager</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Thomas Miller</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-2553-1273">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-2553-1273">Jacob F. Miranda</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-cohesion" data-roles="project-co-lead"><span class="contribution-project">Team Cohesion</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="pedagogies" data-roles="conceptualization,investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/pedagogies/">Pedagogies</a> <span class="contribution-roles">Conceptualization, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="summaries" data-roles="writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-8088-4007">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8088-4007">Amanda Moehring</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Belay Moges</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-website" data-roles="project-manager"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Project manager</span></li>
    <li class="contribution" data-projects="team-website" data-roles="resources"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Claudia Mohr</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-external-member" data-roles="funding-acquisition,software"><a href="http://replicationresearch.org">Replication Research Journal - External Member</a> <span class="contribution-roles">Funding acquisition, Software</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3169-102X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3169-102X">Mohammed A. Mohsen</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-arabic-translation" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/arabic/">Glossary - Arabic Translation</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-7685-1034">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-7685-1034">Maria Montefinese</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources,translation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources, Translation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary-italian-translation" data-roles="resources,translation"><span class="contribution-project">Glossary - Italian Translation</span> <span class="contribution-roles">Resources, Translation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Don A. Moore</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1957-1941">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1957-1941">David Moreau</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-lesson-plans" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/lesson-plans/">FORRT Lesson Plans</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+3 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="landscape" data-roles="data-curation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation</span></li>
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="project-manager,investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Project manager, Investigation</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Nadja Moser</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0004-1727-9308">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0004-1727-9308">Victoria Moser</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-open-research-extension-chromium" data-roles="validation"><a href="https://chromewebstore.google.com/detail/forrt-ore-%E2%80%94-open-research/ffncppfcjjciahcjbpefhokklfcagodc?utm_source=item-share-cb">FORRT Open Research Extension (Chromium)</a> <span class="contribution-roles">Validation</span></li>
    <li class="contribution" data-projects="guide-to-carrying-out-replication-studies" data-roles="writing-review-and-editing"><a href="https://lukasroeseler.github.io/replicationresearch_mockup/">Guide to Carrying out Replication Studies</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="replication-research-journal-editorial-team" data-roles="conceptualization,resources"><a href="http://replicationresearch.org">Replication Research Journal - Editorial Team</a> <span class="contribution-roles">Conceptualization, Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-3520-2046">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-3520-2046">Ross Mounce</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-6316-5502">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6316-5502">Kellen Mrkva</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Aritra Mukherjee</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0006-6029-8808">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0006-6029-8808">Miriam Müller</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="flora-zotero-plugin" data-roles="visualization"><a href="https://forrt.org/flora-zotero/">FLoRA Zotero plugin</a> <span class="contribution-roles">Visualization</span></li>
    <li class="contribution" data-projects="replication-research-journal-editorial-team" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - Editorial Team</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-8624-3828">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-8624-3828">Jennifer Murphy</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0003-7624-8424">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0003-7624-8424">Joshua Muthu</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2363-4757">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2363-4757">Annalisa Myer</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-einstein-2022" data-roles="conceptualization,investigation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Team Einstein 2022</span> <span class="contribution-roles">Conceptualization, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-n">
<h2 class="contributor-letter-heading">N</h2>
<ul class="contributor-rows">

<li class="contributor-group" id="0009-0009-9720-4141">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0009-9720-4141">Jiří Nádvorník</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources,translation,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources, Translation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Niyatee Narkar</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Monika Nemcova</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3567-3881">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3567-3881">William X. Ngiam</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="summaries" data-roles="writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3953-1418">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3953-1418">Nathan D. Nguyen</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0002-6672-0476">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0002-6672-0476">Kacper Niklewicz</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5400-1952">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5400-1952">Lea Nobbe</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="ceres-manuscript" data-roles="writing-review-and-editing"><a href="https://osf.io/preprints/edarxiv/s73xb">CERES Manuscript</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-9957-4025">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-9957-4025">Emma Norris</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-6797-5476">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-6797-5476">Brian Nosek</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-advisory-board" data-roles="conceptualization"><a href="http://replicationresearch.org">Replication Research Journal - Advisory Board</a> <span class="contribution-roles">Conceptualization</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-o">
<h2 class="contributor-letter-heading">O</h2>
<ul class="contributor-rows">

<li class="contributor-group">
  <h3 class="contributor-name">Yvonne Oberholzer</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-0130-6602">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-0130-6602">Leal Oburoglu</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Valeria Occelli</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5882-3200">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5882-3200">Sebastian Ocklenburg</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="german-teaching-network-grant" data-roles="conceptualization,funding-acquisition,writing-original-draft"><span class="contribution-project">German Teaching Network Grant</span> <span class="contribution-roles">Conceptualization, Funding acquisition, Writing – original draft</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0002-6502-2430">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0002-6502-2430">Tosan Okome</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2976-3330">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2976-3330">Catia M. Oliveira</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="methodology,resources,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Methodology, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3682-8363">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3682-8363">Jørgen Ø. Olsnes</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Seun Olufemi</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-website" data-roles="project-manager"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Project manager</span></li>
    <li class="contribution" data-projects="team-website" data-roles="resources"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0007-4939-0766">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0007-4939-0766">Rían O'Mahoney</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="project-manager,data-curation,formal-analysis,writing-review-and-editing"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Project manager, Data curation, Formal analysis, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-4585-2149">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-4585-2149">Aoife O'Mahony</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-summaries" data-roles="project-co-lead"><a href="https://forrt.org/summaries/">Team Summaries</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation,investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation, Investigation</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+6 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,resources,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="landscape" data-roles="data-curation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="summaries" data-roles="methodology,project-administration,resources,visualization,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Methodology, Project administration, Resources, Visualization, Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Caleb Onoja Akogwu</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Danna Oomen</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="supervision"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Supervision</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0003-5447-8034">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0003-5447-8034">Prince Oppong Boakye</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-editorial-team" data-roles="methodology,validation,writing-original-draft,writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - Editorial Team</a> <span class="contribution-roles">Methodology, Validation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2937-4183">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2937-4183">Amy Orben</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="ceres-manuscript" data-roles="conceptualization"><a href="https://osf.io/preprints/edarxiv/s73xb">CERES Manuscript</a> <span class="contribution-roles">Conceptualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0005-5333-2038">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0005-5333-2038">Maureen Osano</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-9818-4642">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-9818-4642">Nikita Otstavnov</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-4273-9394">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-4273-9394">Asil A. Özdoğru</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="data-curation,investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Data curation, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-p">
<h2 class="contributor-letter-heading">P</h2>
<ul class="contributor-rows">

<li class="contributor-group">
  <h3 class="contributor-name">Julian Packheiser</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5591-8551">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5591-8551">Shubham Pandey</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-summaries" data-roles="project-manager"><a href="https://forrt.org/summaries/">Team Summaries</a> <span class="contribution-roles">Project manager</span></li>
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+2 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="summaries" data-roles="project-administration,resources,visualization,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Project administration, Resources, Visualization, Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Hugh Panton</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5566-9658">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5566-9658">Frank Papenmeier</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1367-2282">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1367-2282">Adam J. Parker</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-7048-4093">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-7048-4093">Sam Parsons</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-clusters" data-roles="project-co-lead"><a href="https://forrt.org/clusters/">Team Clusters</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-database" data-roles="project-co-lead"><a href="https://forrt.org/resources/">Team Database</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-ethics" data-roles="project-co-lead"><a href="https://forrt.org/coc/">Team Ethics</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-glossary-phase-1" data-roles="project-co-lead"><a href="https://forrt.org/glossary/">Team Glossary | Phase 1</a> <span class="contribution-roles">Project co-lead</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+17 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-manuscript-manifesto" data-roles="project-lead"><span class="contribution-project">Team Manuscript/Manifesto</span> <span class="contribution-roles">Project lead</span></li>
    <li class="contribution" data-projects="team-website" data-roles="project-co-lead"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="adopting-principled-education" data-roles="conceptualization,data-curation,resources,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/adopting/">Adopting Principled Education</a> <span class="contribution-roles">Conceptualization, Data curation, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="bmc-pedagogical-communities" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://doi.org/10.1186/s13104-022-05944-1">BMC Pedagogical Communities</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="educators-corner" data-roles="conceptualization,project-administration,supervision,validation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Conceptualization, Project administration, Supervision, Validation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-lesson-plans" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/lesson-plans/">FORRT Lesson Plans</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="funding-acquisition"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Funding acquisition</span></li>
    <li class="contribution" data-projects="forrt-self-assessment" data-roles="conceptualization,investigation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">FORRT Self Assessment</span> <span class="contribution-roles">Conceptualization, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="data-curation,investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Data curation, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-s-curated-resources" data-roles="conceptualization,supervision"><a href="https://forrt.org/resources/">FORRT's Curated Resources</a> <span class="contribution-roles">Conceptualization, Supervision</span></li>
    <li class="contribution" data-projects="forrt-s-manifesto" data-roles="conceptualization,supervision,visualization"><a href="https://osf.io/bnh7p_v1">FORRT's Manifesto</a> <span class="contribution-roles">Conceptualization, Supervision, Visualization</span></li>
    <li class="contribution" data-projects="getting-started-with-forrt" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://docs.google.com/document/d/17ECRs6J8spO3CU6siheGL8weQ-TzdyAUpXIiIE8cUeI/edit?tab=t.0#heading=h.9uywlkccaw1">Getting Started with FORRT</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary" data-roles="conceptualization,investigation,methodology,project-administration,validation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Conceptualization, Investigation, Methodology, Project administration, Validation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="nwo-trackrep-grant" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><span class="contribution-project">NWO TRACKREP Grant</span> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="funding-acquisition"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Funding acquisition</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-einstein-2022" data-roles="conceptualization,investigation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Team Einstein 2022</span> <span class="contribution-roles">Conceptualization, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-website" data-roles="resources"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Resources</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Mariola Paruzel-Czachura</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5535-7141">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5535-7141">Mariella Paul</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="landscape" data-roles="data-curation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-3896-5145">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-3896-5145">Yuri G. Pavlov</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-9231-5100">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-9231-5100">Zoran Pavlović</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="project-manager,data-curation,investigation,resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Project manager, Data curation, Investigation, Resources</span></li>
    <li class="contribution" data-projects="glossary-serbian-translation" data-roles="resources,translation"><a href="https://forrt.org/glossary/">Glossary - Serbian Translation</a> <span class="contribution-roles">Resources, Translation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="project-manager,data-curation,investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Project manager, Data curation, Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-7089-6103">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-7089-6103">Amy Pearson</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-6196-4191">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6196-4191">Pasquale Pellegrini</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="flora-notify-preprint-alerts" data-roles="software,writing-review-and-editing"><span class="contribution-project">FLoRA - Notify preprint alerts</span> <span class="contribution-roles">Software, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5259-642X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5259-642X">Charlotte R. Pennington</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-mapping-open-science-organizations" data-roles="project-co-lead"><a href="https://forrt.org/mapping-os/">Team Mapping Open Science Organizations</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-replication-crisis-paper" data-roles="project-co-lead"><a href="https://forrt.org/positive-changes-replication-crisis">Team Replication Crisis Paper</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="bmc-pedagogical-communities" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://doi.org/10.1186/s13104-022-05944-1">BMC Pedagogical Communities</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+10 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-lesson-plans" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/lesson-plans/">FORRT Lesson Plans</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="project-manager,data-curation,investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Project manager, Data curation, Investigation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="guide-to-carrying-out-replication-studies" data-roles="writing-review-and-editing"><a href="https://lukasroeseler.github.io/replicationresearch_mockup/">Guide to Carrying out Replication Studies</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,resources,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="international-initiatives-to-enhance-awareness-and-uptake-of-open-research-in-psychology" data-roles="conceptualization,data-curation,formal-analysis,funding-acquisition,investigation,methodology,project-administration,resources,supervision,validation,visualization,writing-original-draft,writing-review-and-editing"><a href="https://doi.org/10.1098/rsos.241726">International Initiatives to Enhance Awareness and Uptake of Open Research in Psychology</a> <span class="contribution-roles">Conceptualization, Data curation, Formal analysis, Funding acquisition, Investigation, Methodology, Project administration, Resources, Supervision, Validation, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="landscape" data-roles="data-curation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation</span></li>
    <li class="contribution" data-projects="mapping-open-science-communities" data-roles="conceptualization,funding-acquisition,investigation,project-administration,supervision,validation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/mapping-os/">Mapping Open Science Communities</a> <span class="contribution-roles">Conceptualization, Funding acquisition, Investigation, Project administration, Supervision, Validation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0002-1305-0547">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1305-0547">Nikolay Petrov</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation,validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-4924-9857">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-4924-9857">Jenny M. Phan</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="aps-observer" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><a href="https://www.psychologicalscience.org/observer/gs-navigating-academia-as-neurodivergent-researchers">APS Observer</a> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="autism-and-open-science" data-roles="writing-review-and-editing"><span class="contribution-project">Autism &amp; Open Science</span> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="participatory-research-primer-bps" data-roles="writing-review-and-editing"><a href="https://doi.org/10.53841/bpscog.2023.1.8.23">Participatory Research Primer (BPS)</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-7242-9207">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-7242-9207">Jade S. Pickering</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-7487-7898">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-7487-7898">Merle-Marie Pittelkow</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="guide-to-carrying-out-replication-studies" data-roles="writing-review-and-editing"><a href="https://lukasroeseler.github.io/replicationresearch_mockup/">Guide to Carrying out Replication Studies</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="methodology,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Methodology, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-9395-0894">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-9395-0894">Irene S. Plank</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="flora-notify-preprint-alerts" data-roles="data-curation,software,writing-review-and-editing"><span class="contribution-project">FLoRA - Notify preprint alerts</span> <span class="contribution-roles">Data curation, Software, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3625-1357">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3625-1357">Esther Plomp</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Willem Plomp</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-6748-6020">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6748-6020">Paul E. Plonski</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-7386-297X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-7386-297X">Christina Pomareda</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-6614-0338">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-6614-0338">Simon Porcher</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-3734-8006">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-3734-8006">Madeleine Pownall</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="promoting-open-science-teaching-a-positive-inclusive-and-participatory-program-for-educators-post-edu" data-roles="project-co-lead"><span class="contribution-project">Promoting Open Science Teaching: A Positive, Inclusive and Participatory Program for
Educators (POST-Edu)</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-impact-on-students" data-roles="project-co-lead"><a href="https://forrt.org/impact/">Team Impact on Students</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-lesson-plans-phase-1" data-roles="project-co-lead"><a href="https://forrt.org/lesson-plans/">Team Lesson Plans  | Phase 1</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="bmc-pedagogical-communities" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://doi.org/10.1186/s13104-022-05944-1">BMC Pedagogical Communities</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+10 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="ceres-manuscript" data-roles="conceptualization,project-administration,writing-original-draft,writing-review-and-editing"><a href="https://osf.io/preprints/edarxiv/s73xb">CERES Manuscript</a> <span class="contribution-roles">Conceptualization, Project administration, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-lesson-plans" data-roles="conceptualization,data-curation,investigation,project-administration,resources,supervision,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/lesson-plans/">FORRT Lesson Plans</a> <span class="contribution-roles">Conceptualization, Data curation, Investigation, Project administration, Resources, Supervision, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="conceptualization,formal-analysis,investigation,methodology,project-administration,resources,software,supervision,validation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Conceptualization, Formal analysis, Investigation, Methodology, Project administration, Resources, Software, Supervision, Validation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="nwo-post-edu-grant" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><span class="contribution-project">NWO POST-EDU Grant</span> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="oscars-grant-application" data-roles="resources,writing-review-and-editing"><span class="contribution-project">OSCARS Grant Application</span> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="summaries" data-roles="writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-einstein-2022" data-roles="conceptualization,investigation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Team Einstein 2022</span> <span class="contribution-roles">Conceptualization, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0002-2553-2359">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2553-2359">Aleksandr Pravednikov</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-6213-3496">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6213-3496">Sara Priem</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources,translation,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources, Translation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-1446-196X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1446-196X">Ekaterina Pronizius</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2225-5245">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2225-5245">Andrew Pua</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="team-outreach" data-roles="conceptualization,software"><span class="contribution-project">Team Outreach</span> <span class="contribution-roles">Conceptualization, Software</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5126-3781">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5126-3781">Danka Purić</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-serbian-translation" data-roles="resources,translation"><a href="https://forrt.org/glossary/">Glossary - Serbian Translation</a> <span class="contribution-roles">Resources, Translation</span></li>
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-3024-3535">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-3024-3535">Katarzyna Pypno-Blajda</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-q">
<h2 class="contributor-letter-heading">Q</h2>
<ul class="contributor-rows">

<li class="contributor-group" id="0000-0002-0751-0172">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-0751-0172">Kimberly Quinn</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-ethics" data-roles="project-co-lead"><a href="https://forrt.org/coc/">Team Ethics</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="getting-started-with-forrt" data-roles="writing-review-and-editing"><a href="https://docs.google.com/document/d/17ECRs6J8spO3CU6siheGL8weQ-TzdyAUpXIiIE8cUeI/edit?tab=t.0#heading=h.9uywlkccaw1">Getting Started with FORRT</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1147-4135">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1147-4135">Riva Quiroga</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-credit" data-roles="project-manager"><a href="https://forrt.org/contributors/">Team Credit</a> <span class="contribution-roles">Project manager</span></li>
    <li class="contribution" data-projects="forrt-lighthouse" data-roles="software"><a href="https://www.lighthouse.forrt.org/">FORRT Lighthouse</a> <span class="contribution-roles">Software</span></li>
    <li class="contribution" data-projects="rep-wikipedia" data-roles="conceptualization,project-administration,software,validation"><span class="contribution-project">Rep Wikipedia</span> <span class="contribution-roles">Conceptualization, Project administration, Software, Validation</span></li>
    <li class="contribution" data-projects="team-credit" data-roles="formal-analysis,resources,software,visualization"><a href="https://forrt.org/contributors/">Team Credit</a> <span class="contribution-roles">Formal analysis, Resources, Software, Visualization</span></li>
    <li class="contribution" data-projects="team-website" data-roles="software"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Software</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-r">
<h2 class="contributor-letter-heading">R</h2>
<ul class="contributor-rows">

<li class="contributor-group" id="0000-0002-1404-0471">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1404-0471">Rima-Maria Rahal</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="german-teaching-network-grant" data-roles="funding-acquisition"><span class="contribution-project">German Teaching Network Grant</span> <span class="contribution-roles">Funding acquisition</span></li>
    <li class="contribution" data-projects="replication-research-journal-advisory-board" data-roles="conceptualization"><a href="http://replicationresearch.org">Replication Research Journal - Advisory Board</a> <span class="contribution-roles">Conceptualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5218-8015">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5218-8015">Thipparapu Rajesh</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0008-8317-073X">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0008-8317-073X">Anusha V. Ramji</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="autism-and-open-science" data-roles="writing-review-and-editing"><span class="contribution-project">Autism &amp; Open Science</span> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="participatory-research-primer-bps" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://doi.org/10.53841/bpscog.2023.1.8.23">Participatory Research Primer (BPS)</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5805-5544">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5805-5544">Manuel Rausch</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2051-985X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2051-985X">Husnain Raza</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Robert Reason</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="data-curation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Tobias R. Rebholz</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Alice Rees</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-6079-9323">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6079-9323">Graham Reid</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="summaries" data-roles="writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-8754-5510">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-8754-5510">Rachel Renbarger</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0006-2864-4424">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0006-2864-4424">Hakile Resulbegoviq</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-opportunities" data-roles="project-lead"><span class="contribution-project">Team Opportunities</span> <span class="contribution-roles">Project lead</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
    <li class="contribution" data-projects="open-educational-resources-chapter" data-roles="visualization"><a href="https://doi.org/10.35542/osf.io/sn693_v2">Open Educational Resources Chapter</a> <span class="contribution-roles">Visualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-0919-4879">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-0919-4879">Elena Richert</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5990-0087">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5990-0087">Helene Richter</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-external-member" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - External Member</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4078-3954">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4078-3954">Maike Richter</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-external-member" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - External Member</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4131-7891">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4131-7891">Lydia Riedl</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-original-draft"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – original draft</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5330-7634">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5330-7634">Eike Rinke</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-s-manifesto" data-roles="supervision"><a href="https://osf.io/bnh7p_v1">FORRT's Manifesto</a> <span class="contribution-roles">Supervision</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Sonia Rishi</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Anamara Ritt-Olson</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="ceres-manuscript" data-roles="conceptualization,writing-review-and-editing"><a href="https://osf.io/preprints/edarxiv/s73xb">CERES Manuscript</a> <span class="contribution-roles">Conceptualization, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-7333-0903">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-7333-0903">Olly M. Robertson</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-lesson-plans" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/lesson-plans/">FORRT Lesson Plans</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-3326-864X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-3326-864X">Dominique G. Roche</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-7774-3433">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-7774-3433">Jan P. Röer</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="autism-and-open-science" data-roles="writing-review-and-editing"><span class="contribution-project">Autism &amp; Open Science</span> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+2 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0003-1400-2739">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1400-2739">Timo B. Roettger</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="conceptualization,data-curation,formal-analysis,investigation,methodology,project-administration,resources,software,validation,visualization,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Project administration, Resources, Software, Validation, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0007-7544-393X">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0007-7544-393X">Jessica Röseler</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation,validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-6446-1901">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6446-1901">Lukas Röseler</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="project-co-lead"><a href="https://forrt.org/replication-hub/#:~:text=FORRT%20Replication%20Database%20%28FReD%29">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="forrt-robustness-lighthouse" data-roles="project-co-lead"><a href="https://forrt.org/replication-hub/#:~:text=FORRT%20Replication%20Database%20%28FReD%29">FORRT Robustness Lighthouse</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-replication-hub" data-roles="project-co-lead"><a href="https://forrt.org/replication-hub/">Team Replication Hub</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="adopting-principled-education" data-roles="writing-review-and-editing"><a href="https://forrt.org/adopting/">Adopting Principled Education</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="conceptualization,data-curation,formal-analysis,funding-acquisition,investigation,methodology,project-administration,resources,software,supervision,validation,visualization,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Conceptualization, Data curation, Formal analysis, Funding acquisition, Investigation, Methodology, Project administration, Resources, Software, Supervision, Validation, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-robustness-lighthouse" data-roles="conceptualization"><span class="contribution-project">FORRT Robustness Lighthouse</span> <span class="contribution-roles">Conceptualization</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+20 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="flora-notify-preprint-alerts" data-roles="conceptualization,funding-acquisition,software,supervision,writing-review-and-editing"><span class="contribution-project">FLoRA - Notify preprint alerts</span> <span class="contribution-roles">Conceptualization, Funding acquisition, Software, Supervision, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="flora-explorer" data-roles="conceptualization,funding-acquisition,project-administration,validation"><span class="contribution-project">FLoRA Explorer</span> <span class="contribution-roles">Conceptualization, Funding acquisition, Project administration, Validation</span></li>
    <li class="contribution" data-projects="flora-extractor" data-roles="conceptualization"><span class="contribution-project">FLoRA Extractor</span> <span class="contribution-roles">Conceptualization</span></li>
    <li class="contribution" data-projects="flora-zotero-plugin" data-roles="conceptualization,software"><a href="https://forrt.org/flora-zotero/">FLoRA Zotero plugin</a> <span class="contribution-roles">Conceptualization, Software</span></li>
    <li class="contribution" data-projects="forrt-booklet" data-roles="writing-review-and-editing"><a href="https://forrt.org/booklet/">FORRT Booklet</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-germany-verein" data-roles="conceptualization,funding-acquisition,project-administration,writing-original-draft"><a href="https://forrt.org/about/charity/">FORRT Germany Verein</a> <span class="contribution-roles">Conceptualization, Funding acquisition, Project administration, Writing – original draft</span></li>
    <li class="contribution" data-projects="forrt-lighthouse" data-roles="conceptualization"><a href="https://www.lighthouse.forrt.org/">FORRT Lighthouse</a> <span class="contribution-roles">Conceptualization</span></li>
    <li class="contribution" data-projects="forrt-open-research-extension-chromium" data-roles="conceptualization"><a href="https://chromewebstore.google.com/detail/forrt-ore-%E2%80%94-open-research/ffncppfcjjciahcjbpefhokklfcagodc?utm_source=item-share-cb">FORRT Open Research Extension (Chromium)</a> <span class="contribution-roles">Conceptualization</span></li>
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="fred-r-package" data-roles="conceptualization,software"><a href="https://forrt.org/fred/">FReD R package</a> <span class="contribution-roles">Conceptualization, Software</span></li>
    <li class="contribution" data-projects="german-teaching-network-grant" data-roles="funding-acquisition,resources,software"><span class="contribution-project">German Teaching Network Grant</span> <span class="contribution-roles">Funding acquisition, Resources, Software</span></li>
    <li class="contribution" data-projects="guide-to-carrying-out-replication-studies" data-roles="conceptualization,project-administration,supervision,writing-original-draft,writing-review-and-editing"><a href="https://lukasroeseler.github.io/replicationresearch_mockup/">Guide to Carrying out Replication Studies</a> <span class="contribution-roles">Conceptualization, Project administration, Supervision, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="pubpeer-repnote" data-roles="conceptualization"><span class="contribution-project">Pubpeer RepNote</span> <span class="contribution-roles">Conceptualization</span></li>
    <li class="contribution" data-projects="rep-wikipedia" data-roles="conceptualization"><span class="contribution-project">Rep Wikipedia</span> <span class="contribution-roles">Conceptualization</span></li>
    <li class="contribution" data-projects="replication-research-journal-editorial-team" data-roles="conceptualization,data-curation,funding-acquisition,investigation,project-administration,resources,software,supervision,validation,visualization,writing-original-draft,writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - Editorial Team</a> <span class="contribution-roles">Conceptualization, Data curation, Funding acquisition, Investigation, Project administration, Resources, Software, Supervision, Validation, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reprocrowd" data-roles="conceptualization,project-administration,resources,software,supervision,visualization"><span class="contribution-project">ReproCrowd</span> <span class="contribution-roles">Conceptualization, Project administration, Resources, Software, Supervision, Visualization</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="project-manager,conceptualization,data-curation,funding-acquisition,investigation,software"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Project manager, Conceptualization, Data curation, Funding acquisition, Investigation, Software</span></li>
    <li class="contribution" data-projects="team-curations" data-roles="resources"><a href="https://forrt.org/resources/">Team Curations</a> <span class="contribution-roles">Resources</span></li>
    <li class="contribution" data-projects="team-einstein-2023" data-roles="conceptualization,investigation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Team Einstein 2023</span> <span class="contribution-roles">Conceptualization, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-einstein-2025" data-roles="resources,writing-review-and-editing"><span class="contribution-project">Team Einstein 2025</span> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0001-8711-1675">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-8711-1675">Robert M. Ross</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation,resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation, Resources</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,resources,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="neurodiversity-annotated-reading-list" data-roles="formal-analysis,investigation,writing-review-and-editing"><a href="https://elifesciences.org/articles/102467">Neurodiversity Annotated Reading List</a> <span class="contribution-roles">Formal analysis, Investigation, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+1 more project</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0002-1005-7452">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1005-7452">Laura Rosseel</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="international-coordination-action-research-foundation-flanders-grant" data-roles="writing-review-and-editing"><span class="contribution-project">International Coordination Action Research Foundation - Flanders grant</span> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Milena V. Rota</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-italian-translation" data-roles="resources,translation"><span class="contribution-project">Glossary - Italian Translation</span> <span class="contribution-roles">Resources, Translation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-7354-5330">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-7354-5330">Neea Rusch</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-open-research-extension-chromium" data-roles="software"><a href="https://chromewebstore.google.com/detail/forrt-ore-%E2%80%94-open-research/ffncppfcjjciahcjbpefhokklfcagodc?utm_source=item-share-cb">FORRT Open Research Extension (Chromium)</a> <span class="contribution-roles">Software</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Simone Russo</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Colleen Russo Johnson</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="ceres-manuscript" data-roles="conceptualization"><a href="https://osf.io/preprints/edarxiv/s73xb">CERES Manuscript</a> <span class="contribution-roles">Conceptualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1651-9777">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1651-9777">Nicolas Ruytenbeek</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="international-coordination-action-research-foundation-flanders-grant" data-roles="project-administration,writing-review-and-editing"><span class="contribution-project">International Coordination Action Research Foundation - Flanders grant</span> <span class="contribution-roles">Project administration, Writing – review &amp; editing</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-s">
<h2 class="contributor-letter-heading">S</h2>
<ul class="contributor-rows">

<li class="contributor-group" id="0000-0001-7055-0567">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-7055-0567">Marianne Saam</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-advisory-board" data-roles="conceptualization"><a href="http://replicationresearch.org">Replication Research Journal - Advisory Board</a> <span class="contribution-roles">Conceptualization</span></li>
    <li class="contribution" data-projects="replication-research-journal-external-member" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - External Member</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-7714-4841">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-7714-4841">Shanu Sadhwani</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-original-draft"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – original draft</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-4052-3469">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-4052-3469">Alaa M. Saleh</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-arabic-translation" data-roles="resources,supervision,writing-review-and-editing"><a href="https://forrt.org/glossary/arabic/">Glossary - Arabic Translation</a> <span class="contribution-roles">Resources, Supervision, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5585-9539">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5585-9539">Julia Fabienne Sandkühler</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation,validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-7876-0101">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-7876-0101">Alejandro Sandoval-Lentisco</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation,validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation, Validation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Ben Saunders</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-1194-0113">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1194-0113">Sarah A. Sauvé</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-citation-politics" data-roles="project-co-lead"><span class="contribution-project">Team Citation Politics</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources,translation,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources, Translation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-booklet" data-roles="writing-review-and-editing"><a href="https://forrt.org/booklet/">FORRT Booklet</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+3 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="landscape" data-roles="data-curation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation</span></li>
    <li class="contribution" data-projects="unesco-un-application" data-roles="writing-review-and-editing"><span class="contribution-project">UNESCO/UN Application</span> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Elisabeth Sawatzky</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-external-member" data-roles="funding-acquisition,software"><a href="http://replicationresearch.org">Replication Research Journal - External Member</a> <span class="contribution-roles">Funding acquisition, Software</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0006-3115-1399">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0006-3115-1399">Mirijam Schaaf</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="ceres-manuscript" data-roles="writing-review-and-editing"><a href="https://osf.io/preprints/edarxiv/s73xb">CERES Manuscript</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0009-8035-3685">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0009-8035-3685">Hannes Schätzle</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="rep-wikipedia" data-roles="data-curation,validation"><span class="contribution-project">Rep Wikipedia</span> <span class="contribution-roles">Data curation, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4503-3853">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4503-3853">Guido Scherp</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-advisory-board" data-roles="conceptualization"><a href="http://replicationresearch.org">Replication Research Journal - Advisory Board</a> <span class="contribution-roles">Conceptualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-8036-5859">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-8036-5859">Birgit Schmidt</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-9946-5953">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-9946-5953">Kathleen Schmidt</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-3772-4198">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-3772-4198">Jürgen Schneider</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="landscape" data-roles="data-curation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-4557-2753">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-4557-2753">Christof Schöch</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="guide-to-carrying-out-replication-studies" data-roles="writing-review-and-editing"><a href="https://lukasroeseler.github.io/replicationresearch_mockup/">Guide to Carrying out Replication Studies</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="replication-research-journal-advisory-board" data-roles="conceptualization"><a href="http://replicationresearch.org">Replication Research Journal - Advisory Board</a> <span class="contribution-roles">Conceptualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-8282-3910">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8282-3910">Felix Schönbrodt</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-external-member" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - External Member</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0002-7471-5116">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0002-7471-5116">Sophie M. Schüller</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="project-manager,data-curation,validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Project manager, Data curation, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-7781-5310">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-7781-5310">Melissa Schuring</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="international-coordination-action-research-foundation-flanders-grant" data-roles="writing-review-and-editing"><span class="contribution-project">International Coordination Action Research Foundation - Flanders grant</span> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Astrid Schütz</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="project-manager,funding-acquisition,supervision"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Project manager, Funding acquisition, Supervision</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-0129-0340">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-0129-0340">Nina R. Schwarzbach</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-just-os" data-roles="project-co-lead"><a href="https://just-os.web.rug.nl/">Team JUST-OS</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="forrt-s-curated-resources" data-roles="resources"><a href="https://forrt.org/resources/">FORRT's Curated Resources</a> <span class="contribution-roles">Resources</span></li>
    <li class="contribution" data-projects="just-os" data-roles="conceptualization,data-curation,funding-acquisition,investigation,methodology,project-administration,resources,supervision,visualization,writing-original-draft,writing-review-and-editing"><a href="https://www.just-os.org/">JUST-OS</a> <span class="contribution-roles">Conceptualization, Data curation, Funding acquisition, Investigation, Methodology, Project administration, Resources, Supervision, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0009-3868-5264">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0009-3868-5264">Kira H. Schweickhardt</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="reprocrowd" data-roles="conceptualization"><span class="contribution-project">ReproCrowd</span> <span class="contribution-roles">Conceptualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5071-0180">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5071-0180">Leonardo Seda</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="data-curation,investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Data curation, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-8960-9642">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8960-9642">Heidi Seibold</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-advisory-board" data-roles="conceptualization"><a href="http://replicationresearch.org">Replication Research Journal - Advisory Board</a> <span class="contribution-roles">Conceptualization</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Christian Seida</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="project-manager,data-curation,formal-analysis,software"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Project manager, Data curation, Formal analysis, Software</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Nuño Sempere</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Owen N. Shahim</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-4064-0091">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-4064-0091">Sabrina Shajeen Alam</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="ceres-manuscript" data-roles="writing-review-and-editing"><a href="https://osf.io/preprints/edarxiv/s73xb">CERES Manuscript</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2501-2492">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2501-2492">Moustafa M. Shalaby</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-arabic-translation" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/glossary/arabic/">Glossary - Arabic Translation</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3190-6772">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3190-6772">John J. Shaw</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt" data-roles="community-manager"><span class="contribution-project">FORRT</span> <span class="contribution-roles">Community manager</span></li>
    <li class="contribution" data-projects="team-curations" data-roles="project-lead"><a href="https://forrt.org/resources/">Team Curations</a> <span class="contribution-roles">Project lead</span></li>
    <li class="contribution" data-projects="team-ideas" data-roles="project-co-lead"><span class="contribution-project">Team Ideas</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-neurodiversity" data-roles="project-co-lead"><a href="https://forrt.org/neurodiversity/">Team Neurodiversity</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-curations" data-roles="conceptualization,project-administration,resources,supervision,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/resources/">Team Curations</a> <span class="contribution-roles">Conceptualization, Project administration, Resources, Supervision, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+15 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="aps-observer" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><a href="https://www.psychologicalscience.org/observer/gs-navigating-academia-as-neurodivergent-researchers">APS Observer</a> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="adopting-principled-education" data-roles="data-curation,resources,supervision"><a href="https://forrt.org/adopting/">Adopting Principled Education</a> <span class="contribution-roles">Data curation, Resources, Supervision</span></li>
    <li class="contribution" data-projects="autism-and-open-science" data-roles="writing-review-and-editing"><span class="contribution-project">Autism &amp; Open Science</span> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-booklet" data-roles="writing-review-and-editing"><a href="https://forrt.org/booklet/">FORRT Booklet</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-lesson-plans" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/lesson-plans/">FORRT Lesson Plans</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="getting-started-with-forrt" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://docs.google.com/document/d/17ECRs6J8spO3CU6siheGL8weQ-TzdyAUpXIiIE8cUeI/edit?tab=t.0#heading=h.9uywlkccaw1">Getting Started with FORRT</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,resources,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="neurodivergent-authors-database" data-roles="conceptualization,data-curation,funding-acquisition"><a href="https://docs.google.com/spreadsheets/d/1OnfQB1OqC00OflwTuRPBhG5NfX-_oLxxoTM_F_J5t5c/edit?gid=699666261#gid=699666261">Neurodivergent Authors Database</a> <span class="contribution-roles">Conceptualization, Data curation, Funding acquisition</span></li>
    <li class="contribution" data-projects="oscars-grant-application" data-roles="resources,writing-review-and-editing"><span class="contribution-project">OSCARS Grant Application</span> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="participatory-research-primer-bps" data-roles="writing-review-and-editing"><a href="https://doi.org/10.53841/bpscog.2023.1.8.23">Participatory Research Primer (BPS)</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-cohesion" data-roles="resources,writing-review-and-editing"><span class="contribution-project">Team Cohesion</span> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-einstein-2025" data-roles="resources"><span class="contribution-project">Team Einstein 2025</span> <span class="contribution-roles">Resources</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0001-6038-6142">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-6038-6142">Yuichi Shoda</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="equity-in-open-scholarship" data-roles="conceptualization,data-curation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Equity in Open Scholarship</span> <span class="contribution-roles">Conceptualization, Data curation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-9558-4648">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-9558-4648">Björn S. Siepe</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-0095-339X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-0095-339X">Priya Silverstein</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="nowhere-lab" data-roles="community-manager"><span class="contribution-project">Nowhere Lab</span> <span class="contribution-roles">Community manager</span></li>
    <li class="contribution" data-projects="open-research-book" data-roles="project-co-lead"><span class="contribution-project">Open Research Book</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="open-research-book" data-roles="conceptualization,writing-original-draft"><a href="https://forrt.org/open-research-course/">Open Research Book</a> <span class="contribution-roles">Conceptualization, Writing – original draft</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+5 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="guide-to-carrying-out-replication-studies" data-roles="writing-review-and-editing"><a href="https://lukasroeseler.github.io/replicationresearch_mockup/">Guide to Carrying out Replication Studies</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="open-educational-resources-chapter" data-roles="writing-review-and-editing"><a href="https://doi.org/10.35542/osf.io/sn693_v2">Open Educational Resources Chapter</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="replication-research-journal-advisory-board" data-roles="conceptualization"><a href="http://replicationresearch.org">Replication Research Journal - Advisory Board</a> <span class="contribution-roles">Conceptualization</span></li>
    <li class="contribution" data-projects="replication-research-journal-external-member" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - External Member</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0001-6526-4208">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-6526-4208">Vojin M. Simunović</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-serbian-translation" data-roles="resources,translation"><a href="https://forrt.org/glossary/">Glossary - Serbian Translation</a> <span class="contribution-roles">Resources, Translation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Leher Singh</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Barbara Sinicic</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="adopting-principled-education" data-roles="supervision,writing-review-and-editing"><a href="https://forrt.org/adopting/">Adopting Principled Education</a> <span class="contribution-roles">Supervision, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0005-7597-0292">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0005-7597-0292">Valerio Siniscalco</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="just-os" data-roles="data-curation,methodology,software,validation,visualization"><a href="https://www.just-os.org/">JUST-OS</a> <span class="contribution-roles">Data curation, Methodology, Software, Validation, Visualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0001-9295-2089">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0001-9295-2089">Kudakwashe Siziva</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-lighthouse" data-roles="software"><a href="https://www.lighthouse.forrt.org/">FORRT Lighthouse</a> <span class="contribution-roles">Software</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation,investigation,methodology,resources,software"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation, Investigation, Methodology, Resources, Software</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0007-5836-6135">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0007-5836-6135">Tornike Skhirtladze</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="flora-explorer" data-roles="software,validation,visualization"><span class="contribution-project">FLoRA Explorer</span> <span class="contribution-roles">Software, Validation, Visualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-0301-1368">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-0301-1368">Magda Skubera</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-feedback" data-roles="project-co-lead"><a href="https://forrt.org/educators-corner/018-accessible-feedback-in-research/">Team Feedback</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-mapping-open-science-organizations" data-roles="project-co-lead"><a href="https://forrt.org/mapping-os/">Team Mapping Open Science Organizations</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="adopting-principled-education" data-roles="data-curation,resources,writing-review-and-editing"><a href="https://forrt.org/adopting/">Adopting Principled Education</a> <span class="contribution-roles">Data curation, Resources, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+5 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="international-initiatives-to-enhance-awareness-and-uptake-of-open-research-in-psychology" data-roles="data-curation,formal-analysis,investigation,methodology,resources,software,validation,visualization,writing-original-draft,writing-review-and-editing"><a href="https://doi.org/10.1098/rsos.241726">International Initiatives to Enhance Awareness and Uptake of Open Research in Psychology</a> <span class="contribution-roles">Data curation, Formal analysis, Investigation, Methodology, Resources, Software, Validation, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="landscape" data-roles="data-curation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation</span></li>
    <li class="contribution" data-projects="mapping-open-science-communities" data-roles="data-curation,formal-analysis,investigation,validation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/mapping-os/">Mapping Open Science Communities</a> <span class="contribution-roles">Data curation, Formal analysis, Investigation, Validation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-curations" data-roles="resources"><a href="https://forrt.org/resources/">Team Curations</a> <span class="contribution-roles">Resources</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0003-0512-0792">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-0512-0792">Aleksandrina Skvortsova</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-summaries" data-roles="project-co-lead"><a href="https://forrt.org/summaries/">Team Summaries</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="project-manager,data-curation,investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Project manager, Data curation, Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="project-manager,data-curation,investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Project manager, Data curation, Investigation</span></li>
    <li class="contribution" data-projects="summaries" data-roles="methodology,project-administration,resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Methodology, Project administration, Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-2522-8717">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-2522-8717">Hannah R. Slack</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5059-6576">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5059-6576">Martina Sladekova</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-original-draft"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – original draft</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4511-9008">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4511-9008">Iris Smal</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-games-for-open-science" data-roles="project-lead"><a href="https://forrt.org/games/">Team Games for Open Science</a> <span class="contribution-roles">Project lead</span></li>
    <li class="contribution" data-projects="forrt-booklet" data-roles="conceptualization,project-administration,resources,visualization,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/booklet/">FORRT Booklet</a> <span class="contribution-roles">Conceptualization, Project administration, Resources, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Sofie Smal</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-booklet" data-roles="writing-original-draft"><a href="https://forrt.org/booklet/">FORRT Booklet</a> <span class="contribution-roles">Writing – original draft</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0001-9534-6439">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0001-9534-6439">Roksana Sobolak</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-feedback" data-roles="project-co-lead"><a href="https://forrt.org/educators-corner/018-accessible-feedback-in-research/">Team Feedback</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="adopting-principled-education" data-roles="data-curation,project-administration,resources,writing-review-and-editing"><a href="https://forrt.org/adopting/">Adopting Principled Education</a> <span class="contribution-roles">Data curation, Project administration, Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+2 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
    <li class="contribution" data-projects="team-curations" data-roles="resources"><a href="https://forrt.org/resources/">Team Curations</a> <span class="contribution-roles">Resources</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Christian N. Sodano</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-9866-0239">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-9866-0239">Jeroen Sondervan</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-advisory-board" data-roles="conceptualization"><a href="http://replicationresearch.org">Replication Research Journal - Advisory Board</a> <span class="contribution-roles">Conceptualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0003-5524-511X">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0003-5524-511X">Marc Sparhuber</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5011-0780">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5011-0780">Matthias F. Sperl</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation,resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation, Resources</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Manuel Spitschan</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="german-teaching-network-grant" data-roles="funding-acquisition"><span class="contribution-project">German Teaching Network Grant</span> <span class="contribution-roles">Funding acquisition</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-4925-7291">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-4925-7291">Lisa Spitzer</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="landscape" data-roles="data-curation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-9712-9123">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-9712-9123">Federica Stablum</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="adopting-principled-education" data-roles="writing-review-and-editing"><a href="https://forrt.org/adopting/">Adopting Principled Education</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="oscars-grant-application" data-roles="resources,writing-original-draft,writing-review-and-editing"><span class="contribution-project">OSCARS Grant Application</span> <span class="contribution-roles">Resources, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Vanessa Stan-Ugbene</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-credit" data-roles="resources"><a href="https://forrt.org/contributors/">Team Credit</a> <span class="contribution-roles">Resources</span></li>
    <li class="contribution" data-projects="team-outreach" data-roles="conceptualization,resources,visualization"><span class="contribution-project">Team Outreach</span> <span class="contribution-roles">Conceptualization, Resources, Visualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-7938-4681">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-7938-4681">Lukasz Stasielowicz</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0001-7707-1486">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0001-7707-1486">Fernando Steeb</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-summaries" data-roles="project-manager"><a href="https://forrt.org/summaries/">Team Summaries</a> <span class="contribution-roles">Project manager</span></li>
    <li class="contribution" data-projects="summaries" data-roles="writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5049-9354">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5049-9354">Crystal N. Steltenpohl</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="adopting-principled-education" data-roles="conceptualization,data-curation,resources,writing-review-and-editing"><a href="https://forrt.org/adopting/">Adopting Principled Education</a> <span class="contribution-roles">Conceptualization, Data curation, Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-self-assessment" data-roles="conceptualization,investigation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">FORRT Self Assessment</span> <span class="contribution-roles">Conceptualization, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+2 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-s-curated-resources" data-roles="conceptualization,funding-acquisition,project-administration,resources"><a href="https://forrt.org/resources/">FORRT's Curated Resources</a> <span class="contribution-roles">Conceptualization, Funding acquisition, Project administration, Resources</span></li>
    <li class="contribution" data-projects="replication-research-journal-advisory-board" data-roles="conceptualization"><a href="http://replicationresearch.org">Replication Research Journal - Advisory Board</a> <span class="contribution-roles">Conceptualization</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0003-2375-1360">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-2375-1360">Jeffrey R. Stevens</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-9795-4104">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-9795-4104">Andrew J. Stewart</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-2152-0091">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-2152-0091">Suzanne L. Stewart</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,writing-original-draft"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Writing – original draft</span></li>
    <li class="contribution" data-projects="landscape" data-roles="data-curation,investigation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation, Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-3238-4331">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-3238-4331">Maria Stogianni</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0004-8710-2727">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0004-8710-2727">Bennet L. Strahmann</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="rep-wikipedia" data-roles="conceptualization,investigation,methodology,validation,visualization"><span class="contribution-project">Rep Wikipedia</span> <span class="contribution-roles">Conceptualization, Investigation, Methodology, Validation, Visualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5950-0139">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5950-0139">Julia Strand</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-s-manifesto" data-roles="supervision"><a href="https://osf.io/bnh7p_v1">FORRT's Manifesto</a> <span class="contribution-roles">Supervision</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-0978-9496">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-0978-9496">Justin Sulik</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="conceptualization,methodology,software,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Conceptualization, Methodology, Software, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-germany-verein" data-roles="writing-review-and-editing"><a href="https://forrt.org/about/charity/">FORRT Germany Verein</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-8709-6417">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8709-6417">Aswathi Surendran</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,translation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Translation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5967-2109">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5967-2109">Scott D. Swain</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4759-3555">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4759-3555">Moin Syed</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="replication-research-journal-advisory-board" data-roles="conceptualization"><a href="http://replicationresearch.org">Replication Research Journal - Advisory Board</a> <span class="contribution-roles">Conceptualization</span></li>
    <li class="contribution" data-projects="replication-research-journal-external-member" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - External Member</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Barnabas Szaszi</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-8854-2546">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8854-2546">Raul Szekely</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-t">
<h2 class="contributor-letter-heading">T</h2>
<ul class="contributor-rows">

<li class="contributor-group">
  <h3 class="contributor-name">Catherine Talbot</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-lesson-plans" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/lesson-plans/">FORRT Lesson Plans</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5551-7507">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5551-7507">Alvin W. Tan</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-6843-7116">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6843-7116">Jenny Terry</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1664-6186">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1664-6186">Momchil Terziev</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-bulgarian-translation" data-roles="resources,validation,translation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/bulgarian/">Glossary - Bulgarian Translation</a> <span class="contribution-roles">Resources, Validation, Translation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-8173-5911">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-8173-5911">Ayanna K. Thomas</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="equity-in-open-scholarship" data-roles="conceptualization,data-curation,investigation,methodology,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Equity in Open Scholarship</span> <span class="contribution-roles">Conceptualization, Data curation, Investigation, Methodology, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-4783-792X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-4783-792X">Isaac T. Thornton</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="landscape" data-roles="data-curation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5315-2847">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5315-2847">J. Lukas Thürmer</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1826-2274">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1826-2274">Joeri K. Tijdink</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0006-1346-6741">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0006-1346-6741">Marina Tiulpakova</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources,translation,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources, Translation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-2697-9635">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-2697-9635">Ana Todorovic</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2518-6759">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2518-6759">Aleksandra Tołopiło</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Johanna Tomczak</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0004-9131-8053">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0004-9131-8053">Rohan Tondlekar</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="flora-extractor" data-roles="software,validation,visualization"><span class="contribution-project">FLoRA Extractor</span> <span class="contribution-roles">Software, Validation, Visualization</span></li>
    <li class="contribution" data-projects="flora-zotero-plugin" data-roles="software,validation,visualization"><a href="https://forrt.org/flora-zotero/">FLoRA Zotero plugin</a> <span class="contribution-roles">Software, Validation, Visualization</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="software"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Software</span></li>
    <li class="contribution" data-projects="just-os" data-roles="software,validation,visualization"><a href="https://www.just-os.org/">JUST-OS</a> <span class="contribution-roles">Software, Validation, Visualization</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Natasha Tonge</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-lesson-plans" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/lesson-plans/">FORRT Lesson Plans</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3761-392X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3761-392X">Marta K. Topor</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-8420-1245">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-8420-1245">Dilhan Toredi</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources,translation,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources, Translation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-9001-4323">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-9001-4323">Isis Trajano</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="flora-zotero-plugin" data-roles="validation"><a href="https://forrt.org/flora-zotero/">FLoRA Zotero plugin</a> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0007-9232-9450">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0007-9232-9450">Vladislava Trashlieva</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary-bulgarian-translation" data-roles="resources,validation,translation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/bulgarian/">Glossary - Bulgarian Translation</a> <span class="contribution-roles">Resources, Validation, Translation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-8486-453X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8486-453X">Kari Trost</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Burak Tunca</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-9602-5015">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-9602-5015">Samantha L. Tyler</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0008-6418-7106">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0008-6418-7106">Zuzanna Tymczenko</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="rep-wikipedia" data-roles="data-curation,validation"><span class="contribution-project">Rep Wikipedia</span> <span class="contribution-roles">Data curation, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1463-9396">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1463-9396">Loukia Tzavella</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-lesson-plans" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/lesson-plans/">FORRT Lesson Plans</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-u">
<h2 class="contributor-letter-heading">U</h2>
<ul class="contributor-rows">

<li class="contributor-group" id="0009-0008-3851-3879">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0008-3851-3879">Ondřej Uldrijan</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Jens Unkenholz</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-external-member" data-roles="funding-acquisition,software"><a href="http://replicationresearch.org">Replication Research Journal - External Member</a> <span class="contribution-roles">Funding acquisition, Software</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5063-4747">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5063-4747">Karolina Urbanska</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4915-1785">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4915-1785">Heather Urry</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3223-4816">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3223-4816">David Urschler</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="german-teaching-network-grant" data-roles="conceptualization,funding-acquisition,writing-original-draft"><span class="contribution-project">German Teaching Network Grant</span> <span class="contribution-roles">Conceptualization, Funding acquisition, Writing – original draft</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-8698-9213">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8698-9213">Mete Sefa Uysal</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="educators-corner" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-v">
<h2 class="contributor-letter-heading">V</h2>
<ul class="contributor-rows">

<li class="contributor-group" id="0000-0002-5727-8359">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5727-8359">Bita Vahdani</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1954-2219">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1954-2219">David C. Vaidis</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="flora-zotero-plugin" data-roles="validation"><a href="https://forrt.org/flora-zotero/">FLoRA Zotero plugin</a> <span class="contribution-roles">Validation</span></li>
    <li class="contribution" data-projects="replication-research-journal-external-member" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - External Member</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-7382-6079">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-7382-6079">Beatrice Valentini</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0005-7864-0651">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0005-7864-0651">Guillermo Valenzuela-Catarí</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="rep-wikipedia" data-roles="data-curation,validation"><span class="contribution-project">Rep Wikipedia</span> <span class="contribution-roles">Data curation, Validation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-4443-7100">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-4443-7100">Bruna Valério Gomes</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-portuguese-translation" data-roles="resources,translation"><span class="contribution-project">Glossary - Portuguese Translation</span> <span class="contribution-roles">Resources, Translation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-8429-7697">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-8429-7697">Micah L. Vandegrift</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-0712-3746">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-0712-3746">Olmo R. van den Akker</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Michiel van der Ree</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-s-curated-resources" data-roles="resources"><a href="https://forrt.org/resources/">FORRT's Curated Resources</a> <span class="contribution-roles">Resources</span></li>
    <li class="contribution" data-projects="just-os" data-roles="conceptualization,funding-acquisition,investigation,methodology,resources,writing-review-and-editing"><a href="https://www.just-os.org/">JUST-OS</a> <span class="contribution-roles">Conceptualization, Funding acquisition, Investigation, Methodology, Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-0476-772X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-0476-772X">Jojanneke van der Toorn</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0000-1007-6517">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0000-1007-6517">Madelief van der Velden</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-s-curated-resources" data-roles="resources"><a href="https://forrt.org/resources/">FORRT's Curated Resources</a> <span class="contribution-roles">Resources</span></li>
    <li class="contribution" data-projects="just-os" data-roles="data-curation,resources"><a href="https://www.just-os.org/">JUST-OS</a> <span class="contribution-roles">Data curation, Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-7805-184X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-7805-184X">Norbert Vanek</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,translation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Translation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5855-3885">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5855-3885">Wolf Vanpaemel</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="international-coordination-action-research-foundation-flanders-grant" data-roles="writing-review-and-editing"><span class="contribution-project">International Coordination Action Research Foundation - Flanders grant</span> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-5030-4091">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5030-4091">Don van Ravenzwaaij</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="guide-to-carrying-out-replication-studies" data-roles="writing-review-and-editing"><a href="https://lukasroeseler.github.io/replicationresearch_mockup/">Guide to Carrying out Replication Studies</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-0737-9802">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-0737-9802">Tugce Varol</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="landscape" data-roles="data-curation,investigation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation, Investigation</span></li>
    <li class="contribution" data-projects="team-outreach" data-roles="conceptualization,resources,visualization"><span class="contribution-project">Team Outreach</span> <span class="contribution-roles">Conceptualization, Resources, Visualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-1944-8828">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1944-8828">Martin R. Vasilev</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="adopting-principled-education" data-roles="data-curation,resources,writing-review-and-editing"><a href="https://forrt.org/adopting/">Adopting Principled Education</a> <span class="contribution-roles">Data curation, Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-lesson-plans" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/lesson-plans/">FORRT Lesson Plans</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-self-assessment" data-roles="writing-original-draft,writing-review-and-editing"><span class="contribution-project">FORRT Self Assessment</span> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-s-manifesto" data-roles="visualization"><a href="https://osf.io/bnh7p_v1">FORRT's Manifesto</a> <span class="contribution-roles">Visualization</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+4 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="getting-started-with-forrt" data-roles="writing-review-and-editing"><a href="https://docs.google.com/document/d/17ECRs6J8spO3CU6siheGL8weQ-TzdyAUpXIiIE8cUeI/edit?tab=t.0#heading=h.9uywlkccaw1">Getting Started with FORRT</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0009-0005-6609-5924">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0005-6609-5924">Panos Vasilikos</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="adopting-principled-education" data-roles="data-curation,resources,writing-review-and-editing"><a href="https://forrt.org/adopting/">Adopting Principled Education</a> <span class="contribution-roles">Data curation, Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="data-curation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Data curation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-credit" data-roles="resources"><a href="https://forrt.org/contributors/">Team Credit</a> <span class="contribution-roles">Resources</span></li>
    <li class="contribution" data-projects="team-curations" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/resources/">Team Curations</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2399-7400">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2399-7400">Leigh Ann Vaughn</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation,resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation, Resources</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0000-8879-2839">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0000-8879-2839">Keegan G. Vaz</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="flora-notify-preprint-alerts" data-roles="software"><span class="contribution-project">FLoRA - Notify preprint alerts</span> <span class="contribution-roles">Software</span></li>
    <li class="contribution" data-projects="flora-explorer" data-roles="software,visualization"><span class="contribution-project">FLoRA Explorer</span> <span class="contribution-roles">Software, Visualization</span></li>
    <li class="contribution" data-projects="forrt-open-research-extension-chromium" data-roles="project-administration,software,supervision,visualization"><a href="https://chromewebstore.google.com/detail/forrt-ore-%E2%80%94-open-research/ffncppfcjjciahcjbpefhokklfcagodc?utm_source=item-share-cb">FORRT Open Research Extension (Chromium)</a> <span class="contribution-roles">Project administration, Software, Supervision, Visualization</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="software"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Software</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2076-5348">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2076-5348">Myrthe Vel Tromp</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-lesson-plans" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/lesson-plans/">FORRT Lesson Plans</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-6778-6744">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6778-6744">Steven Verheyen</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,translation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Translation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation,resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation, Resources</span></li>
    <li class="contribution" data-projects="forrtifying-open-science-in-the-netherlands-grant" data-roles="conceptualization,project-administration,resources,writing-original-draft"><span class="contribution-project">FORRTifying Open Science in The Netherlands: Grant</span> <span class="contribution-roles">Conceptualization, Project administration, Resources, Writing – original draft</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+6 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="international-coordination-action-research-foundation-flanders-grant" data-roles="conceptualization,project-administration,resources,writing-original-draft"><span class="contribution-project">International Coordination Action Research Foundation - Flanders grant</span> <span class="contribution-roles">Conceptualization, Project administration, Resources, Writing – original draft</span></li>
    <li class="contribution" data-projects="replication-research-journal-editorial-team" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - Editorial Team</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-credit" data-roles="conceptualization,project-administration,resources,supervision"><a href="https://forrt.org/contributors/">Team Credit</a> <span class="contribution-roles">Conceptualization, Project administration, Resources, Supervision</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0002-2516-9975">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2516-9975">Felipe Vilanova</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Gerald H. Vineyard</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3855-2778">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3855-2778">Ingmar Visser</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="replication-research-journal-editorial-team" data-roles="writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - Editorial Team</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Samaneh V.M Masuleh</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,translation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Translation, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-9717-5568">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-9717-5568">Susanne Vogel</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources,translation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources, Translation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="glossary-german-translation" data-roles="project-administration,resources,validation,translation"><a href="https://forrt.org/glossary/german/">Glossary - German Translation</a> <span class="contribution-roles">Project administration, Resources, Validation, Translation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5616-2680">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5616-2680">Obrad Vučkovac</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-w">
<h2 class="contributor-letter-heading">W</h2>
<ul class="contributor-rows">

<li class="contributor-group" id="0000-0002-5105-2084">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-5105-2084">Jordan Wagge</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-ambassador" data-roles="project-lead"><span class="contribution-project">Team Ambassador</span> <span class="contribution-roles">Project lead</span></li>
    <li class="contribution" data-projects="team-curations" data-roles="project-lead"><a href="https://forrt.org/resources/">Team Curations</a> <span class="contribution-roles">Project lead</span></li>
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-self-assessment" data-roles="conceptualization,investigation,project-administration,software,writing-original-draft,writing-review-and-editing"><span class="contribution-project">FORRT Self Assessment</span> <span class="contribution-roles">Conceptualization, Investigation, Project administration, Software, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+1 more project</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="guide-to-carrying-out-replication-studies" data-roles="writing-review-and-editing"><a href="https://lukasroeseler.github.io/replicationresearch_mockup/">Guide to Carrying out Replication Studies</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0002-9369-6953">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-9369-6953">Daniel Walker</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-2121-5177">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-2121-5177">Lukas Wallrich</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt" data-roles="community-manager"><span class="contribution-project">FORRT</span> <span class="contribution-roles">Community manager</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="project-co-lead"><a href="https://forrt.org/replication-hub/#:~:text=FORRT%20Replication%20Database%20%28FReD%29">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="forrt-robustness-lighthouse" data-roles="project-co-lead"><span class="contribution-project">FORRT Robustness Lighthouse</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-credit" data-roles="project-manager"><a href="https://forrt.org/contributors/">Team Credit</a> <span class="contribution-roles">Project manager</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="conceptualization,data-curation,funding-acquisition,investigation,methodology,project-administration,software,supervision,validation,visualization,writing-review-and-editing"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Conceptualization, Data curation, Funding acquisition, Investigation, Methodology, Project administration, Software, Supervision, Validation, Visualization, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-robustness-lighthouse" data-roles="conceptualization"><span class="contribution-project">FORRT Robustness Lighthouse</span> <span class="contribution-roles">Conceptualization</span></li>
    <li class="contribution" data-projects="team-credit" data-roles="conceptualization,data-curation,resources,visualization"><a href="https://forrt.org/contributors/">Team Credit</a> <span class="contribution-roles">Conceptualization, Data curation, Resources, Visualization</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+22 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-replication-hub" data-roles="project-co-lead"><a href="https://forrt.org/replication-hub/">Team Replication Hub</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-website" data-roles="project-co-lead"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="flora-notify-preprint-alerts" data-roles="conceptualization,funding-acquisition,software,writing-original-draft"><span class="contribution-project">FLoRA - Notify preprint alerts</span> <span class="contribution-roles">Conceptualization, Funding acquisition, Software, Writing – original draft</span></li>
    <li class="contribution" data-projects="flora-explorer" data-roles="conceptualization,funding-acquisition,project-administration,software,supervision"><span class="contribution-project">FLoRA Explorer</span> <span class="contribution-roles">Conceptualization, Funding acquisition, Project administration, Software, Supervision</span></li>
    <li class="contribution" data-projects="flora-extractor" data-roles="conceptualization"><span class="contribution-project">FLoRA Extractor</span> <span class="contribution-roles">Conceptualization</span></li>
    <li class="contribution" data-projects="flora-zotero-plugin" data-roles="conceptualization,software"><a href="https://forrt.org/flora-zotero/">FLoRA Zotero plugin</a> <span class="contribution-roles">Conceptualization, Software</span></li>
    <li class="contribution" data-projects="forrt-germany-verein" data-roles="conceptualization,funding-acquisition,project-administration,writing-original-draft"><a href="https://forrt.org/about/charity/">FORRT Germany Verein</a> <span class="contribution-roles">Conceptualization, Funding acquisition, Project administration, Writing – original draft</span></li>
    <li class="contribution" data-projects="forrt-lighthouse" data-roles="conceptualization"><a href="https://www.lighthouse.forrt.org/">FORRT Lighthouse</a> <span class="contribution-roles">Conceptualization</span></li>
    <li class="contribution" data-projects="forrt-open-research-extension-chromium" data-roles="conceptualization"><a href="https://chromewebstore.google.com/detail/forrt-ore-%E2%80%94-open-research/ffncppfcjjciahcjbpefhokklfcagodc?utm_source=item-share-cb">FORRT Open Research Extension (Chromium)</a> <span class="contribution-roles">Conceptualization</span></li>
    <li class="contribution" data-projects="fred-r-package" data-roles="conceptualization,software"><a href="https://forrt.org/fred/">FReD R package</a> <span class="contribution-roles">Conceptualization, Software</span></li>
    <li class="contribution" data-projects="german-teaching-network-grant" data-roles="resources,software"><span class="contribution-project">German Teaching Network Grant</span> <span class="contribution-roles">Resources, Software</span></li>
    <li class="contribution" data-projects="getting-started-with-forrt" data-roles="writing-review-and-editing"><a href="https://docs.google.com/document/d/17ECRs6J8spO3CU6siheGL8weQ-TzdyAUpXIiIE8cUeI/edit?tab=t.0#heading=h.9uywlkccaw1">Getting Started with FORRT</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="guide-to-carrying-out-replication-studies" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><a href="https://lukasroeseler.github.io/replicationresearch_mockup/">Guide to Carrying out Replication Studies</a> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="nwo-trackrep-grant" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><span class="contribution-project">NWO TRACKREP Grant</span> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="oscars-grant-application" data-roles="conceptualization,resources,writing-original-draft,writing-review-and-editing"><span class="contribution-project">OSCARS Grant Application</span> <span class="contribution-roles">Conceptualization, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="pubpeer-repnote" data-roles="conceptualization,validation,writing-review-and-editing"><span class="contribution-project">Pubpeer RepNote</span> <span class="contribution-roles">Conceptualization, Validation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="rep-wikipedia" data-roles="conceptualization,data-curation,software,validation"><span class="contribution-project">Rep Wikipedia</span> <span class="contribution-roles">Conceptualization, Data curation, Software, Validation</span></li>
    <li class="contribution" data-projects="replication-research-journal-editorial-team" data-roles="conceptualization,data-curation,resources,supervision,validation,writing-original-draft,writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - Editorial Team</a> <span class="contribution-roles">Conceptualization, Data curation, Resources, Supervision, Validation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reprocrowd" data-roles="conceptualization,project-administration,resources,software,supervision,visualization"><span class="contribution-project">ReproCrowd</span> <span class="contribution-roles">Conceptualization, Project administration, Resources, Software, Supervision, Visualization</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="project-manager,conceptualization,data-curation,funding-acquisition,investigation,project-administration,software"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Project manager, Conceptualization, Data curation, Funding acquisition, Investigation, Project administration, Software</span></li>
    <li class="contribution" data-projects="team-einstein-2023" data-roles="conceptualization,investigation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Team Einstein 2023</span> <span class="contribution-roles">Conceptualization, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-einstein-2025" data-roles="resources,writing-review-and-editing"><span class="contribution-project">Team Einstein 2025</span> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-website" data-roles="conceptualization,data-curation,project-administration,resources,software,supervision"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Conceptualization, Data curation, Project administration, Resources, Software, Supervision</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0002-6043-7349">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-6043-7349">Max F. Wan</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-research-book" data-roles="project-co-lead"><span class="contribution-project">Open Research Book</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="open-research-book" data-roles="resources,supervision,visualization,writing-review-and-editing"><a href="https://forrt.org/open-research-course/">Open Research Book</a> <span class="contribution-roles">Resources, Supervision, Visualization, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-website" data-roles="resources"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0004-4974-9191">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0004-4974-9191">Xinyu Wang</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-chinese-translation" data-roles="resources,translation"><a href="https://forrt.org/glossary/chinese/">Glossary - Chinese Translation</a> <span class="contribution-roles">Resources, Translation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-3444-000X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-3444-000X">Yin Wang</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-0916-2308">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-0916-2308">Zixi Wang</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-chinese-translation" data-roles="resources,translation"><a href="https://forrt.org/glossary/chinese/">Glossary - Chinese Translation</a> <span class="contribution-roles">Resources, Translation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3206-8002">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3206-8002">Kayleigh L. Warrington</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-neurodiversity" data-roles="project-co-lead"><a href="https://forrt.org/neurodiversity/">Team Neurodiversity</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="autism-and-open-science" data-roles="writing-review-and-editing"><span class="contribution-project">Autism &amp; Open Science</span> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="participatory-research-primer-bps" data-roles="writing-review-and-editing"><a href="https://doi.org/10.53841/bpscog.2023.1.8.23">Participatory Research Primer (BPS)</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Lucia Weber</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Matilda L. Wechsler</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Validation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Arnon Weinberg</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-9911-526X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-9911-526X">Josefina Weinerova</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-mapping-open-science-organizations" data-roles="project-co-lead"><a href="https://forrt.org/mapping-os/">Team Mapping Open Science Organizations</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="flora-notify-preprint-alerts" data-roles="writing-review-and-editing"><span class="contribution-project">FLoRA - Notify preprint alerts</span> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="flora-zotero-plugin" data-roles="validation"><a href="https://forrt.org/flora-zotero/">FLoRA Zotero plugin</a> <span class="contribution-roles">Validation</span></li>
    <li class="contribution" data-projects="forrt-open-research-extension-chromium" data-roles="validation"><a href="https://chromewebstore.google.com/detail/forrt-ore-%E2%80%94-open-research/ffncppfcjjciahcjbpefhokklfcagodc?utm_source=item-share-cb">FORRT Open Research Extension (Chromium)</a> <span class="contribution-roles">Validation</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+6 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="software,validation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Software, Validation</span></li>
    <li class="contribution" data-projects="mapping-open-science-communities" data-roles="investigation,project-administration,supervision,validation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/mapping-os/">Mapping Open Science Communities</a> <span class="contribution-roles">Investigation, Project administration, Supervision, Validation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="pubpeer-repnote" data-roles="conceptualization,data-curation,validation,writing-review-and-editing"><span class="contribution-project">Pubpeer RepNote</span> <span class="contribution-roles">Conceptualization, Data curation, Validation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="rep-wikidata" data-roles="conceptualization,investigation,methodology,software,validation"><span class="contribution-project">Rep Wikidata</span> <span class="contribution-roles">Conceptualization, Investigation, Methodology, Software, Validation</span></li>
    <li class="contribution" data-projects="rep-wikipedia" data-roles="conceptualization,investigation,methodology,project-administration,validation"><span class="contribution-project">Rep Wikipedia</span> <span class="contribution-roles">Conceptualization, Investigation, Methodology, Project administration, Validation</span></li>
    <li class="contribution" data-projects="reprocrowd" data-roles="conceptualization,methodology"><span class="contribution-project">ReproCrowd</span> <span class="contribution-roles">Conceptualization, Methodology</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0002-8342-2756">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8342-2756">Markus Weinmann</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Yanna Weisberg</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-cohesion" data-roles="project-co-lead"><span class="contribution-project">Team Cohesion</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Xiujuan Wen</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-chinese-translation" data-roles="methodology,resources,software,validation,translation"><a href="https://forrt.org/glossary/chinese/">Glossary - Chinese Translation</a> <span class="contribution-roles">Methodology, Resources, Software, Validation, Translation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-0107-6651">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-0107-6651">Samuel J. Westwood</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="bmc-pedagogical-communities" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://doi.org/10.1186/s13104-022-05944-1">BMC Pedagogical Communities</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3844-3117">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3844-3117">Brendan Williams</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="landscape" data-roles="data-curation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-0637-7151">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-0637-7151">Emily A. Williams</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2785-7560">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2785-7560">Lisa M. Willoughby</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="guide-to-carrying-out-replication-studies" data-roles="writing-review-and-editing"><a href="https://lukasroeseler.github.io/replicationresearch_mockup/">Guide to Carrying out Replication Studies</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-8100-7508">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8100-7508">Emma Wilson</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="landscape" data-roles="data-curation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation</span></li>
    <li class="contribution" data-projects="neurodivergent-authors-database" data-roles="formal-analysis"><a href="https://docs.google.com/spreadsheets/d/1OnfQB1OqC00OflwTuRPBhG5NfX-_oLxxoTM_F_J5t5c/edit?gid=699666261#gid=699666261">Neurodivergent Authors Database</a> <span class="contribution-roles">Formal analysis</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-8734-9026">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-8734-9026">Sophia Wingen</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="software"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Software</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-1559-859X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-1559-859X">Tobias Wingen</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-8675-4388">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-8675-4388">Julia Wolska</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,translation,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Translation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="landscape" data-roles="project-manager,methodology"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Project manager, Methodology</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+3 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="pedagogies" data-roles="conceptualization,investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/pedagogies/">Pedagogies</a> <span class="contribution-roles">Conceptualization, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="team-outreach" data-roles="conceptualization,investigation,visualization"><span class="contribution-project">Team Outreach</span> <span class="contribution-roles">Conceptualization, Investigation, Visualization</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0002-8337-5822">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-8337-5822">Amanda M. Woodward</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-summaries" data-roles="project-manager"><a href="https://forrt.org/summaries/">Team Summaries</a> <span class="contribution-roles">Project manager</span></li>
    <li class="contribution" data-projects="pedagogies" data-roles="conceptualization,investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/pedagogies/">Pedagogies</a> <span class="contribution-roles">Conceptualization, Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="summaries" data-roles="writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Eliza A. Woodward</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-x">
<h2 class="contributor-letter-heading">X</h2>
<ul class="contributor-rows">

<li class="contributor-group" id="0000-0002-9824-9247">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-9824-9247">Qinyu Xiao</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0001-2274-7506">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0001-2274-7506">Yu Xu</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-chinese-translation" data-roles="resources,translation"><a href="https://forrt.org/glossary/chinese/">Glossary - Chinese Translation</a> <span class="contribution-roles">Resources, Translation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-9911-5518">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-9911-5518">Zhiqi Xu</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-open-science-in-developing-countries" data-roles="project-co-lead"><a href="https://forrt.org/mapping-os/">Team Open Science in Developing Countries</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="data-curation,investigation,project-administration,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Data curation, Investigation, Project administration, Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-y">
<h2 class="contributor-letter-heading">Y</h2>
<ul class="contributor-rows">

<li class="contributor-group">
  <h3 class="contributor-name">Sujeet Yadav</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources,translation,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources, Translation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-1431-568X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-1431-568X">Yuki Yamada</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-9337-0243">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-9337-0243">Jinbiao Yang</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-chinese-translation" data-roles="methodology,resources,software,supervision,translation"><a href="https://forrt.org/glossary/chinese/">Glossary - Chinese Translation</a> <span class="contribution-roles">Methodology, Resources, Software, Supervision, Translation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-9089-6020">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-9089-6020">Yu-Fang Yang</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="team-summaries" data-roles="project-co-lead"><a href="https://forrt.org/summaries/">Team Summaries</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="summaries" data-roles="methodology,project-administration,resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Methodology, Project administration, Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-2705-1724">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-2705-1724">Yo Yehudi</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="resources"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Resources</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0006-3739-7795">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0006-3739-7795">Mariem Younssi</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="data-curation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Data curation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Dhanush Y P</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="just-os" data-roles="methodology,software,validation,visualization"><a href="https://www.just-os.org/">JUST-OS</a> <span class="contribution-roles">Methodology, Software, Validation, Visualization</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0002-2054-4748">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-2054-4748">Shijun Yu</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

</ul>
</section>

<section class="contributor-letter" id="contributors-z">
<h2 class="contributor-letter-heading">Z</h2>
<ul class="contributor-rows">

<li class="contributor-group">
  <h3 class="contributor-name">Rashid A. Zafir</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-3569-931X">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-3569-931X">Mirela Zaneva</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="formal-analysis,resources,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Formal analysis, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="autism-and-open-science" data-roles="writing-review-and-editing"><span class="contribution-project">Autism &amp; Open Science</span> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation,resources"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation, Resources</span></li>
    <li class="contribution" data-projects="glossary" data-roles="writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Writing – original draft, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+7 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="impact-on-students" data-roles="investigation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Investigation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="landscape" data-roles="data-curation,investigation"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Data curation, Investigation</span></li>
    <li class="contribution" data-projects="neurodiversity-annotated-reading-list" data-roles="conceptualization,data-curation,formal-analysis,investigation,methodology,project-administration,supervision,validation,writing-original-draft,writing-review-and-editing"><a href="https://elifesciences.org/articles/102467">Neurodiversity Annotated Reading List</a> <span class="contribution-roles">Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Project administration, Supervision, Validation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="participatory-research-primer-bps" data-roles="writing-review-and-editing"><a href="https://doi.org/10.53841/bpscog.2023.1.8.23">Participatory Research Primer (BPS)</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
  </details>
</li>

<li class="contributor-group" id="0000-0002-9527-1406">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0002-9527-1406">Iris Žeželj</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-serbian-translation" data-roles="resources,translation"><a href="https://forrt.org/glossary/">Glossary - Serbian Translation</a> <span class="contribution-roles">Resources, Translation</span></li>
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="investigation,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Investigation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-5784-2733">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-5784-2733">David Zimmermann</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="investigation"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Investigation</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="investigation"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Investigation</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0003-2266-4855">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0003-2266-4855">Alyssa H. Zisk</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="neurodiversity-annotated-reading-list" data-roles="formal-analysis,investigation,methodology,project-administration,supervision,validation,writing-review-and-editing"><a href="https://elifesciences.org/articles/102467">Neurodiversity Annotated Reading List</a> <span class="contribution-roles">Formal analysis, Investigation, Methodology, Project administration, Supervision, Validation, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0009-0007-0456-5112">
  <h3 class="contributor-name"><a href="https://orcid.org/0009-0007-0456-5112">Md. Burhan U. Zubair</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="glossary-bengali-translation" data-roles="resources,translation"><span class="contribution-project">Glossary - Bengali Translation</span> <span class="contribution-roles">Resources, Translation</span></li>
  </ul>
</li>

<li class="contributor-group">
  <h3 class="contributor-name">Raul Zurita-Milla</h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="summaries" data-roles="resources,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Resources, Writing – review &amp; editing</span></li>
  </ul>
</li>

<li class="contributor-group" id="0000-0001-9000-8513">
  <h3 class="contributor-name"><a href="https://orcid.org/0000-0001-9000-8513">Flavio Azevedo</a></h3>
  <ul class="contributions-list">
    <li class="contribution" data-projects="forrt" data-roles="director"><span class="contribution-project">FORRT</span> <span class="contribution-roles">Director</span></li>
    <li class="contribution" data-projects="forrt-robustness-lighthouse" data-roles="project-co-lead"><span class="contribution-project">FORRT Robustness Lighthouse</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="open-research-book" data-roles="project-co-lead"><span class="contribution-project">Open Research Book</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="parliament-inquiry" data-roles="project-lead"><span class="contribution-project">Parliament inquiry</span> <span class="contribution-roles">Project lead</span></li>
    <li class="contribution" data-projects="forrt-robustness-lighthouse" data-roles="conceptualization"><span class="contribution-project">FORRT Robustness Lighthouse</span> <span class="contribution-roles">Conceptualization</span></li>
    <li class="contribution" data-projects="open-research-book" data-roles="project-administration,writing-review-and-editing"><a href="https://forrt.org/open-research-course/">Open Research Book</a> <span class="contribution-roles">Project administration, Writing – review &amp; editing</span></li>
  </ul>
  <details class="contributions-more">
  <summary>+74 more projects</summary>
  <ul class="contributions-list">
    <li class="contribution" data-projects="promoting-open-science-teaching-a-positive-inclusive-and-participatory-program-for-educators-post-edu" data-roles="project-co-lead"><span class="contribution-project">Promoting Open Science Teaching: A Positive, Inclusive and Participatory Program for
Educators (POST-Edu)</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-bmc-research-note" data-roles="project-lead"><span class="contribution-project">Team BMC research note</span> <span class="contribution-roles">Project lead</span></li>
    <li class="contribution" data-projects="team-citation-politics" data-roles="project-co-lead"><span class="contribution-project">Team Citation Politics</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-clusters" data-roles="project-lead"><a href="https://forrt.org/clusters/">Team Clusters</a> <span class="contribution-roles">Project lead</span></li>
    <li class="contribution" data-projects="team-cohesion" data-roles="project-co-lead"><span class="contribution-project">Team Cohesion</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-database" data-roles="project-co-lead"><a href="https://forrt.org/resources/">Team Database</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-feedback" data-roles="project-co-lead"><a href="https://forrt.org/educators-corner/018-accessible-feedback-in-research/">Team Feedback</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-glossary-phase-1" data-roles="project-co-lead"><a href="https://forrt.org/glossary/">Team Glossary | Phase 1</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-ideas" data-roles="project-co-lead"><span class="contribution-project">Team Ideas</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-impact-on-students" data-roles="project-co-lead"><a href="https://forrt.org/impact/">Team Impact on Students</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-lesson-plans-phase-1" data-roles="project-co-lead"><a href="https://forrt.org/lesson-plans/">Team Lesson Plans  | Phase 1</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-lesson-plans-phase-2" data-roles="project-lead"><a href="https://forrt.org/lesson-plans/">Team Lesson Plans  | Phase 2</a> <span class="contribution-roles">Project lead</span></li>
    <li class="contribution" data-projects="team-manuscript-manifesto" data-roles="project-lead"><span class="contribution-project">Team Manuscript/Manifesto</span> <span class="contribution-roles">Project lead</span></li>
    <li class="contribution" data-projects="team-mapping-open-science-organizations" data-roles="project-co-lead"><a href="https://forrt.org/mapping-os/">Team Mapping Open Science Organizations</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-neurodiversity" data-roles="project-co-lead"><a href="https://forrt.org/neurodiversity/">Team Neurodiversity</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-open-science-in-developing-countries" data-roles="project-co-lead"><a href="https://forrt.org/mapping-os/">Team Open Science in Developing Countries</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-replication-crisis-paper" data-roles="project-co-lead"><a href="https://forrt.org/positive-changes-replication-crisis">Team Replication Crisis Paper</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-reversals-and-replication" data-roles="project-lead"><a href="https://forrt.org/reversals/">Team Reversals and Replication</a> <span class="contribution-roles">Project lead</span></li>
    <li class="contribution" data-projects="team-website" data-roles="project-co-lead"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-wheel-of-privilege" data-roles="project-co-lead"><a href="https://forrt.org/awop">Team Wheel of Privilege</a> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="team-youth" data-roles="project-co-lead"><span class="contribution-project">Team Youth</span> <span class="contribution-roles">Project co-lead</span></li>
    <li class="contribution" data-projects="tracking-and-mainstreaming-replications-across-the-social-behavioral-and-cognitive-sciences" data-roles="project-lead"><span class="contribution-project">Tracking and Mainstreaming Replications across the Social, Behavioral and Cognitive Sciences</span> <span class="contribution-roles">Project lead</span></li>
    <li class="contribution" data-projects="aps-observer" data-roles="conceptualization,project-administration,supervision,writing-original-draft,writing-review-and-editing"><a href="https://www.psychologicalscience.org/observer/gs-navigating-academia-as-neurodivergent-researchers">APS Observer</a> <span class="contribution-roles">Conceptualization, Project administration, Supervision, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="academic-wheel-of-privilege" data-roles="conceptualization,methodology,software,supervision,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/awop/">Academic Wheel of Privilege</a> <span class="contribution-roles">Conceptualization, Methodology, Software, Supervision, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="accessible-feedback-in-academia" data-roles="conceptualization,funding-acquisition,supervision,writing-review-and-editing"><span class="contribution-project">Accessible Feedback in Academia</span> <span class="contribution-roles">Conceptualization, Funding acquisition, Supervision, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="adopting-principled-education" data-roles="conceptualization,data-curation,project-administration,resources,supervision,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/adopting/">Adopting Principled Education</a> <span class="contribution-roles">Conceptualization, Data curation, Project administration, Resources, Supervision, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="autism-and-open-science" data-roles="writing-review-and-editing"><span class="contribution-project">Autism &amp; Open Science</span> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="bmc-pedagogical-communities" data-roles="conceptualization,project-administration,writing-original-draft,writing-review-and-editing"><a href="https://doi.org/10.1186/s13104-022-05944-1">BMC Pedagogical Communities</a> <span class="contribution-roles">Conceptualization, Project administration, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="ceres-manuscript" data-roles="writing-review-and-editing"><a href="https://osf.io/preprints/edarxiv/s73xb">CERES Manuscript</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="educators-corner" data-roles="writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="educators-corner" data-roles="conceptualization,project-administration,supervision,validation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/educators-corner/">Educators' Corner</a> <span class="contribution-roles">Conceptualization, Project administration, Supervision, Validation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="equity-in-open-scholarship" data-roles="conceptualization,data-curation,investigation,methodology,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Equity in Open Scholarship</span> <span class="contribution-roles">Conceptualization, Data curation, Investigation, Methodology, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="flora-notify-preprint-alerts" data-roles="conceptualization,funding-acquisition"><span class="contribution-project">FLoRA - Notify preprint alerts</span> <span class="contribution-roles">Conceptualization, Funding acquisition</span></li>
    <li class="contribution" data-projects="flora-extractor" data-roles="conceptualization"><span class="contribution-project">FLoRA Extractor</span> <span class="contribution-roles">Conceptualization</span></li>
    <li class="contribution" data-projects="forrt-booklet" data-roles="conceptualization,visualization,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/booklet/">FORRT Booklet</a> <span class="contribution-roles">Conceptualization, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-germany-verein" data-roles="conceptualization,funding-acquisition,project-administration,supervision,writing-review-and-editing"><a href="https://forrt.org/about/charity/">FORRT Germany Verein</a> <span class="contribution-roles">Conceptualization, Funding acquisition, Project administration, Supervision, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-lesson-plans" data-roles="conceptualization,data-curation,investigation,project-administration,resources,supervision,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/lesson-plans/">FORRT Lesson Plans</a> <span class="contribution-roles">Conceptualization, Data curation, Investigation, Project administration, Resources, Supervision, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-lighthouse" data-roles="conceptualization"><a href="https://www.lighthouse.forrt.org/">FORRT Lighthouse</a> <span class="contribution-roles">Conceptualization</span></li>
    <li class="contribution" data-projects="forrt-open-research-extension-chromium" data-roles="conceptualization"><a href="https://chromewebstore.google.com/detail/forrt-ore-%E2%80%94-open-research/ffncppfcjjciahcjbpefhokklfcagodc?utm_source=item-share-cb">FORRT Open Research Extension (Chromium)</a> <span class="contribution-roles">Conceptualization</span></li>
    <li class="contribution" data-projects="forrt-replication-databases-fred-and-flora" data-roles="conceptualization,formal-analysis,funding-acquisition,methodology,project-administration,software,visualization,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/flora">FORRT Replication Databases (FReD and FLoRA)</a> <span class="contribution-roles">Conceptualization, Formal analysis, Funding acquisition, Methodology, Project administration, Software, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-self-assessment" data-roles="conceptualization,investigation,project-administration,software,supervision,writing-original-draft,writing-review-and-editing"><span class="contribution-project">FORRT Self Assessment</span> <span class="contribution-roles">Conceptualization, Investigation, Project administration, Software, Supervision, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-s-clusters" data-roles="conceptualization,data-curation,funding-acquisition,investigation,project-administration,resources,supervision,visualization,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/clusters/">FORRT's Clusters</a> <span class="contribution-roles">Conceptualization, Data curation, Funding acquisition, Investigation, Project administration, Resources, Supervision, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="forrt-s-curated-resources" data-roles="conceptualization,funding-acquisition"><a href="https://forrt.org/resources/">FORRT's Curated Resources</a> <span class="contribution-roles">Conceptualization, Funding acquisition</span></li>
    <li class="contribution" data-projects="forrt-s-manifesto" data-roles="conceptualization,supervision,visualization"><a href="https://osf.io/bnh7p_v1">FORRT's Manifesto</a> <span class="contribution-roles">Conceptualization, Supervision, Visualization</span></li>
    <li class="contribution" data-projects="fred-r-package" data-roles="conceptualization"><a href="https://forrt.org/fred/">FReD R package</a> <span class="contribution-roles">Conceptualization</span></li>
    <li class="contribution" data-projects="german-teaching-network-grant" data-roles="conceptualization,funding-acquisition,project-administration,resources,software,supervision,writing-original-draft"><span class="contribution-project">German Teaching Network Grant</span> <span class="contribution-roles">Conceptualization, Funding acquisition, Project administration, Resources, Software, Supervision, Writing – original draft</span></li>
    <li class="contribution" data-projects="getting-started-with-forrt" data-roles="conceptualization,writing-original-draft"><a href="https://docs.google.com/document/d/17ECRs6J8spO3CU6siheGL8weQ-TzdyAUpXIiIE8cUeI/edit?tab=t.0#heading=h.9uywlkccaw1">Getting Started with FORRT</a> <span class="contribution-roles">Conceptualization, Writing – original draft</span></li>
    <li class="contribution" data-projects="glossary" data-roles="conceptualization,data-curation,formal-analysis,investigation,methodology,project-administration,software,validation,visualization,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/glossary/">Glossary</a> <span class="contribution-roles">Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Project administration, Software, Validation, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="guide-to-carrying-out-replication-studies" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><a href="https://lukasroeseler.github.io/replicationresearch_mockup/">Guide to Carrying out Replication Studies</a> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="ioi-grant" data-roles="conceptualization,funding-acquisition,investigation,project-administration,supervision,writing-review-and-editing"><span class="contribution-project">IOI Grant</span> <span class="contribution-roles">Conceptualization, Funding acquisition, Investigation, Project administration, Supervision, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="impact-on-students" data-roles="conceptualization,formal-analysis,investigation,methodology,project-administration,resources,supervision,validation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/impact/">Impact on students</a> <span class="contribution-roles">Conceptualization, Formal analysis, Investigation, Methodology, Project administration, Resources, Supervision, Validation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="international-initiatives-to-enhance-awareness-and-uptake-of-open-research-in-psychology" data-roles="conceptualization,formal-analysis,writing-review-and-editing"><a href="https://doi.org/10.1098/rsos.241726">International Initiatives to Enhance Awareness and Uptake of Open Research in Psychology</a> <span class="contribution-roles">Conceptualization, Formal analysis, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="just-os" data-roles="data-curation,funding-acquisition,investigation,methodology,resources,software,writing-original-draft,writing-review-and-editing"><a href="https://www.just-os.org/">JUST-OS</a> <span class="contribution-roles">Data curation, Funding acquisition, Investigation, Methodology, Resources, Software, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="landscape" data-roles="conceptualization,methodology"><span class="contribution-project">Landscape</span> <span class="contribution-roles">Conceptualization, Methodology</span></li>
    <li class="contribution" data-projects="mapping-open-science-communities" data-roles="investigation,project-administration,supervision,validation,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/mapping-os/">Mapping Open Science Communities</a> <span class="contribution-roles">Investigation, Project administration, Supervision, Validation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="nwo-post-edu-grant" data-roles="conceptualization,writing-review-and-editing"><span class="contribution-project">NWO POST-EDU Grant</span> <span class="contribution-roles">Conceptualization, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="nwo-trackrep-grant" data-roles="conceptualization,writing-original-draft,writing-review-and-editing"><span class="contribution-project">NWO TRACKREP Grant</span> <span class="contribution-roles">Conceptualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="neurodivergent-authors-database" data-roles="conceptualization,funding-acquisition"><a href="https://docs.google.com/spreadsheets/d/1OnfQB1OqC00OflwTuRPBhG5NfX-_oLxxoTM_F_J5t5c/edit?gid=699666261#gid=699666261">Neurodivergent Authors Database</a> <span class="contribution-roles">Conceptualization, Funding acquisition</span></li>
    <li class="contribution" data-projects="neurodiversity-annotated-reading-list" data-roles="project-administration,supervision,writing-review-and-editing"><a href="https://elifesciences.org/articles/102467">Neurodiversity Annotated Reading List</a> <span class="contribution-roles">Project administration, Supervision, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="oscars-grant-application" data-roles="conceptualization,investigation,project-administration,resources,supervision,writing-original-draft,writing-review-and-editing"><span class="contribution-project">OSCARS Grant Application</span> <span class="contribution-roles">Conceptualization, Investigation, Project administration, Resources, Supervision, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="open-educational-resources-chapter" data-roles="conceptualization,project-administration,supervision,writing-original-draft,writing-review-and-editing"><a href="https://doi.org/10.35542/osf.io/sn693_v2">Open Educational Resources Chapter</a> <span class="contribution-roles">Conceptualization, Project administration, Supervision, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="open-science-in-developing-countries" data-roles="funding-acquisition,investigation,project-administration,supervision,visualization,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/os-developing-world/">Open Science in Developing Countries</a> <span class="contribution-roles">Funding acquisition, Investigation, Project administration, Supervision, Visualization, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="paper-positive-changes-from-the-replication-crisis" data-roles="methodology,project-administration,supervision,visualization,writing-review-and-editing"><a href="https://forrt.org/positive-changes-replication-crisis/">Paper: "Positive Changes from the Replication Crisis"</a> <span class="contribution-roles">Methodology, Project administration, Supervision, Visualization, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="participatory-research-primer-bps" data-roles="writing-review-and-editing"><a href="https://doi.org/10.53841/bpscog.2023.1.8.23">Participatory Research Primer (BPS)</a> <span class="contribution-roles">Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="pedagogies" data-roles="conceptualization,data-curation,investigation,supervision,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/pedagogies/">Pedagogies</a> <span class="contribution-roles">Conceptualization, Data curation, Investigation, Supervision, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="pubpeer-repnote" data-roles="conceptualization"><span class="contribution-project">Pubpeer RepNote</span> <span class="contribution-roles">Conceptualization</span></li>
    <li class="contribution" data-projects="replication-research-journal-editorial-team" data-roles="data-curation,resources,supervision,validation,writing-original-draft,writing-review-and-editing"><a href="http://replicationresearch.org">Replication Research Journal - Editorial Team</a> <span class="contribution-roles">Data curation, Resources, Supervision, Validation, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="reversals-and-replications" data-roles="conceptualization,data-curation,funding-acquisition,investigation,project-administration,writing-original-draft,writing-review-and-editing,project-coordinator"><a href="https://forrt.org/reversals/">Reversals &amp; Replications</a> <span class="contribution-roles">Conceptualization, Data curation, Funding acquisition, Investigation, Project administration, Writing – original draft, Writing – review &amp; editing, Project Coordinator</span></li>
    <li class="contribution" data-projects="summaries" data-roles="conceptualization,investigation,project-administration,resources,supervision,writing-review-and-editing"><a href="https://forrt.org/summaries/">Summaries</a> <span class="contribution-roles">Conceptualization, Investigation, Project administration, Resources, Supervision, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-cohesion" data-roles="conceptualization,resources,supervision,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Team Cohesion</span> <span class="contribution-roles">Conceptualization, Resources, Supervision, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-credit" data-roles="conceptualization,formal-analysis,project-administration,resources,supervision,visualization"><a href="https://forrt.org/contributors/">Team Credit</a> <span class="contribution-roles">Conceptualization, Formal analysis, Project administration, Resources, Supervision, Visualization</span></li>
    <li class="contribution" data-projects="team-curations" data-roles="conceptualization,project-administration,resources,supervision,writing-original-draft,writing-review-and-editing"><a href="https://forrt.org/resources/">Team Curations</a> <span class="contribution-roles">Conceptualization, Project administration, Resources, Supervision, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-einstein-2022" data-roles="conceptualization,investigation,project-administration,supervision,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Team Einstein 2022</span> <span class="contribution-roles">Conceptualization, Investigation, Project administration, Supervision, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-einstein-2023" data-roles="conceptualization,investigation,project-administration,supervision,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Team Einstein 2023</span> <span class="contribution-roles">Conceptualization, Investigation, Project administration, Supervision, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-einstein-2025" data-roles="conceptualization,funding-acquisition,resources,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Team Einstein 2025</span> <span class="contribution-roles">Conceptualization, Funding acquisition, Resources, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-ideas" data-roles="conceptualization,project-administration,supervision,writing-original-draft,writing-review-and-editing"><span class="contribution-project">Team Ideas</span> <span class="contribution-roles">Conceptualization, Project administration, Supervision, Writing – original draft, Writing – review &amp; editing</span></li>
    <li class="contribution" data-projects="team-website" data-roles="resources"><a href="https://forrt.org/">Team Website</a> <span class="contribution-roles">Resources</span></li>
    <li class="contribution" data-projects="unesco-un-application" data-roles="conceptualization,funding-acquisition,investigation,project-administration,writing-original-draft"><span class="contribution-project">UNESCO/UN Application</span> <span class="contribution-roles">Conceptualization, Funding acquisition, Investigation, Project administration, Writing – original draft</span></li>
  </ul>
  </details>
</li>

</ul>
</section>
</div>
<script>
// Value-labels for filtering menus 
window.filterData = {
  "projects": [
    {
      "value": "academic-wheel-of-privilege",
      "label": "Academic Wheel of Privilege"
    },
    {
      "value": "accessible-feedback-in-academia",
      "label": "Accessible Feedback in Academia"
    },
    {
      "value": "adopting-principled-education",
      "label": "Adopting Principled Education"
    },
    {
      "value": "aps-observer",
      "label": "APS Observer"
    },
    {
      "value": "autism-and-open-science",
      "label": "Autism & Open Science"
    },
    {
      "value": "bmc-pedagogical-communities",
      "label": "BMC Pedagogical Communities"
    },
    {
      "value": "ceres-manuscript",
      "label": "CERES Manuscript"
    },
    {
      "value": "educators-corner",
      "label": "Educators' Corner"
    },
    {
      "value": "equity-in-open-scholarship",
      "label": "Equity in Open Scholarship"
    },
    {
      "value": "flora-notify-preprint-alerts",
      "label": "FLoRA - Notify preprint alerts"
    },
    {
      "value": "flora-explorer",
      "label": "FLoRA Explorer"
    },
    {
      "value": "flora-extractor",
      "label": "FLoRA Extractor"
    },
    {
      "value": "flora-zotero-plugin",
      "label": "FLoRA Zotero plugin"
    },
    {
      "value": "forrt",
      "label": "FORRT"
    },
    {
      "value": "forrt-booklet",
      "label": "FORRT Booklet"
    },
    {
      "value": "forrt-germany-verein",
      "label": "FORRT Germany Verein"
    },
    {
      "value": "forrt-lesson-plans",
      "label": "FORRT Lesson Plans"
    },
    {
      "value": "forrt-lighthouse",
      "label": "FORRT Lighthouse"
    },
    {
      "value": "forrt-open-research-extension-chromium",
      "label": "FORRT Open Research Extension (Chromium)"
    },
    {
      "value": "forrt-replication-databases-fred-and-flora",
      "label": "FORRT Replication Databases (FReD and FLoRA)"
    },
    {
      "value": "forrt-robustness-lighthouse",
      "label": "FORRT Robustness Lighthouse"
    },
    {
      "value": "forrt-self-assessment",
      "label": "FORRT Self Assessment"
    },
    {
      "value": "forrt-s-clusters",
      "label": "FORRT's Clusters"
    },
    {
      "value": "forrt-s-curated-resources",
      "label": "FORRT's Curated Resources"
    },
    {
      "value": "forrt-s-manifesto",
      "label": "FORRT's Manifesto"
    },
    {
      "value": "forrtifying-open-science-in-the-netherlands-grant",
      "label": "FORRTifying Open Science in The Netherlands: Grant"
    },
    {
      "value": "fred-r-package",
      "label": "FReD R package"
    },
    {
      "value": "german-teaching-network-grant",
      "label": "German Teaching Network Grant"
    },
    {
      "value": "getting-started-with-forrt",
      "label": "Getting Started with FORRT"
    },
    {
      "value": "glossary",
      "label": "Glossary"
    },
    {
      "value": "glossary-arabic-translation",
      "label": "Glossary - Arabic Translation"
    },
    {
      "value": "glossary-bengali-translation",
      "label": "Glossary - Bengali Translation"
    },
    {
      "value": "glossary-bulgarian-translation",
      "label": "Glossary - Bulgarian Translation"
    },
    {
      "value": "glossary-chinese-translation",
      "label": "Glossary - Chinese Translation"
    },
    {
      "value": "glossary-german-translation",
      "label": "Glossary - German Translation"
    },
    {
      "value": "glossary-italian-translation",
      "label": "Glossary - Italian Translation"
    },
    {
      "value": "glossary-portuguese-translation",
      "label": "Glossary - Portuguese Translation"
    },
    {
      "value": "glossary-serbian-translation",
      "label": "Glossary - Serbian Translation"
    },
    {
      "value": "glossary-spanish-translation",
      "label": "Glossary - Spanish Translation"
    },
    {
      "value": "guide-to-carrying-out-replication-studies",
      "label": "Guide to Carrying out Replication Studies"
    },
    {
      "value": "impact-on-students",
      "label": "Impact on students"
    },
    {
      "value": "international-coordination-action-research-foundation-flanders-grant",
      "label": "International Coordination Action Research Foundation - Flanders grant"
    },
    {
      "value": "international-initiatives-to-enhance-awareness-and-uptake-of-open-research-in-psychology",
      "label": "International Initiatives to Enhance Awareness and Uptake of Open Research in Psychology"
    },
    {
      "value": "ioi-grant",
      "label": "IOI Grant"
    },
    {
      "value": "just-os",
      "label": "JUST-OS"
    },
    {
      "value": "landscape",
      "label": "Landscape"
    },
    {
      "value": "leo-waaijers-os-award",
      "label": "Leo Waaijers OS Award"
    },
    {
      "value": "mapping-open-science-communities",
      "label": "Mapping Open Science Communities"
    },
    {
      "value": "neurodivergent-authors-database",
      "label": "Neurodivergent Authors Database"
    },
    {
      "value": "neurodiversity-annotated-reading-list",
      "label": "Neurodiversity Annotated Reading List"
    },
    {
      "value": "nowhere-lab",
      "label": "Nowhere Lab"
    },
    {
      "value": "nwo-post-edu-grant",
      "label": "NWO POST-EDU Grant"
    },
    {
      "value": "nwo-trackrep-grant",
      "label": "NWO TRACKREP Grant"
    },
    {
      "value": "open-educational-resources-chapter",
      "label": "Open Educational Resources Chapter"
    },
    {
      "value": "open-research-book",
      "label": "Open Research Book"
    },
    {
      "value": "open-science-in-developing-countries",
      "label": "Open Science in Developing Countries"
    },
    {
      "value": "oscars-grant-application",
      "label": "OSCARS Grant Application"
    },
    {
      "value": "paper-positive-changes-from-the-replication-crisis",
      "label": "Paper: \"Positive Changes from the Replication Crisis\""
    },
    {
      "value": "parliament-inquiry",
      "label": "Parliament inquiry"
    },
    {
      "value": "participatory-research-primer-bps",
      "label": "Participatory Research Primer (BPS)"
    },
    {
      "value": "pedagogies",
      "label": "Pedagogies"
    },
    {
      "value": "promoting-open-science-teaching-a-positive-inclusive-and-participatory-program-for-educators-post-edu",
      "label": "Promoting Open Science Teaching: A Positive, Inclusive and Participatory Program for\r\nEducators (POST-Edu)"
    },
    {
      "value": "pubpeer-repnote",
      "label": "Pubpeer RepNote"
    },
    {
      "value": "rep-wikidata",
      "label": "Rep Wikidata"
    },
    {
      "value": "rep-wikipedia",
      "label": "Rep Wikipedia"
    },
    {
      "value": "replication-research-journal-advisory-board",
      "label": "Replication Research Journal - Advisory Board"
    },
    {
      "value": "replication-research-journal-editorial-team",
      "label": "Replication Research Journal - Editorial Team"
    },
    {
      "value": "replication-research-journal-external-member",
      "label": "Replication Research Journal - External Member"
    },
    {
      "value": "reprocrowd",
      "label": "ReproCrowd"
    },
    {
      "value": "reversals-and-replications",
      "label": "Reversals & Replications"
    },
    {
      "value": "summaries",
      "label": "Summaries"
    },
    {
      "value": "team-ambassador",
      "label": "Team Ambassador"
    },
    {
      "value": "team-bmc-research-note",
      "label": "Team BMC research note"
    },
    {
      "value": "team-citation-politics",
      "label": "Team Citation Politics"
    },
    {
      "value": "team-clusters",
      "label": "Team Clusters"
    },
    {
      "value": "team-cohesion",
      "label": "Team Cohesion"
    },
    {
      "value": "team-credit",
      "label": "Team Credit"
    },
    {
      "value": "team-curations",
      "label": "Team Curations"
    },
    {
      "value": "team-database",
      "label": "Team Database"
    },
    {
      "value": "team-einstein-2022",
      "label": "Team Einstein 2022"
    },
    {
      "value": "team-einstein-2023",
      "label": "Team Einstein 2023"
    },
    {
      "value": "team-einstein-2025",
      "label": "Team Einstein 2025"
    },
    {
      "value": "team-ethics",
      "label": "Team Ethics"
    },
    {
      "value": "team-feedback",
      "label": "Team Feedback"
    },
    {
      "value": "team-games-for-open-science",
      "label": "Team Games for Open Science"
    },
    {
      "value": "team-glossary-phase-1",
      "label": "Team Glossary | Phase 1"
    },
    {
      "value": "team-glossary-phase-2-expansion",
      "label": "Team Glossary | Phase 2 | Expansion"
    },
    {
      "value": "team-glossary-phase-2-translation",
      "label": "Team Glossary | Phase 2 | Translation"
    },
    {
      "value": "team-ideas",
      "label": "Team Ideas"
    },
    {
      "value": "team-impact-on-students",
      "label": "Team Impact on Students"
    },
    {
      "value": "team-just-os",
      "label": "Team JUST-OS"
    },
    {
      "value": "team-landscape",
      "label": "Team Landscape"
    },
    {
      "value": "team-lesson-plans-phase-1",
      "label": "Team Lesson Plans  | Phase 1"
    },
    {
      "value": "team-lesson-plans-phase-2",
      "label": "Team Lesson Plans  | Phase 2"
    },
    {
      "value": "team-manuscript-manifesto",
      "label": "Team Manuscript/Manifesto"
    },
    {
      "value": "team-mapping-open-science-organizations",
      "label": "Team Mapping Open Science Organizations"
    },
    {
      "value": "team-neurodiversity",
      "label": "Team Neurodiversity"
    },
    {
      "value": "team-open-science-in-developing-countries",
      "label": "Team Open Science in Developing Countries"
    },
    {
      "value": "team-opportunities",
      "label": "Team Opportunities"
    },
    {
      "value": "team-outreach",
      "label": "Team Outreach"
    },
    {
      "value": "team-pedagogies",
      "label": "Team Pedagogies"
    },
    {
      "value": "team-replication-crisis-paper",
      "label": "Team Replication Crisis Paper"
    },
    {
      "value": "team-replication-hub",
      "label": "Team Replication Hub"
    },
    {
      "value": "team-reversals-and-replication",
      "label": "Team Reversals and Replication"
    },
    {
      "value": "team-summaries",
      "label": "Team Summaries"
    },
    {
      "value": "team-website",
      "label": "Team Website"
    },
    {
      "value": "team-wheel-of-privilege",
      "label": "Team Wheel of Privilege"
    },
    {
      "value": "team-youth",
      "label": "Team Youth"
    },
    {
      "value": "tracking-and-mainstreaming-replications-across-the-social-behavioral-and-cognitive-sciences",
      "label": "Tracking and Mainstreaming Replications across the Social, Behavioral and Cognitive Sciences"
    },
    {
      "value": "unesco-un-application",
      "label": "UNESCO/UN Application"
    }
  ],
  "roles": [
    {
      "value": "community-manager",
      "label": "Community manager"
    },
    {
      "value": "conceptualization",
      "label": "Conceptualization"
    },
    {
      "value": "data-curation",
      "label": "Data curation"
    },
    {
      "value": "director",
      "label": "Director"
    },
    {
      "value": "formal-analysis",
      "label": "Formal analysis"
    },
    {
      "value": "funding-acquisition",
      "label": "Funding acquisition"
    },
    {
      "value": "investigation",
      "label": "Investigation"
    },
    {
      "value": "lead-website-maintainer",
      "label": "Lead Website Maintainer"
    },
    {
      "value": "methodology",
      "label": "Methodology"
    },
    {
      "value": "operations-coordinator",
      "label": "Operations Coordinator"
    },
    {
      "value": "project-administration",
      "label": "Project administration"
    },
    {
      "value": "project-co-lead",
      "label": "Project co-lead"
    },
    {
      "value": "project-coordinator",
      "label": "Project Coordinator"
    },
    {
      "value": "project-lead",
      "label": "Project lead"
    },
    {
      "value": "project-manager",
      "label": "Project manager"
    },
    {
      "value": "resources",
      "label": "Resources"
    },
    {
      "value": "software",
      "label": "Software"
    },
    {
      "value": "supervision",
      "label": "Supervision"
    },
    {
      "value": "translation",
      "label": "Translation"
    },
    {
      "value": "validation",
      "label": "Validation"
    },
    {
      "value": "visualization",
      "label": "Visualization"
    },
    {
      "value": "writing-original-draft",
      "label": "Writing \u2013 original draft"
    },
    {
      "value": "writing-review-and-editing",
      "label": "Writing \u2013 review & editing"
    }
  ]
};
</script>
<script src="../js/contributor-filter.js"></script>
