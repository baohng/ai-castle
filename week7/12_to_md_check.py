"""Week 7, step 4b: check to_markdown on a tiny page with a known answer."""

from bs4 import BeautifulSoup

from html_to_md import to_markdown
from md_blocks import split_blocks

PAGE = """<article><div>
<h1>Caching</h1>
<p>Use <code>st.cache_data</code> for <a href="/d">data</a>.</p>
<h2>Basic <code>ttl</code></h2>
<section><div><span>Python</span></div><pre><code>def f():

    return 1
</code></pre></section>
<ul><li>One</li><li><p>Two</p><pre>x = 1</pre></li></ul>
<table><tr><th>Need</th><th>Use</th></tr><tr><td>Data</td><td><code>st.cache_data</code></td></tr></table>
<section><h4>Warning</h4><p>Be careful.</p></section>
</div></article>"""

text = to_markdown(BeautifulSoup(PAGE, "html.parser").find("article"))
print(text)
for kind, block in split_blocks(text):
    print(f"{kind:<6}", repr(block[:50]))