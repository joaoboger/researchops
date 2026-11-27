# {{ zt.title }}

{{ zt.authorsShort }} ({{ zt.date.year }}){% if zt.containerTitle %}, *{{ zt.containerTitle }}*{% endif %} · [Zotero]({{ zt.backlink }}){% if zt.DOI %} · [doi:{{ zt.DOI }}](https://doi.org/{{ zt.DOI }}){% endif %} {{ zt.attachments | map: "fileLink" | compact | join: " " }}

## Summary
<!-- my own summary, in my words -->

## Key claims / results
- 

## Relevance to my projects
- 

{% render "content" with zt as zt %}
