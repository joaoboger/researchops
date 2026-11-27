{% bq -%}
[!quote] [p. {{ zt.pageLabel }}]({{ zt.backlink }})
{{ zt.imgLink | embed }}{{ zt.text }}
{%- if zt.comment %}

**Comment:** {{ zt.comment }}
{%- endif %}
{%- endbq %}
