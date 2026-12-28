---
title: Inside FORRT
type: booklet
url: /booklet/
aliases: [/about/booklet/]
summary: An illustrated introduction to FORRT’s work in open research, education, social justice and community building.
cover_title: Integrating open science into education & research
organisation: Framework for Open and Reproducible Research Training
since: Since 2018
intro: Explore FORRT’s projects and resources, and find out how to join our community.
pdf: /files/FORRT_Booklet(A5).pdf

# The web edition adds spreads to the 2025 booklet. Keep ids stable for
# shared links. "contents" marks chapter openings on the index.
# "lead", optional Markdown "left" and "left_links" go on the illustrated page.
# The facing page holds the sections and links. Diagrams replace the illustration.
spreads:
  - id: about
    title: About FORRT
    contents: true
    lead: FORRT (Framework for Open and Reproducible Research Training) is an organization that advocates for research transparency, reproducibility, rigor, justice and ethics through pedagogical reform and meta-scientific research.
    left: |
      Established in 2018 as a grassroots, volunteer-based organization, FORRT now includes over 1,500 researchers from diverse fields in Social, Behavioral, and Life Sciences and the Humanities, including Psychology, Ecology, Medicine, Epidemiology, Computer Science, Philosophy, History, and many other disciplines.
    sections:
      - title: Our goals
        text: |
          - Promote incremental adoption of open science practices in higher education
          - Educate on epistemic uncertainty, plurality, humility, research integrity, and credibility
          - Reframe open science as inclusive scholarship
          - Advocate for greater recognition of educational contributions

          We provide pedagogical infrastructure and didactic resources designed to recognize and support the accessible and inclusive teaching and mentoring of open and reproducible research.

          FORRT raises awareness of the pedagogical implications of open and reproducible scholarship and its associated challenges, and advocates for the opening and formal recognition of teaching contributions to facilitate access, discovery, and learning for those who would otherwise be educationally disenfranchised.
    action: Learn more about FORRT
    url: /about/us/

  - id: education
    title: Education & Pedagogy
    area: edu
    contents: true
    preview: Resources, clusters and games
    lead: Open scholarship has transformed research practices, but new terminology can be overwhelming. Unfamiliar vocabulary creates barriers for newcomers and vague definitions confuse experienced researchers alike.
    sections:
      - title: FORRT’s Glossary
        text: |
          This crowdsourced initiative brings together over 110 contributors who have defined more than 250 terms using clear, jargon-free language and relevant references.

          The glossary clarifies terminology across disciplines, reduces barriers for newcomers to open scholarship, and facilitates efficient communication in teaching and mentoring.

          You can suggest new terms, improvements to definitions and translations.
        links:
          - title: Open the glossary
            url: /glossary/
    action: Suggest a glossary edit
    url: /submit/

  - id: resources
    title: Curated Resources
    area: edu
    lead: Looking for a classroom activity or planning a whole course? FORRT’s directory brings together over 1,400 open scholarship resources for teaching and learning.
    left: |
      You can filter by type of material, level and cluster. For example, choose “Syllabus” to see how other educators have put a course together.
    left_links:
      - title: Browse resources
        url: /resources/
      - title: Suggest a resource
        url: /submit/
    sections:
      - title: FORRT’s Clusters
        text: |
          FORRT groups open scholarship topics into 11 clusters. Each cluster breaks a broad topic into smaller questions you can explore with your students.

          For example, the Pre-analysis Planning cluster covers preregistration. What should researchers decide before they see the data? What can they do if they need to change their plan?

          Each cluster includes references for further reading. Look for the teaching materials alongside individual topics.
    action: Explore the clusters
    url: /clusters/

  - id: lessons
    title: FORRT’s Lesson Plans
    area: edu
    lead: FORRT’s lesson plans help address the challenge that pedagogical resources are regularly created but often not openly shared.
    left: |
      We have compiled evidence-based, high-quality resources using expertise from our community of researchers and teachers, making it easier to develop content without starting from scratch. Topics include Interpreting Effect Sizes, Generalizability Crisis, and Understanding the replication crisis with app activities.

      Each lesson plan and activity is sorted by theme, learning outcome, and delivery method, so educators can quickly find what works best for them.

      You can give feedback on the lesson plans or suggest your own ideas for the Table of Activities.
    left_links:
      - title: Find a lesson plan
        url: /lesson-plans/
    sections:
      - title: Open Research Games Portal
        text: |
          The Open Research Games Portal is a free, community-curated directory of games related to open scholarship. Whether you’re looking for serious games to teach reproducible research practices or lighthearted icebreakers about research culture, the Portal includes any game that helps disseminate knowledge, fosters engagement, or supports learning in open research.

          The Portal includes practical implementation notes and user testimonials, highlighting user experiences and different ways the games can be used in education.

          You can share your own game, suggest games you’ve discovered, or add information and reviews to existing entries.
        links:
          - title: Explore the games
            url: /open-research-games-portal/
    action: Suggest a game or lesson activity
    url: /submit/

  - id: just-os
    title: JUST-OS
    area: edu
    art: just-os-icon
    lead: Meet JUST-OS, the friendly AI jellyfish companion designed to guide you through the Open Science landscape.
    sections:
      - title: Judicious User-friendly Support Tool for Open Science
        text: |
          JUST-OS is an innovative AI-powered chatbot developed through collaboration between researchers at the University of Groningen and FORRT.

          This initiative addresses a widespread challenge by helping researchers, teachers, students, and others navigate the vast landscape of open science resources efficiently and confidently.

          When you ask a question about Open Science practices, tools, or principles, JUST-OS retrieves relevant information from its carefully curated knowledge database. Using advanced Large Language Models (LLMs), it formulates clear, personalized responses.
    action: Ask JUST-OS a question
    url: /just-os-chatbot/

  - id: research
    title: Metascience & Research
    area: res
    contents: true
    preview: Replications and the R2 journal
    lead: Replications are central to open scholarship, but keeping track of which findings hold up can be challenging as replication efforts grow.
    sections:
      - title: Replications
        text: |
          FORRT’s Replication Database (FReD) provides a central location where anyone can explore past replication efforts.

          The database makes replication data more accessible, promotes transparency, and encourages new replications by showing what’s already been tested and discovered.

          The FORRT Library of Reproduction and Replication Attempts (FLoRA) tracks attempts across the sciences and humanities. Simply input a reference into the FLoRA Annotator, and it shows you whether that work has been reproduced or replicated. This practical tool helps researchers and educators make informed choices about which work to cite and teach, avoiding the perpetuation of findings that haven’t held up under scrutiny.
        links:
          - title: Explore replications in FReD
            url: /explorer/
          - title: Try the FLoRA Annotator
            url: /annotator/
          - title: Browse FLoRA
            url: /replication-hub/flora/
          - title: About FReD
            url: /replication-hub/fred/
    action: Submit a replication or reproduction
    url: /submit/

  - id: handbook
    title: Handbook for Reproduction and Replication Studies
    area: res
    art: area-education-bricks
    lead: Repeatability is essential for building reliable scientific knowledge.
    sections:
      - title: From selecting a study to publishing your findings
        text: |
          Our handbook enables researchers to conduct high-quality reproductions and replications across social science disciplines.

          By repeatedly testing claims with the same or new data, limits of generalizability can be identified and researchers and practitioners can better decide whether to build on a previous finding.

          Our guide walks researchers through the entire process of conducting rigorous replications and reproductions, from selecting a target study to publishing your finding.

          Have a look at the Handbook yourself! You can give your feedback on the current version.
        links:
          - title: Give feedback
            url: /feedback/#form-feedback
    action: Read the handbook
    url: https://forrt.org/replication-handbook/

  - id: impact
    title: Impact of Open Science on Students
    area: res
    lead: The “credibility revolution” has transformed academic practices. However, these practices remain underintegrated into teaching and mentoring.
    left: |
      FORRT reviewed the evidence on teaching open and reproducible scholarship to students. The review examines scientific literacy, engagement with science and attitudes towards science. Evidence on students’ trust in science was mixed.

      If you want to know more or need help convincing colleagues to integrate more open scholarship in their teaching, have a look at the published manuscript!

      Additionally, if you know of more studies on this topic, reach out via Slack.
    sections:
      - title: Replication Research (R2) Journal
        text: |
          Replication Research (R2) is a free-to-read, free-to-publish, researcher-led, multidisciplinary, diamond open access journal. It was developed in collaboration with the Münster Center for Open Science (MüCOS) and is hosted by the University of Münster.

          We publish replication studies, reproductions, and interdisciplinary discussions.

          These types of work have been traditionally undervalued and difficult to publish, despite being crucial for science. We’re changing that by sharing rigorous replications, whether you’re reanalyzing existing data or testing claims with new data, through transparent peer review and at no cost to authors and readers.

          You can submit your own replication research to the journal or apply to become a member of the R2 Editorial Team.
        links:
          - title: Visit Replication Research
            url: https://replicationresearch.org/
    action: Read about the review
    url: /impact/

  - id: justice
    title: Social Justice & DEIA in Academia
    area: jus
    contents: true
    preview: Authorship and citations
    lead: Authorship order determines research impact and career advancement in academia, yet decisions about it often lack fairness and equity. By favoring privileged researchers, current systems of recognition reinforce existing authorship inequities.
    sections:
      - title: Academic Wheel of Privilege
        text: |
          To address this, Team Neurodiversity developed the Academic Wheel of Privilege (AWoP), an interactive app that assesses academic privilege through an intersectional framework that can help guide author order decisions, among other applications.

          By integrating accessibility, inclusivity, diversity, equity and social justice, AWoP helps the academic community build a research culture that values diverse backgrounds and experiences.

          Explore the AWoP toolkit yourself and let us know if you have ideas for improving the accessibility or any other aspect.
        links:
          - title: Give feedback
            url: /feedback/#form-feedback
          - title: Explore DEIA
            url: /dei/
    diagram: AWOP.webp
    page: /awop
    alt: Six sectors group 24 aspects of identity. The three rings show increasing privilege towards the centre.
    action: Open the Academic Wheel of Privilege
    url: /awop/

  - id: citation-politics
    title: Citation Politics
    area: jus
    lead: Higher citation counts supposedly indicate higher quality, but in reality, citation practices often function as a reproduction of existing power structures.
    sections:
      - title: Citational Justice Toolkit
        text: |
          Individuals can use the Citational Justice Toolkit to encourage a conscientious, and more just, citation practice.

          There are many ways to contribute to the Citational Justice Toolkit. Have a look at our website to see how you can help promote equity and justice in academia.
    diagram: wheel.webp
    page: /citation-politics
    alt: Practices for more equitable citation arranged around four stages of research, from planning to publication.
    action: Open the toolkit
    url: /citation-politics/toolkit/

  - id: neurodiversity
    title: Team Neurodiversity
    area: jus
    lead: ‘Their strengths and deficits do not deny them humanity but, rather, shape their humanity’ (Grinker, 2010, p.173).
    sections:
      - title: Open scholarship and neurodiversity
        text: |
          Team Neurodiversity explores how open scholarship can support the neurodiversity movement and strengthen the link between open practices and neurodiversity. Together, we’re looking at ways open scholarship and neurodiversity can work together to make higher education more inclusive and accessible for everyone.

          Team Neurodiversity does diverse work including creating inclusive curricular resources, producing discourse around the benefits of an inclusive academia, creating an annotated reading list on neurodiversity, and developing practical tools such as the Academic Wheel of Privilege app.

          Team Neurodiversity is always welcoming new members and there are many projects you can contribute to. You do not need to be neurodivergent to take part.
    diagram: neurodiversity-wheel.webp
    alt: Neurotypes surrounded by aspects of identity such as age, gender, ethnicity and language, linked to universal design, social justice and open scholarship.
    action: Meet Team Neurodiversity
    url: /neurodiversity/

  - id: community
    title: Community & Sustainability
    area: com
    contents: true
    preview: Credit, projects, FAIR and CARE
    lead: Within FORRT, we use Tenzing, an online app and R-package, to track and report the contributions of each team member using CRediT (Contributor Roles Taxonomy) in an efficient way, allowing us to document who did what on each project.
    left: |
      This ensures contributions are properly recognized and credited, which is especially important for early-career scholars and others who rely on FORRT for professional development, mentorship, and resources. Through responsible leadership and clear documentation, we maximize the impact of our collective efforts.
    sections:
      - title: Process for Projects
        text: |
          In the name of transparency, here’s how the process for FORRT projects works.

          Everyone can propose new ideas through our Slack. If an idea is approved, it gets assigned to a project leader and receives its own Slack channel.

          We share the project to reach more people, organize meetings, and work together to complete it.

          Finished projects are published on our website and social media.

          When relevant, community members collaborate to write and publish a paper that’s reviewed by the FORRT community before submitting it to a journal.
        links:
          - title: See FORRT’s contributors
            url: /contributors/
    action: Meet the teams
    url: /about/teams/

  - id: fair-care
    title: FAIR
    art: none
    area: com
    lead: FORRT applies the FAIR and CARE principles in its work, particularly within its efforts in Community & Sustainability and its broader mission for open scholarship.
    left: |
      **Findable**
      FORRT makes its resources findable through organized databases and online platforms.

      **Accessible**
      We emphasize accessibility in educational resources by co-developing multilingual resources, including lesson plans and a community-sourced glossary, and by offering an educational and learning toolkit.

      **Interoperable**
      FORRT’s collaborative approach and efforts to standardize terminology through its glossary facilitate compatibility across diverse fields and disciplines.

      **Reusable**
      Many of FORRT’s resources are organized by theme, learning goal, and delivery method to make them easy for educators to reuse. We also put systems in place to continuously update and tailor our resources to keep them relevant and reusable over time.
    sections:
      - title: CARE
        text: |
          **Collective Benefit**
          FORRT aims to build a just, inclusive, and sustainable ecosystem for open scholarship, centering the voices and needs of students, early-career researchers, educators, scholars from the Global South, and those from minoritized backgrounds.

          **Authority to Control**
          FORRT broadly implements participatory governance models, giving marginalized communities power over projects that concern them.

          **Responsibility**
          Our mission explicitly challenges the status quo of academic power and aims to redistribute power, credit, and access.

          **Ethics**
          FORRT’s work is grounded in principles of social justice, diversity, equity, inclusion, and accessibility (DEIA). We actively promote ethical data stewardship by integrating qualitative methods, epistemic diversity, and structural critiques into research, pedagogy, and policy.
    action: Explore the FAIR principles
    url: /glossary/english/fair_principles/

  - id: community-map
    title: FORRT Community
    area: com
    lead: FORRT is a welcoming, worldwide, volunteer-based community. We’re committed to fostering an open, inclusive environment where everyone, regardless of background, identity, or experience, can contribute to advancing open and reproducible research education. We value respectful collaboration, diverse perspectives, and mutual support.
    sections:
      - title: Community Map
        text: |
          The FORRT Community Map visualizes the global reach and diversity of the FORRT community. It reflects FORRT’s dedication to inclusivity and building a diverse network of scholars, educators, and researchers united in advancing open science principles worldwide.

          The majority of FORRT’s operations go through our Slack channel. We use Slack to keep everyone up-to-date, coordinate teams, and provide a platform for ongoing discussions on our projects.

          You can join the Slack channel and check out other ways to get involved with FORRT.
        links:
          - title: See the community map
            url: /community-map/
    action: Join FORRT on Slack or find a project
    url: /about/get-involved/

  - id: vision
    title: Our vision
    contents: true
    lead: FORRT’s mission is to create a comprehensive, open resource hub that empowers educators and learners to understand and implement Open Science principles through high-quality, community-curated materials.
    sections:
      - title: Curriculum Hub
        text: |
          Our vision centers on a Curriculum Hub organized by thematic clusters, offering foundational knowledge (readings, glossary entries, curated resources), teaching materials (lesson plans, slides, games, syllabi), and pedagogical support (exemplary teaching practices, activity descriptions, didactic guidance).

          What makes FORRT unique is our community-driven, iterative approach. We actively gather feedback, testimonials, and real-world experiences from educators and learners.

          A clear process enables community members and others to submit suggestions and materials and help refine resources continuously.

          You can help to realize this vision by sharing your expertise, feedback and resources to help build this dynamic and impactful learning hub.

          We warmly welcome you to be(come) part of this future.
        links:
          - title: Explore the teaching clusters
            url: /clusters/
    action: Submit a teaching resource
    url: /submit/

  - id: replication-hub
    title: Replication Hub
    lead: FORRT’s vision for the development of the Replication Hub is that of a one-stop resource for all things related to replications and reproductions.
    sections:
      - title: From planning to publishing
        text: |
          Organized around the stages of research, from identifying what to replicate to planning, publishing, and rewarding, the Hub will provide coordinated tools, templates, databases, and educational materials that make replication accessible and rewarding.

          What sets the Replication Hub apart is its ongoing dedication to openness and teamwork. By making replication a key part of research culture and evaluation, we aim to boost public trust and make sure that solid findings help move science forward.

          There are many exciting projects in the works for the Replication Hub. Join the Slack and check out the website to see what you can do.
        links:
          - title: Get involved
            url: /about/get-involved/
    diagram: rep_hub_framework.webp
    page: /replication-hub
    alt: The Replication Hub joins tools for finding replications, conducting research and publishing replications.
    action: Visit the Replication Hub
    url: /replication-hub/

  - id: partners
    title: Our partners
    contents: true
    art: none
    lead: Partners, collaborations and cooperations listed in the 2025 print edition.
    left: |
      - Society for the Improvement of Psychological Science (SIPS)
      - Center for Open Science (COS)
      - Liberate Science
      - The ReproducibiliTea
      - The UK Reproducibility Network (UKRN)
      - Access 2 Perspectives
      - Project TIER
      - The German Reproducibility Network (GRN)
      - The ReplicationWiki
      - PaPOR TRaIL
      - The Stanford Big Team Science (BiTS) Lab
      - The Collaborative Replications and Education Project (CREP)
      - The Nowhere Lab
      - Advancing Big-team Reproducible science through Increased Representation (ABRIR)
      - Quala Lab
      - Open Life Science (OLS)
      - The Berkeley Initiative for Transparency in the Social Sciences (BITSS)
    sections:
      - text: |
          - Metadocencia
          - The African Reproducibility Network (AREN)
          - The Collaborative Library
          - Incentivising Collaborative and Open Research (ICOR)
          - The Junior Researcher Programme (JRP)
          - Feminist Wonderlab Collective
          - The Open Science Learning GATE
          - The Brazilian Reproducibility Network (BrRN)
          - The LMU Open Science Center (OSC)
          - The Digital Research Academy
          - The Researchers of Statistics Education (RoSE)
          - The BordeauxTea
          - The Münster Center for Open Science (MüCOS)
          - Meta-Psychology
          - Psychological Science Accelerator
          - Utrecht University’s Department of Interdisciplinary Social Sciences
          - FORRT membership in the UNESCO Global Open Science Partnership
    action: See the current partnerships
    url: /about/partnerships/

  - id: publications
    title: Publications
    contents: true
    preview: Get involved
    art: area-community-bricks
    lead: What happens when students learn about open science? You can read FORRT’s review of the evidence alongside other work by our community.
    left: |
      Filter by research area or type of work to find articles, teaching materials, policy briefs, data and code.
    left_links:
      - title: Browse FORRT’s publications
        url: /publications/
    sections:
      - title: Get involved
        text: |
          Have you tried one of our lesson plans? Tell us what worked for your students and what you changed. You can also suggest a resource you use in your teaching.

          If you’d like to work with others, browse the projects looking for collaborators. Contact the person listed for a project that interests you. You’re also welcome to join the conversation on Slack.
        links:
          - title: Share feedback
            url: /feedback/#form-feedback
          - title: Suggest a resource
            url: /submit/
    action: Find a project or join Slack
    url: /about/get-involved/

  - id: credits
    title: Booklet credits
    contents: true
    cover: cover.webp
    lead: This web edition follows the 2025 print booklet. The editions differ in layout, links and project information.
    sections:
      - title: Created by
        text: "[Iris Smal on ORCID](https://orcid.org/0000-0003-4511-9008) (University of Amsterdam)"
      - title: Writing, editing and review
        text: "[Flavio Azevedo on ORCID](https://orcid.org/0000-0001-9000-8513) (Utrecht University)"
      - title: Writing
        text: Sofie Smal
      - title: Review
        text: |
          [Sarah Sauve on ORCID](https://orcid.org/0000-0003-1194-0113) (University of Lincoln)

          [Lukas Röseler on ORCID](https://orcid.org/0000-0002-6446-1901) (University of Münster)

          [John Shaw on ORCID](https://orcid.org/0000-0003-3190-6772) (Edge Hill University)

          [Sara Middleton on ORCID](https://orcid.org/0000-0001-5307-8029) (Utrecht University)
    action: Send feedback on the booklet
    url: /feedback/#form-feedback
---
