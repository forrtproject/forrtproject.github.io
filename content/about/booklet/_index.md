---
title: Inside FORRT
type: booklet
url: /booklet/
aliases: [/about/booklet/]
summary: An illustrated introduction to FORRT’s work in open research, education, social justice and community building.
cover_title: Integrating open science into education & research
organisation: Framework for Open and Reproducible Research Training
since: Since 2018
intro: We’re a community of volunteers who bring open research into the classroom. What happens when students put a textbook finding to the test?
pdf: /files/FORRT_Booklet(A5).pdf

# Edit the web edition here. Keep the ids stable for shared links.
# The four areas use the site's area-{id}-bricks.webp illustrations.
# Each section has Markdown text and optional links. Use "expand" instead
# of "title" for a longer passage readers can open within the chapter.
spreads:
  - id: education
    area: edu
    title: Education & Pedagogy
    preview: Lesson plans and games
    lead: Would you judge someone more harshly if you’d just read a series of hostile sentences?
    sections:
      - title: Before you turn the page
        text: |
          In a 1979 study, people unscrambled sentences and then read about a man named Donald. Everyone read the same account of his behaviour. Yet the people who had seen more hostile sentences judged Donald to be more aggressive.

          In Charlotte Pennington’s *Prediction Markets* lesson, the class learns that other researchers have repeated the experiment. The teacher holds back the result. In small groups, students predict what happened and explain their reasoning. Would it matter where the study took place, or how much time had passed?

          Teachers often develop activities like this for a single class. When they share the plan, complete with timings and discussion questions, other teachers can try it in their own classrooms.

          What’s your prediction? Turn the page to find out.
        links:
          - title: Prediction Markets (PDF)
            url: /lesson-plans/LessonPlans2.pdf
          - title: All lesson plans
            url: /lesson-plans/
      - expand: How else can you teach open research?
        text: |
          In one game in our Open Research Games Portal, players work with LEGO bricks. What would you need to record so that someone else could rebuild your model? The same question comes up when researchers try to repeat an experiment. The portal includes tips and accounts from people who have tried the games.

          A new vocabulary can be as daunting as a new method. Over 110 people have worked on FORRT’s glossary, explaining more than 250 terms in plain language and pointing readers to the sources.

          Our volunteers have also organised over 1,400 resources by topic. If you’re unsure where to start, JUST-OS, an AI chatbot we developed with researchers at the University of Groningen, draws on a curated collection to answer questions about open science.
        links:
          - title: Open Research Games Portal
            url: /open-research-games-portal/
          - title: Glossary
            url: /glossary/
          - title: Curated resources
            url: /resources/
          - title: Ask JUST-OS
            url: /just-os-chatbot/
    action: Suggest a resource, game or glossary edit
    url: /submit/

  - id: research
    area: res
    title: Metascience & Research
    preview: Replications and evidence
    lead: In 1979, researchers found that reading hostile sentences made people judge a stranger more harshly. Would the finding hold up?
    sections:
      - title: The same story in different labs
        text: |
          The 2018 replication project involved 7,373 people in total. In some labs, people who had seen more hostile sentences judged the man in the story, Donald, more harshly. In others, the difference went the other way. Across the labs, the average effect was close to zero.

          That changes the lesson. A teacher can put the two results side by side and ask the class how confident they now feel about the original claim.

          How would you find out whether someone had tested a paper on your own reading list? Paste the reference into FORRT’s FLoRA Annotator. For a closer look, the FORRT Replication Database (FReD) pairs individual findings with the results of attempts to replicate them.
        links:
          - title: Read the 2018 report
            url: https://doi.org/10.1177/2515245918777487
          - title: Check a reference
            url: /annotator/
      - expand: How do researchers check a finding?
        text: |
          To **reproduce** a result, researchers go back to the original data and repeat the analysis. To **replicate** it, they test the claim with new data. Trying the same study in another setting can help us understand how far the finding travels.

          FORRT’s Library of Reproduction and Replication Attempts (FLoRA) tracks both kinds of work across the sciences and humanities. FReD goes into more detail, recording statistics for individual findings, mainly in the social and behavioural sciences.
        links:
          - title: Browse FLoRA
            url: /replication-hub/flora/
          - title: Compare findings in FReD
            url: /explorer/
          - title: How FReD works
            url: /replication-hub/fred/
          - title: Replications and reversals
            url: /reversals/
      - expand: Where can a replication get published?
        text: |
          Researchers have often struggled to publish attempts to check earlier work. FORRT and the Münster Center for Open Science set up *Replication Research*, a journal where authors and readers pay no fees and peer review is open.

          Our handbook takes you through the decisions that come first, from choosing a study and planning the analysis to writing up the results.
        links:
          - title: Replication handbook
            url: https://forrt.org/replication-handbook/
          - title: Replication Research
            url: https://replicationresearch.org/
    action: Submit a replication or reproduction
    url: /submit/

  - id: justice
    area: jus
    title: Social Justice & DEIA
    preview: Authorship and citations
    lead: When two people’s work is hard to compare, whose name goes first on the paper?
    sections:
      - title: Who had time to do the work?
        text: |
          One of FORRT’s case studies asks what it can mean to be the first person in your family to enter academia. Paid work alongside your studies can leave less time to meet a supervisor. Fewer meetings can mean fewer chances to take on research.

          By the time a team decides the order of authors, those differences in opportunity can be hard to see. Yet the position of a name on a paper can shape a career.

          FORRT’s Team Neurodiversity developed the Academic Wheel of Privilege to help teams talk about this. Its questions invite co-authors to consider how access to money, networks and mentoring has shaped the work each person could do.
        links:
          - title: Academic Wheel of Privilege
            url: /awop/
          - title: Team Neurodiversity
            url: /neurodiversity/
      - expand: Whose work makes the reference list?
        text: |
          A paper that already attracts citations is easier to come across. Citing it again can make it even more visible. That matters when people use citation counts to judge the quality of someone’s work.

          The Citational Justice Toolkit asks researchers to consider whose work they might be overlooking. The process begins with the searches that shape a project and continues through writing, peer review and publication.
        links:
          - title: Citational Justice Toolkit
            url: /citation-politics/
      - expand: What does neurodiversity have to do with openness?
        text: |
          Making a lesson freely available is only part of making it accessible. Team Neurodiversity explores how people with different ways of thinking and learning can take part in higher education. The team creates inclusive teaching materials, maintains an annotated reading list and welcomes people who want to work on these questions, whether or not they are neurodivergent.
    figures:
      - title: Academic Wheel of Privilege
        figure: AWOP.webp
        page: /awop
        alt: Six sectors group 24 aspects of identity. The three rings show increasing privilege towards the centre.
      - title: Citational Justice Toolkit
        figure: wheel.webp
        page: /citation-politics
        alt: Practices for more equitable citation arranged around four stages of research, from planning to publication.
      - title: Neurodiversity and open scholarship
        figure: neurodiversity-wheel.webp
        alt: Neurotypes surrounded by aspects of identity such as age, gender, ethnicity and language, linked to universal design, social justice and open scholarship.
    action: Explore diversity, equity, inclusion and accessibility
    url: /dei/

  - id: community
    area: com
    title: Community & Sustainability
    preview: People and projects
    lead: How does an idea in a Slack conversation become a resource someone can use in a classroom?
    sections:
      - title: From an idea to a shared project
        text: |
          Anyone can propose an idea on FORRT’s Slack. Once the community approves a project, a lead opens a channel and invites others to join. That’s where volunteers arrange meetings, work through decisions and share drafts.

          When the work is ready, the team shares it on the FORRT website and social media. Some projects also grow into papers. Before a team sends a manuscript to a journal, the wider community gets a chance to review it.

          A list of authors tells you little about who did what. We use Tenzing to record each person’s work using the roles in the CRediT taxonomy. That gives early-career researchers a way to show exactly what they did on a project.
        links:
          - title: Meet the teams
            url: /about/teams/
          - title: See who did what
            url: /contributors/
      - expand: Who gets a say in how resources are shared?
        text: |
          The **FAIR** principles ask us to make resources findable, accessible, interoperable and reusable. A teacher can look for an activity by learning goal and see how to run it. Shared definitions help people in different fields understand each other, and translations make materials available to more readers.

          **CARE** stands for collective benefit, authority to control, responsibility and ethics. Who benefits from a project? Who decides what happens to the information people share? We want students, early-career researchers and scholars from the Global South to have a say in decisions about projects that affect them.
        links:
          - title: Explore the community map
            url: /community-map/
    action: Join FORRT on Slack or find a project
    url: /about/get-involved/

  - id: vision
    title: Our vision
    lead: What would change if checking a finding became as much a part of learning science as reading about it?
    sections:
      - title: A different way to teach a classic
        text: |
          In a single seminar, students can read a classic study, predict whether it will hold up and revise their judgement when they see the results.

          In 2018, FORRT volunteers set out to bring open and reproducible research into everyday teaching and mentoring. We want educators to get credit for the lessons they share, and students to learn how to judge a claim when the evidence is uncertain.

          We also study how well this works. Our review looked at what students learn, how they engage with science and whether their trust in research changes. Evidence on trust was mixed, with little to tell us how long any change lasts.
        links:
          - title: Read the review
            url: /impact/
          - title: About FORRT
            url: /about/us/
      - expand: What would a shared curriculum look like?
        text: |
          Our aim for the Curriculum Hub is to bring together the pieces a teacher needs for a class. Someone teaching replication could find background readings and definitions alongside a lesson plan, slides, a game and advice from teachers who have already tried the activity.

          Those experiences matter. When teachers and students tell us where an explanation fell short or how they adapted an exercise, the next person to teach it can draw on what they learned.
        links:
          - title: Explore the teaching clusters
            url: /clusters/
          - title: Meet our partners
            url: /about/partnerships/
      - expand: How can students run their own replication?
        text: |
          The Replication Hub brings together tools for each stage of a study. A team can look up earlier attempts, choose a finding to test and plan how to share the result. We want researchers to earn recognition for checking other people’s findings, just as they do for publishing their own.
        links:
          - title: Visit the Replication Hub
            url: /replication-hub/
    figures:
      - title: The stages of a replication
        figure: rep_hub_framework.webp
        page: /replication-hub
        alt: The Replication Hub joins tools for finding replications, conducting research and publishing replications.
    action: Get involved
    url: /about/get-involved/

  - id: credits
    title: Booklet credits
    cover: cover.webp
    lead: This web edition adapts the 2025 print version with new examples, updated links and a different layout.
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
    url: /submit/
---
