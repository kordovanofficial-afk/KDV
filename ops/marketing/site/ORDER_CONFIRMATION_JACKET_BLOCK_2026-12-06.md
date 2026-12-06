# Order confirmation email: jacket block (DRAFT, L2: Founder approves before pasting)
Where: Shopify admin > Settings > Notifications > Customer notifications > Order confirmation > Edit code.
Paste directly under the greeting / above the order summary. Then use "Preview" and "Send test email" with a jacket in the cart AND a wallet-only cart (the block must NOT show for the wallet).
Facts used (all already live on the PDP): made to order, cut after you order, to your size, about 3 weeks, paid online, reason = each one made for a single customer, skilled leather artisans in Pakistan, WhatsApp +92 333 2601161. No offers, no new claims, no city names.

```liquid
{% assign kv_jacket = false %}
{% for line in subtotal_line_items %}
  {% if line.product.type contains 'Jacket' %}{% assign kv_jacket = true %}{% endif %}
{% endfor %}

<table class="row" style="width:100%;border-collapse:collapse;">
  <tr><td>
    <img src="https://cdn.shopify.com/s/files/1/0267/9164/1277/files/kdv-order-confirmed.png?v=1796572443&width=1200" alt="Your Kordovan order, wrapped" width="560" style="width:100%;max-width:560px;height:auto;border-radius:8px;display:block;">
  </td></tr>
</table>

{% if kv_jacket %}
<table class="row" style="width:100%;border-collapse:collapse;margin-top:20px;">
  <tr><td style="background:#ECE3D4;border-radius:8px;padding:20px 22px;font-family:Georgia,serif;color:#241C16;">
    <p style="margin:0 0 6px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#A0623A;">Made to order</p>
    <h2 style="margin:0 0 10px;font-size:22px;font-weight:normal;">Your jacket is being made for you</h2>
    <p style="margin:0 0 14px;font-family:Arial,sans-serif;font-size:15px;line-height:1.6;">
      Thank you for your order. Every Kordovan jacket is cut and stitched after you order, to your size, so it takes <b>about 3 weeks</b> to reach your door. That is also why jacket orders are paid online: each one is made for a single customer.
    </p>
    <p style="margin:0 0 4px;font-family:Arial,sans-serif;font-size:15px;line-height:1.6;"><b>1. You ordered.</b> Your payment is in and the cutting starts.</p>
    <p style="margin:0 0 4px;font-family:Arial,sans-serif;font-size:15px;line-height:1.6;"><b>2. Cut and stitched for you.</b> Made to your size by skilled leather artisans in Pakistan.</p>
    <p style="margin:0 0 14px;font-family:Arial,sans-serif;font-size:15px;line-height:1.6;"><b>3. At your door.</b> About 3 weeks from checkout.</p>
    <p style="margin:0;font-family:Arial,sans-serif;font-size:15px;line-height:1.6;">
      Want to share your own measurements (chest, shoulder, sleeve) or have a question? Message us on WhatsApp at <a href="https://wa.me/923332601161" style="color:#A0623A;">+92 333 2601161</a> with your order number {{ order_name }}.
    </p>
  </td></tr>
</table>
{% endif %}
```

## Open questions for the Founder
1. Mixed carts (jacket + in-stock item): do they ship together at the 3-week mark or separately? The email says nothing about it until you decide.
2. Footwear is also made to order (24 styles). Add `or line.product.type contains 'Shoe'` / 'Boot' once you confirm those product types and the same ~3 weeks wording.
3. Keep the image in the email for ALL orders (as drafted) or jackets only?
