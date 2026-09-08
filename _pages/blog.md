---
layout: academic
permalink: /blog/
title: News archive
---
<div class="page-heading wrap"><h1>From the archive<span>.</span></h1><div class="page-intro"><p>Earlier research updates, courses, and opportunities.<br>Each entry retains its original publication date.</p></div></div><div class="article-layout wrap">{% for post in site.posts %}<article class="publication"><div class="pub-meta"><time datetime="{{ post.date | date_to_xmlschema }}">{{ post.date | date: '%b %-d, %Y' }}</time></div><div class="pub-main"><h3><a href="{{ post.url | relative_url }}">{{ post.title | escape }} {% include academic/icon.html name='arrow' %}</a></h3><p class="pub-summary">{{ post.excerpt | strip_html | truncatewords: 45 }}</p></div></article>{% endfor %}</div>
