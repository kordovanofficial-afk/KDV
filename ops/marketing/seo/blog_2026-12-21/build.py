import json,re
S="https://kordovanleather.com"
C="https://cdn.shopify.com/s/files/1/0267/9164/1277/"
IMG={"a1":C+"files/Alison_Women_s_Black_Biker_1.png?v=1786893748","a5":C+"files/Alison_Women_s_Black_Biker_5.png?v=1786893960",
"s1":C+"files/Sinclair_Women_s_Maroon_Bomber_1.png?v=1786894760","s5":C+"files/Sinclair_Women_s_Maroon_Bomber_5.png?v=1786894801",
"chart":C+"products/Women-Size-Chart.jpg?v=1693065989"}
title="Women's Leather Jackets in Pakistan (2026): Styles, Fit, Real Leather Checks and Prices"
handle="womens-leather-jackets-in-pakistan-styles-fit-prices"
faq=[("How much is a women's leather jacket in Pakistan?","It depends on the leather and how it is made. Our two women's jackets are real top-grain sheep leather: the Sinclair maroon bomber is Rs 23,000 and the Alison black biker is Rs 26,000. Very cheap jackets are usually PU or split leather."),
("Is sheep leather good for a women's jacket?","Yes. Sheep leather is light and supple and softens to your shape, which suits a fitted women's jacket. Cow hide is heavier and firmer; we can make either jacket in cow hide on request, priced separately via WhatsApp."),
("How long does a made-to-order leather jacket take?","About 3 weeks from checkout to your door. Each jacket is cut and stitched after you order, to your size, which is why it takes longer than a ready-made one."),
("Can I get the jacket in my exact size?","Sizes run S to 3XL, with a size chart on each product page. If you are between sizes or want it built to your own measurements, send your chest, shoulder and sleeve on WhatsApp and we will make it to fit."),
("Is cash on delivery available?","No. Made-to-order jackets are paid in full online at checkout (card, debit card or JazzCash), because each one is cut to your size and cannot go back on a shelf."),
("How do I check a leather jacket is real?","Check the edges and the inside, the grain pattern, the smell and how the surface behaves when you press it. Our guide to telling an original leather jacket from a fake walks through 9 checks before you pay.")]
body=f'''<p><strong>The right women's leather jacket depends on how you dress: a biker gives you structure and edge, a bomber gives you an easier, softer everyday jacket.</strong> At Kordovan we make exactly two women's jackets today, both in real top-grain sheep leather: the Sinclair maroon bomber at Rs 23,000 and the Alison black biker at Rs 26,000.</p>
<p>This guide is honest about that. It explains the main styles, what each price band buys, how to measure yourself, how to check the leather is real, and who should not order from us. It will help you even if you buy elsewhere.</p>

<h2>Which style for which woman</h2>
<table>
<thead><tr><th>Style</th><th>The look</th><th>Suits you if</th><th>Wear it with</th><th>Ours</th></tr></thead>
<tbody>
<tr><td><strong>Biker</strong></td><td>Structured, notch lapel, zip front, defined waist</td><td>You want a sharp, classic leather jacket</td><td>Jeans, black trousers, a plain tee or a dress for contrast</td><td><a href="{S}/products/alison-black-womens-biker-jacket">Alison</a>, black, Rs 26,000</td></tr>
<tr><td><strong>Bomber</strong></td><td>Ribbed collar and trim, relaxed shape</td><td>You want something easy for every day</td><td>Denim, cream or black basics, knitwear</td><td><a href="{S}/products/bliss-maroon-leather-bomber-women-jacket">Sinclair</a>, maroon, Rs 23,000</td></tr>
<tr><td><strong>Blazer-cut or long coat</strong></td><td>Longer, smarter, more tailored</td><td>You want formal or office wear</td><td>Trousers, shirts, formal outfits</td><td>We do not make this</td></tr>
</tbody></table>
<p>If you only remember one thing: pick the biker for structure and the bomber for ease. See both in the <a href="{S}/collections/womens-leather-jackets">women's leather jackets collection</a>.</p>
<p><img src="{IMG['a5']}" alt="Alison women's black leather biker jacket, full-length styled view | Kordovan Pakistan" style="max-width:100%;height:auto"></p>

<h2>What each price band buys</h2>
<p>Women's leather jackets in Pakistan span a very wide range, and the price tells you more about the material than the brand:</p>
<ul>
<li><strong>Low prices:</strong> usually PU (plastic-coated fabric) or thin split leather. It looks fine on day one but can crack and peel.</li>
<li><strong>Mid prices:</strong> real leather, where it is worth asking which hide it is (top-grain, corrected or split) and how it is finished.</li>
<li><strong>Our range, Rs 23,000 to Rs 26,000:</strong> premium top-grain sheep leather with a semi-aniline finish, quilted polyester lining, and made to your size.</li>
</ul>
<p>Our two prices are exact and current. We do not quote other brands' prices, because they change often and are easy to get wrong.</p>

<h2>The two jackets, side by side</h2>
<table>
<thead><tr><th></th><th>Alison (biker)</th><th>Sinclair (bomber)</th></tr></thead>
<tbody>
<tr><td>Price</td><td>Rs 26,000</td><td>Rs 23,000</td></tr>
<tr><td>Colour</td><td>Black</td><td>Maroon</td></tr>
<tr><td>Collar</td><td>Notch lapel</td><td>Notch collar</td></tr>
<tr><td>Pockets</td><td>3 zip pockets plus a small accessory pocket, 2 inside pockets</td><td>2 outer pockets, 1 inside pocket</td></tr>
<tr><td>Cuffs</td><td>Zip cuffs</td><td>Zip cuffs, ribbed trim</td></tr>
<tr><td>Leather and finish</td><td>Premium top-grain sheep leather, semi-aniline</td><td>Premium top-grain sheep leather, semi-aniline</td></tr>
<tr><td>Lining</td><td>Quilted polyester</td><td>Quilted polyester</td></tr>
<tr><td>Sizes</td><td>S to 3XL</td><td>S to 3XL</td></tr>
<tr><td>Delivery</td><td>Made to order, about 3 weeks</td><td>Made to order, about 3 weeks</td></tr>
</tbody></table>
<p><img src="{IMG['s5']}" alt="Sinclair women's maroon leather bomber jacket, full-length styled view | Kordovan Pakistan" style="max-width:100%;height:auto"></p>

<h2>Fit: how to measure yourself at home</h2>
<p>Fit is the biggest reason a leather jacket disappoints, because leather does not stretch like cotton. Measure over the clothes you would wear under the jacket, using a soft tape:</p>
<ol>
<li><strong>Chest:</strong> around the fullest part of the chest, tape level at the back.</li>
<li><strong>Waist:</strong> around the narrowest part of the torso. This matters for a fitted biker.</li>
<li><strong>Shoulder:</strong> from the edge of one shoulder bone to the other, across the back.</li>
<li><strong>Sleeve:</strong> from the shoulder edge, down the slightly bent arm, to the wrist bone.</li>
<li><strong>Length:</strong> from the base of the neck, down the back, to where you want the jacket to end.</li>
</ol>
<p>Compare your numbers to the size chart on each product page. If you fall between two sizes, or want the jacket built to your own measurements, send your chest, shoulder and sleeve on <a href="https://wa.me/923332601161">WhatsApp</a> and we will make it to fit. For more on how a leather jacket should sit, our <a href="{S}/blogs/jackets/leather-jacket-size-guide-for-men-in-pakistan">leather jacket size guide</a> explains the shoulder, sleeve and length checks in detail; the method is the same for women.</p>
<p><img src="{IMG['chart']}" alt="Women's leather jacket size chart with chest, shoulder and length measurements | Kordovan Pakistan" style="max-width:100%;height:auto"></p>

<h2>Real or fake: checks before you pay</h2>
<p>Many jackets sold as "leather" are PU or heavily coated split leather. A few quick checks help: look at the cut edge and the inside (real leather has a fibrous, slightly rough underside, PU shows a fabric backing), look at the grain (real grain is irregular, PU repeats a perfect pattern) and notice the smell and how the surface wrinkles when you press it. We cover all nine checks, with a cheat-sheet table, in <a href="{S}/blogs/jackets/how-to-tell-an-original-leather-jacket-from-a-fake-in-pakistan">How to tell an original leather jacket from a fake</a>. For the differences between sheep, cow and goat leather, see <a href="{S}/blogs/jackets/sheepskin-vs-cowhide-vs-goatskin-vs-pu-leather-jacket-pakistan">sheepskin vs cowhide vs goatskin vs PU</a>.</p>
<p>Our own jackets are premium top-grain sheep leather. Our lifetime warranty covers leather that cracks or flakes, plus zippers, buttons and accessories. It does not cover cuts, damage or rough use.</p>

<h2>Black or maroon</h2>
<p>Black is the safe choice: it goes with everything and is the easiest colour to wear in any season. Maroon is a quieter statement. It sits between a neutral and a bold colour and tends to work well against black, cream and denim. If you already own a black jacket, maroon is the one that adds something new.</p>

<h2>Looking after it</h2>
<ul>
<li>Keep it on a wide hanger, never folded for long.</li>
<li>Let it dry naturally if it gets wet, away from a heater or direct sun.</li>
<li>Wipe with a soft dry cloth; use a leather conditioner now and then rather than frequently.</li>
<li>Store it in a breathable cover, not plastic.</li>
</ul>

<h2>Who this is not for</h2>
<ul>
<li>You need a jacket this week. Ours are made to order and take about 3 weeks, because each is cut to your size.</li>
<li>You want cash on delivery. Made-to-order jackets are paid in full online.</li>
<li>You want a blazer-cut or long leather coat. We do not make one.</li>
<li>You want a wide range of colours and styles to browse. We currently make two women's styles.</li>
<li>You want a very low price. Real top-grain leather made to your size costs more than PU.</li>
</ul>

<h2>Made to order: why it takes about 3 weeks</h2>
<p>Every Kordovan jacket is cut and stitched after you order, by skilled leather artisans in Pakistan. That is why we can offer sizes S to 3XL without holding stock, and why it takes about 3 weeks from checkout to your door. Payment is taken in full online at checkout, by card, debit card or JazzCash.</p>

<h2>Frequently asked questions</h2>
'''
for q,a in faq:
    body+=f"<h3>{q}</h3>\n<p>{a}</p>\n"
body+=f'''<h2>Ready to choose?</h2>
<p>See both jackets in the <a href="{S}/collections/womens-leather-jackets">women's leather jackets collection</a>, or compare costs in our <a href="{S}/blogs/jackets/leather-jacket-price-in-pakistan">leather jacket price guide</a>. Unsure about size? Message us on <a href="https://wa.me/923332601161">WhatsApp</a> with your measurements.</p>
'''
url=f"{S}/blogs/jackets/{handle}"
ld=[{"@context":"https://schema.org","@type":"BlogPosting","headline":title,"datePublished":"2026-12-21","dateModified":"2026-12-21","author":{"@type":"Organization","name":"Kordovan"},"publisher":{"@type":"Organization","name":"Kordovan","url":S+"/"},"mainEntityOfPage":url,"image":IMG["a1"]},
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},
{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":S+"/"},{"@type":"ListItem","position":2,"name":"Jackets","item":S+"/blogs/jackets"},{"@type":"ListItem","position":3,"name":"Women's Leather Jackets in Pakistan"}]}]
full=body+"".join('<script type="application/ld+json">'+json.dumps(x)+'</script>\n' for x in ld)
open("article.html","w").write(full)
print("words",len(re.sub(r"<[^>]+>"," ",body).split()))
tt="Women's Leather Jackets in Pakistan: Styles, Fit and Prices"
dd="Real top-grain leather women's jackets in Pakistan: biker vs bomber, fit and measuring guide, real-leather checks and prices from Rs 23,000."
print(len(tt),len(dd))
json.dump({"article":{"blogId":"gid://shopify/Blog/95231803632","title":title,"handle":handle,"author":{"name":"Kordovan"},"isPublished":True,"tags":["women's leather jackets","biker jacket","bomber jacket","guide"],"summary":"Biker or bomber? Styles, fit, real-leather checks and our two women's jackets at Rs 23,000 and Rs 26,000, made to order in Pakistan.","body":full,"metafields":[{"namespace":"global","key":"title_tag","type":"single_line_text_field","value":tt},{"namespace":"global","key":"description_tag","type":"single_line_text_field","value":dd}]}},open("vars.json","w"))
