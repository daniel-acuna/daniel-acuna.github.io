---
layout: academic
permalink: /
title: "Daniel Acuna — Science of science & AI for discovery"
description: "Daniel Acuna is an Associate Professor of Computer Science at CU Boulder and director of the Center for AI in Knowledge Institutions (AIKI). Research on science of science, research integrity, and AI for discovery."
---
<section class="hero">
  <div class="hero-main wrap">
    <div class="hero-title">
      <h1>Daniel<br>Acuna<span>.</span></h1>
      <p class="hero-role">Associate Professor of Computer Science</p>
      <p class="hero-affiliation"><a href="https://www.colorado.edu/cs/daniel-acuna">University of Colorado Boulder</a></p>
      <p class="hero-affiliation">Director, <a href="https://aiki.colorado.edu/">Center for AI in Knowledge Institutions (AIKI)</a></p>
      <p class="hero-summary">I study the production and evaluation of scientific knowledge using machine learning and computational social science.</p>
      <div class="hero-links"><a class="button button-lavender" href="{{ '/cv/' | relative_url }}">Curriculum vitae {% include academic/icon.html name='arrow' %}</a><a class="text-link" href="{{ '/publications/' | relative_url }}">Publications {% include academic/icon.html name='arrow' %}</a></div>
    </div>
    <figure class="hero-profile" data-portrait><div class="portrait-art"><img src="{{ '/assets/images/daniel-acuna-ascii.png' | relative_url }}" alt="ASCII and dither portrait of Daniel Acuna" width="1122" height="1402" fetchpriority="high"></div><figcaption><button class="portrait-replay" type="button" hidden>Replay portrait <span aria-hidden="true">↻</span></button><a href="https://scienceofscience.org">Science of Science and<br>Computational Discovery Lab {% include academic/icon.html name='external' %}</a></figcaption></figure>
  </div>
</section>
<script src="{{ '/assets/js/portrait.js' | relative_url }}" defer></script>
{% include academic/featured-research.html %}
<section class="intro-section wrap" id="research">
  <h2>Research.</h2>
  <div class="intro-columns"><p>My research examines peer review, research integrity, scientific careers, and collaboration. I use scholarly data, statistical models, and machine learning to study these processes.</p><div><p>I lead the <a href="https://scienceofscience.org">Science of Science and Computational Discovery Lab</a> at CU Boulder and direct the <a href="https://aiki.colorado.edu/">Center for AI in Knowledge Institutions (AIKI)</a>, which studies how AI changes the universities, newsrooms, and publishers that create and share knowledge. Our lab’s work includes empirical studies of scientific institutions and computational methods for analyzing scientific text, images, and citation networks.</p><a class="text-link" href="{{ '/research/' | relative_url }}">Research overview {% include academic/icon.html name='arrow' %}</a></div></div>
</section>
<section class="research-browser" aria-labelledby="research-browser-title">
  <div class="wrap research-browser-inner"><div class="research-browser-nav"><h2 id="research-browser-title">Research<br>areas.</h2><div class="topic-controls" aria-label="Research topics"><button type="button" data-topic="integrity" aria-pressed="true">Research integrity {% include academic/icon.html name='arrow' %}</button><button type="button" data-topic="ecosystem" aria-pressed="false">Science of science {% include academic/icon.html name='arrow' %}</button><button type="button" data-topic="discovery" aria-pressed="false">Peer review &amp; discovery {% include academic/icon.html name='arrow' %}</button></div></div>
  <div class="topic-evidence">
    <div class="topic-panel" data-topic-panel="integrity"><h3>Research integrity</h3><p>Methods for detecting figure reuse, characterizing questionable journals, and evaluating the behavior of AI systems in research settings.</p><a href="{{ '/publications/' | relative_url }}?topic=integrity" class="text-link">Related publications {% include academic/icon.html name='arrow' %}</a><a class="evidence-paper" href="https://doi.org/10.1126/sciadv.adt2792">Estimating the predictability of questionable open-access journals</a><span class="evidence-venue">Science Advances · 2025</span></div>
    <div class="topic-panel" data-topic-panel="ecosystem"><h3>Science of science</h3><p>Studying how funding, mentorship, collaboration, and recognition shape scientific work—and who gets the opportunity to contribute.</p><a href="{{ '/publications/' | relative_url }}?topic=ecosystem" class="text-link">Read the research {% include academic/icon.html name='arrow' %}</a><a class="evidence-paper" href="https://doi.org/10.1007/s11192-026-05712-z">Dissecting the gender divide: authorship and acknowledgment in scientific publications</a><span class="evidence-venue">Scientometrics · 2026</span></div>
    <div class="topic-panel" data-topic-panel="discovery"><h3>AI for discovery</h3><p>Building systems that help researchers find relevant work, identify unanswered questions, and evaluate scientific manuscripts.</p><a href="{{ '/publications/' | relative_url }}?topic=discovery" class="text-link">Read the research {% include academic/icon.html name='arrow' %}</a><a class="evidence-paper" href="https://arxiv.org/abs/2604.00248">REM-CTX: Automated Peer Review via Reinforcement Learning with Auxiliary Context</a><span class="evidence-venue">arXiv · 2026 · Preprint</span></div>
  </div></div>
</section>

<section class="home-teaching wrap" aria-labelledby="home-teaching-title"><div class="section-heading"><h2 id="home-teaching-title">Teaching.</h2><a class="text-link" href="{{ '/teaching/' | relative_url }}">All teaching {% include academic/icon.html name='arrow' %}</a></div>{% for course in site.data.cv.teaching %}<div class="teaching-record"><span>{% if course.kind == 'online' %}Coursera{% else %}{{ course.dates }}{% endif %}</span><div><h3><a href="{{ '/teaching/' | relative_url }}#{% if course.kind == 'online' %}coursera{% else %}fall-2026{% endif %}">{{ course.title }}</a></h3><p>{% if course.kind == 'online' %}Three-course specialization · Supervised learning, unsupervised learning, and deep learning{% else %}University of Colorado Boulder{% endif %}</p></div></div>{% endfor %}</section>
<section class="about-section wrap"><div class="about-title"><h2>Academic<br>background.</h2><a class="text-link" href="{{ '/cv/' | relative_url }}">Full curriculum vitae {% include academic/icon.html name='arrow' %}</a></div><div><p>Before joining CU Boulder, I was a faculty member in Syracuse University’s School of Information Studies. I earned my Ph.D. in Computer Science at the University of Minnesota and was a postdoctoral researcher at Northwestern University and the Rehabilitation Institute of Chicago.</p><p>I was born in Santiago, Chile, and studied at the University of Santiago. I also contribute to the <a href="https://s4.scienceofscience.org">Science of Science Summer School</a> and the <a href="https://cri-conf.org">Computational Research Integrity Conference</a>.</p></div></section>
