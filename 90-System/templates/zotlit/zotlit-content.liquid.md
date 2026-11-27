{% capture nl %}
{% endcapture %}{% liquid
  assign palette = "yellow,red,green,blue,purple,magenta,orange,gray,plum" | split: ","
  echo "## Annotations" | append: nl
  echo "<!-- Imported from Zotero by ZotLit; re-rendered by 'ZotLit: Update literature note'. Do not edit by hand. -->" | append: nl
  if zt.annotations.size == 0
    echo nl | append: "*No annotations yet.*" | append: nl
  endif
  for c in palette
    assign anns = zt.annotations | where: "colorName", c
    if anns.size > 0
      assign cname = c | capitalize
      echo nl | append: "### " | append: cname | append: nl
      for annotation in anns
        capture a
          render "annotation" with annotation as zt
        endcapture
        assign a = a | strip
        echo nl | append: a | append: nl
      endfor
    endif
  endfor
  assign other = zt.annotations | where_exp: "a", "a.colorName == nil"
  if other.size > 0
    echo nl | append: "### Other colours" | append: nl
    for annotation in other
      capture a
        render "annotation" with annotation as zt
      endcapture
      assign a = a | strip
      echo nl | append: a | append: nl
    endfor
  endif
  if zt.notes.size > 0
    echo nl | append: "### Zotero notes" | append: nl
    for note in zt.notes
      echo "- " | append: note.noteLink | append: nl
    endfor
  endif
%}
