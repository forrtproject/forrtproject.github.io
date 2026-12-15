---
title: "Interpreting Effect Sizes and Confidence Intervals"
heading_title: "Interpreting effect sizes and confidence intervals"
subtitle: "SIPS Hackathon: Developing resources to support teaching faculty and integrate open scholarship content into curricula"
url: "/lesson-plans/effect-sizes-confidence-intervals/"
crumb_parent: "Lesson Plans"
date: 2021-08-19
description: "A one-hour lesson plan on effect sizes and confidence intervals, with two interactive visualisations and an optional R seminar, from FORRT's SIPS 2021 hackathon lesson plans."
---

<p class="plan-intro">Download the <a href="/lesson-plans/LessonPlans1.docx">lesson plan (Word)</a> to adapt it for your course.</p>

<section class="lesson-objectives" aria-labelledby="learning-outcomes">

## Learning outcomes {#learning-outcomes}

1. Students understand that confidence intervals are an important addition to p-value research
2. Students understand how to meaningfully interpret confidence intervals
3. Students get hands-on experience with visualization
4. Students understand the meaning of effect size and how it is calculated.

</section>

<dl class="plan-facts">
<div><dt>Suitable context</dt><dd>Undergraduate students/possibly postgraduate</dd></div>
<div><dt>Total time</dt><dd>~ 1 hour</dd></div>
<div><dt>Pre-requisites</dt><dd><ul>
<li>Basic research methods knowledge</li>
<li>Perhaps some basic introductory statistical knowledge</li>
<li>If running the seminar exercise (extra), basic familiarity with R</li>
</ul></dd></div>
<div><dt>Related resources</dt><dd><p>Cohen’s d: <a href="https://rpsychologist.com/cohend/">https://rpsychologist.com/cohend/</a></p>
<p>Confidence intervals: <a href="https://rpsychologist.com/d3/CI/">https://rpsychologist.com/d3/CI/</a></p></dd></div>
</dl>

## Activities {#activities}

<table class="plan-table" role="table">
<thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader">Time</th><th scope="col" role="columnheader">Activity</th><th scope="col" role="columnheader">Instructor notes</th></tr></thead>
<tbody role="rowgroup">
<tr role="row">
<th scope="row" role="rowheader">20 minutes</th>
<td role="cell" data-label="Activity">Introduction to effect sizes (e.g. through youtube: <a href="https://www.youtube.com/watch?v=2AKTNvVN3Dk">https://www.youtube.com/watch?v=2AKTNvVN3Dk</a>)</td>
<td role="cell" data-label="Instructor notes"><p>Introduce the concept of effect size</p>
<ul>
<li>What is effect size (measure of the magnitude of the difference)</li>
<li>Introduce the difference between statistical significance and effect size (e.g., see Kirk, 1996)</li>
<li>Introduce common measures of effect size (such as Cohen’s d)</li>
</ul></td>
</tr>
<tr role="row">
<th scope="row" role="rowheader">10 minutes</th>
<td role="cell" data-label="Activity">Visualize effect sizes using the shiny app for cohen’s d (<a href="https://rpsychologist.com/cohend/">https://rpsychologist.com/cohend/</a>)</td>
<td role="cell" data-label="Instructor notes"><p>Ask students to imagine they are doing a reading intervention study where they are comparing a treatment group (receiving the intervention to improve their reading skill) to a control group (no intervention or placebo). The two distributions show the outcome variable (e.g., standardised reading performance after intervention).</p>
<p>Ask students to change the value of Cohen’s d to 3 values: 0.1, 0.5, and 0.75 Ask them to think about the following questions:</p>
<ul>
<li>How does the difference between the two distributions change with effect size?</li>
<li>What does each effect size represent?</li>
<li>How can we interpret the effect size in terms of the research question (i.e., evaluating the effectiveness of the reading intervention?</li>
</ul></td>
</tr>
<tr role="row">
<th scope="row" role="rowheader">20 minutes</th>
<td role="cell" data-label="Activity">Introduction to confidence intervals (when to include them, how to interpret, e.g. <a href="https://www.youtube.com/watch?v=tFWsuO9f74o">https://www.youtube.com/watch?v=tFWsuO9f74o</a>)</td>
<td role="cell" data-label="Instructor notes"><ul>
<li>What are confidence intervals? (adds margin of error to the p-value)</li>
<li>What do confidence intervals tell you that p-values do not? (see Cummings, 2014 for an overview of the “Dance of the CIs”)</li>
<li>How to calculate and interpret confidence intervals (e.g. using bootstrapping)</li>
</ul></td>
</tr>
<tr role="row">
<th scope="row" role="rowheader">10 minutes</th>
<td role="cell" data-label="Activity">Visualize confidence intervals using the shiny app (<a href="https://rpsychologist.com/d3/CI/">https://rpsychologist.com/d3/CI/</a>)</td>
<td role="cell" data-label="Instructor notes"><p>Ask students to run the CI simulation and think about the following issues:</p>
<ul>
<li>What does the 95% CI coverage mean? (hint: that 95% of all confidence intervals will contain the true population mean)</li>
<li>Can we say whether any single confidence interval contains the true mean (hint: NO! We can only interpret them as long-term probabilities)</li>
</ul>
<p>Ask students to move the slider (CI coverage) to 50%</p>
<ul>
<li>What proportion of all confidence intervals will now contain the true mean? (Hint: 50%)</li>
</ul>
<p>Ask students to increase the sample size from 5 to 30.</p>
<ul>
<li>Does the width of the confidence intervals change? Why? (Hint: standard error decreases with sample size, so we get more precision around the true mean value).</li>
</ul></td>
</tr>
<tr role="row">
<th scope="row" role="rowheader">Extra/ seminar (e.g. 1 hour)</th>
<td role="cell" data-label="Activity">Tutorial on how to compute Cohen’s d and confidence intervals in R</td>
<td role="cell" data-label="Instructor notes"><ul>
<li>Calculate Cohen’s d using the <em>effectsize</em> package. Use a dataset such as the mtcars for easy interpretation.</li>
<li>Calculate confidence intervals using bootstrapping (<em>Gboot</em> package) or as meta analysis (<em>metafor</em> package). This should also be possible using the mtcars dataset.</li>
</ul>
<p>Let students attempt to write their own code first, but have an example code ready. Pay special attention to how to interpret the results that are calculated.</p>
<p>If students are not familiar with R, there are also some shiny apps for calculating effect sizes and their confidence intervals: <a href="https://doomlab.shinyapps.io/mote/">https://doomlab.shinyapps.io/mote/</a> (Erin Buchanan)</p></td>
</tr>
</tbody>
</table>

<section class="lesson-reading references-list" aria-labelledby="references">

## References {#references}

Kirk, R. E. (1996). Practical significance: A concept whose time has come. *Educational and psychological measurement, 56*(5), 746-759. [https://doi.org/10.1177/0013164496056005002](https://doi.org/10.1177/0013164496056005002)

Cumming, G. (2014). The new statistics: Why and how. *Psychological science, 25*(3), 7-29. [https://doi.org/10.1177/0956797613504966](https://doi.org/10.1177/0956797613504966)

</section>
