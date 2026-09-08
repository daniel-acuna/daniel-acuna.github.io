---
layout: academic
permalink: /teaching/
title: Teaching
---
<div class="page-heading wrap"><h1>Teaching<span>.</span></h1><div class="page-intro"><p>Machine learning, probability,<br>and AI for scientific discovery.</p></div></div>
<div class="article-layout wrap">
  {% assign campus = site.data.cv.teaching | where: 'kind', 'campus' | first %}
  <section class="teaching-record current-course" id="fall-2026"><span>{{ campus.dates }}</span><div><h2>{{ campus.title }}</h2><p>I am teaching Machine Learning at the University of Colorado Boulder in Fall 2026.</p></div></section>
  {% assign online = site.data.cv.teaching | where: 'kind', 'online' | first %}
  <section class="online-teaching" id="coursera" aria-labelledby="coursera-title"><div class="online-teaching-heading"><h2 id="coursera-title">{{ online.title }}</h2><p class="online-provider">Coursera specialization · University of Colorado Boulder</p><p>A three-course sequence in supervised learning, unsupervised learning, and deep learning, combining mathematical foundations with Python implementations.</p><a class="button" href="{{ online.url }}">View specialization on Coursera {% include academic/icon.html name='external' %}</a></div><ol class="online-course-list">{% for course in online.courses %}<li><span aria-hidden="true">0{{ forloop.index }}</span><a href="{{ course.url }}">{{ course.title }} {% include academic/icon.html name='external' %}</a></li>{% endfor %}</ol></section>
  <h2 class="teaching-archive-title">Earlier teaching</h2>
  <section class="teaching-record"><span>Fall 2023</span><div><h3>Machine Learning</h3><p>CSCI 5622</p></div></section><section class="teaching-record"><span>Spring 2023</span><div><h3>Probability for Computer Science</h3><p>CSCI 5434</p></div></section><section class="teaching-record"><span>Spring 2023<br>Fall 2022</span><div><h3>AI for Science</h3><p>CSCI 7000</p></div></section><section class="teaching-record"><span>Earlier courses</span><div><h3>Teaching at Syracuse</h3><p><a href="{{ '/assets/pdf/ist700_applied_deep_learning_syllabus.pdf' | relative_url }}">Applied Deep Learning syllabus (PDF)</a></p><p><a href="{% post_url 2018-02-18-IST718 %}">IST 718: Big Data Analytics</a></p></div></section>
</div>
