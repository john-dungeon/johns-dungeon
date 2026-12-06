{%- capture sps_nl %}
{% endcapture -%}
{%- capture sps_id %}{% include table/field.html packed=include.packed key="id" %}{% endcapture -%}
{%- capture sps_name %}{% include table/field.html packed=include.packed key="name" %}{% endcapture -%}
{%- capture sps_article %}{% include table/field.html packed=include.packed key="article" %}{% endcapture -%}
{%- capture sps_description %}{% include table/field.html packed=include.packed key="description" %}{% endcapture -%}
{%- capture sps_evolution %}{% include table/field.html packed=include.packed key="evolution" %}{% endcapture -%}
{%- capture sps_note_evolution %}{% include table/field.html packed=include.packed key="note_evolution" %}{% endcapture -%}
{%- capture sps_alteration %}{% include table/field.html packed=include.packed key="alteration" %}{% endcapture -%}
{%- capture sps_age %}{% include table/field.html packed=include.packed key="age" %}{% endcapture -%}
{%- capture sps_type %}{% include table/field.html packed=include.packed key="type" %}{% endcapture -%}
{%- capture sps_size %}{% include table/field.html packed=include.packed key="size" %}{% endcapture -%}
{%- capture sps_speed %}{% include table/field.html packed=include.packed key="speed" %}{% endcapture -%}
{%- capture sps_traits %}{% include table/field.html packed=include.packed key="traits" %}{% endcapture -%}

{%- if sps_article == "" -%}
  {%- assign sps_first = sps_name | slice: 0 | downcase -%}
  {%- if "aeiou" contains sps_first -%}{%- assign sps_article = "an" -%}{%- else -%}{%- assign sps_article = "a" -%}{%- endif -%}
{%- endif -%}

{%- assign sps_subs = "" -%}
{%- if sps_id != "" -%}
  {%- for sps_other in include.all -%}
    {%- capture sps_other_parent %}{% include table/field.html packed=sps_other key="parent" %}{% endcapture -%}
    {%- if sps_other_parent == sps_id -%}
      {%- capture sps_other_name %}{% include table/field.html packed=sps_other key="name" %}{% endcapture -%}
      {%- capture sps_other_anchor %}{% include table/anchor.html packed=sps_other name=sps_other_name %}{% endcapture -%}
      {%- assign sps_subs = sps_subs | append: "- [[" | append: sps_other_anchor | append: "|" | append: sps_other_name | append: "]]" | append: sps_nl -%}
    {%- endif -%}
  {%- endfor -%}
{%- endif -%}
{%- if sps_subs != "" -%}
  {%- assign sps_subs_text = "This species has multiple subspecies, as listed below:" | append: sps_nl | append: sps_nl | append: sps_subs -%}
  {%- if sps_description == "" -%}
    {%- assign sps_description = sps_subs_text -%}
  {%- else -%}
    {%- assign sps_heading = sps_nl | append: "### " -%}
    {%- assign sps_lead = sps_description | split: sps_heading | first -%}
    {%- assign sps_rest = sps_description | remove_first: sps_lead -%}
    {%- assign sps_description = sps_lead | append: sps_nl | append: sps_nl | append: sps_subs_text | append: sps_rest -%}
  {%- endif -%}
{%- endif -%}

{%- assign sps_tagline = "" -%}
{%- assign sps_evolution_l = sps_evolution | downcase -%}
{%- if sps_evolution_l == "true" and sps_note_evolution != "" -%}
  {%- assign sps_tagline = sps_note_evolution | append: sps_nl | append: "{: .italic }" | append: sps_nl | append: sps_nl -%}
{%- endif -%}

{%- assign sps_alteration_l = sps_alteration | downcase -%}
{%- if sps_alteration_l == "true" -%}
  {%- assign sps_intro = "When you become " | append: sps_article | append: " " | append: sps_name | append: ", you gain these special traits." -%}
{%- else -%}
  {%- assign sps_intro = "As " | append: sps_article | append: " " | append: sps_name | append: ", you have these special traits." -%}
{%- endif -%}

{%- assign sps_break = "\" | append: sps_nl -%}
{%- assign sps_block = "" -%}
{%- if sps_age != "" -%}
  {%- assign sps_block = sps_block | append: sps_break | append: "**Age:** " | append: sps_age -%}
{%- endif -%}
{%- if sps_type != "" -%}
  {%- capture sps_type_text %}{% include table/join-words.html items=sps_type word="and" note="; you can be affected by an effect if it works on either of your creature types" %}{% endcapture -%}
  {%- assign sps_block = sps_block | append: sps_break | append: "**Creature Type:** " | append: sps_type_text -%}
{%- endif -%}
{%- if sps_size != "" -%}
  {%- capture sps_size_text %}{% include table/join-words.html items=sps_size word="or" note=", chosen when you select this species" %}{% endcapture -%}
  {%- assign sps_block = sps_block | append: sps_break | append: "**Size:** " | append: sps_size_text -%}
{%- endif -%}
{%- if sps_speed != "" -%}
  {%- assign sps_block = sps_block | append: sps_break | append: "**Speed:** " | append: sps_speed -%}
{%- endif -%}
{%- assign sps_block = sps_block | remove_first: sps_break -%}

{{ sps_tagline }}{{ sps_description }}
{%- if sps_block != "" or sps_traits != "" %}

### {{ sps_name }} Traits
{{ sps_block }}

{{ sps_intro }}

{% include table/named-list.html text=sps_traits %}
{%- endif %}
