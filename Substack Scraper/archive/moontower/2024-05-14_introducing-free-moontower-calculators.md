---
title: "Introducing Free Moontower Calculators"
subtitle: "Free, embeddable, and more to come!"
authors: "Kris Abdelmessih"
publication: "moontower"
date: "2024-05-14T16:52:33.475Z"
url: "https://moontower.substack.com/p/introducing-free-moontower-calculators"
audience: "everyone"
access: "full"
type: "newsletter"
wordcount: 460
---

# Introducing Free Moontower Calculators

*Free, embeddable, and more to come!*

Friends,

I didn’t want to wait until tomorrow’s Munchies to share so pardon my beak.

We released a new suite of tools:

***[Option calculators](https://moontower.ai/options-calculators)***

* We start with 3 online calculators. We will be adding many more over time.
* All free. You don’t even need to sign up for the free moontower access.
* All embeddable!

Here’s what’s available now:

*[Implied Forward Volatility Calculator](https://moontower.ai/options-calculators/forward-volatility-options-calculator)*

[![Image](https://substackcdn.com/image/fetch/$s_!nx0b!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F61d08bfe-6d15-4fbb-80ce-95966108e540_626x680.png "Image")](https://substackcdn.com/image/fetch/$s_!nx0b!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F61d08bfe-6d15-4fbb-80ce-95966108e540_626x680.png)

The moontower.ai analytics include forward vol matrices but with that calculator you can compute the forward vol any name

![Image](https://substackcdn.com/image/fetch/$s_!mywL!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F34ed881b-2ba8-44fd-a98e-be44bce8716d_679x217.png "Image")

SLV 5/14/24 trade date via moontower.ai

Term structure charts like this one for SLV will show little kinks in the road but the matrix is like actually stepping on the pavement to see the bumps and potholes

![Image](https://substackcdn.com/image/fetch/$s_!hTFI!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F23f8330f-1af8-4365-9ff5-21d8cc9aab7e_680x233.png "Image")

Via IB

Optically differences in IV can look small, like if an 11-month IV was 28 and 12-month was 28.5 you might not think much of it, but that will be a pretty high 11-12 month forward vol!

[![Image](https://substackcdn.com/image/fetch/$s_!HE98!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe0b83aeb-3b60-4ba5-8498-346e4de8a430_405x403.png "Image")](https://substackcdn.com/image/fetch/$s_!HE98!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe0b83aeb-3b60-4ba5-8498-346e4de8a430_405x403.png)

So high,you might suspect there's an event in month 12. We have a calculator for that too...

Introducing the *[Event Volatility Extractor](https://moontower.ai/options-calculators/event-volatility-extractor)*

Let's use it on the 11-12 month forward example. We can test various event sizes happening in month 12 to see which how large the event must be to make month 12 half a vol richer than month 11 (assuming the term structure should be flat)

![](https://substackcdn.com/image/fetch/$s_!oRwc!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F0daf188c-eefe-43a7-9de2-ae2e0f79d8a9_520x222.png)

=> **4.5%** implied move!

Finally we have the *[Volatility Converter](https://moontower.ai/options-calculators/convert-volatility):*

[![Image](https://substackcdn.com/image/fetch/$s_!dFJC!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe2fbc892-af50-4bdf-8eb8-8c95aa0c66b1_361x680.png "Image")](https://substackcdn.com/image/fetch/$s_!dFJC!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe2fbc892-af50-4bdf-8eb8-8c95aa0c66b1_361x680.png)

If you have a 251 day option model and I have a 365 day model, we will both look at the same straddle price and get different IVs. Why? Because each of our models believes a different DTE (as a fraction of the tenor, 251 or 365) remains!

This tool allows you to translate between models.

[To be fair, this concept is not worth the brain damage for non-pros especially if you don't trade cross asset — for example commodity vs equities where you price one off the other but expiry calendars are out of sync. In a pro setting I actually used a custom tenor that was a hybrid of the 251/365 day models based on a weight given to holidays, overnight, weekends...this smooths the lumpiness of the 251 day model but again overkill unless you are in the fraction of a cent game. In which case you should probably just look at the houses of VCs not option traders and decide what life is better and never think about this again and focus on a getting a strong jawline and a Blinkist account]

Enjoy the calculators. If you notice bugs let me know.

There's more coming and if you have a website/notion/etc, embed the calculators!

[![Image](https://substackcdn.com/image/fetch/$s_!w3hu!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff9d1ece6-917c-48f7-96ec-17429e3e7224_554x467.png "Image")](https://substackcdn.com/image/fetch/$s_!w3hu!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff9d1ece6-917c-48f7-96ec-17429e3e7224_554x467.png)

---

Master link: <https://moontower.ai/options-calculators>

Link to each calculator:

* *[Implied Forward Volatility Calculator](https://moontower.ai/options-calculators/forward-volatility-options-calculator)*
* *[Event Volatility Extractor](https://moontower.ai/options-calculators/event-volatility-extractor)*
* *[Volatility Converter](https://moontower.ai/options-calculators/convert-volatility)*
