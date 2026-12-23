"""
RUDRA — signal -> plain language.

Rules for every string in this file:
  1. Say what we observed, never what we concluded about the person.
     "A call is active" - not "you are being scammed".
  2. No scores, no probabilities, no jargon, no rule IDs.
  3. Short enough to read on a phone inside the 10-second card.
  4. Every risk string has a Hindi counterpart.

These strings are the entire product surface. The engine is invisible;
this is what Asha actually sees.
"""

from __future__ import annotations

EN = {
    "is_new_payee": "You have not paid this person before.",
    "payee_age_lt_1d": "This account was created in the last 24 hours.",
    "payee_age_lt_7d": "This account was created in the last week.",
    "amount_z_gt_3": "This is much larger than your usual payments.",
    "amount_z_gt_5": "This is far larger than anything you normally send.",
    "balance_drain_gt_50pct": "This would use more than half your balance.",
    "velocity_1h_gt_3": "Several payments have gone out in the last hour.",
    "is_collect_request": "This is a request for money, so your PIN will SEND money, not receive it.",
    "odd_hour": "This payment is at an unusual hour for you.",
    "payee_fan_in_1h_gt_5": "Many different people have paid this account in the last hour.",
    "payee_fri_very_high": "The mobile number linked to this account is flagged as very high fraud risk.",
    "payee_fri_high": "The mobile number linked to this account is flagged as high fraud risk.",
    "payee_fri_medium": "The mobile number linked to this account has been flagged for fraud risk.",
    "payee_in_suspect_registry": "This account appears in earlier fraud complaints.",
    "name_mismatch": "The name the bank holds for this account is not the name shown to you.",
    "call_active": "You are on a call right now.",
    "opened_during_call": "You opened this app while already on a call.",
    "control_x_call": "Someone on this call may be able to see or control your screen.",
    "remote_access_app": "A remote-access app is running. It can see this screen.",
    "screen_share": "Your screen is being shared right now.",
    "paste_into_payee": "The payment details were pasted, not typed.",
    "rushed_entry": "The amount was entered much faster than you usually type.",
    "started_from_link": "This payment was started from a link sent in another app.",
    "qr_from_image": "This QR code was read from a saved picture, not scanned with the camera.",
    "payee_trusted": "You have paid this person regularly before.",
    "scheduled_payment": "This is one of your recurring payments.",
    "voice_synth_x_call": "The voice on this call may be artificially generated.",
    "doc_deepfake": "A document you received may have been altered.",
}

HI = {
    "is_new_payee": "आपने पहले कभी इस व्यक्ति को पैसे नहीं भेजे हैं।",
    "payee_age_lt_1d": "यह खाता पिछले 24 घंटों में बनाया गया है।",
    "payee_age_lt_7d": "यह खाता पिछले हफ़्ते बनाया गया है।",
    "amount_z_gt_3": "यह आपके सामान्य भुगतान से काफ़ी बड़ा है।",
    "amount_z_gt_5": "यह आपके सामान्य भुगतान से बहुत ज़्यादा बड़ा है।",
    "balance_drain_gt_50pct": "इससे आपका आधे से ज़्यादा बैलेंस चला जाएगा।",
    "velocity_1h_gt_3": "पिछले एक घंटे में कई भुगतान हो चुके हैं।",
    "is_collect_request": "यह पैसे की माँग है। PIN डालने पर पैसे जाएँगे, आएँगे नहीं।",
    "odd_hour": "यह भुगतान आपके लिए असामान्य समय पर हो रहा है।",
    "payee_fan_in_1h_gt_5": "पिछले एक घंटे में कई अलग-अलग लोगों ने इस खाते में पैसे भेजे हैं।",
    "payee_fri_very_high": "इस खाते से जुड़ा मोबाइल नंबर बहुत ज़्यादा धोखाधड़ी जोखिम वाला चिह्नित है।",
    "payee_fri_high": "इस खाते से जुड़ा मोबाइल नंबर ज़्यादा धोखाधड़ी जोखिम वाला चिह्नित है।",
    "payee_fri_medium": "इस खाते से जुड़े मोबाइल नंबर को धोखाधड़ी जोखिम के लिए चिह्नित किया गया है।",
    "payee_in_suspect_registry": "यह खाता पहले की धोखाधड़ी शिकायतों में दर्ज है।",
    "name_mismatch": "बैंक में इस खाते का नाम वह नहीं है जो आपको दिखाया गया है।",
    "call_active": "आप अभी कॉल पर हैं।",
    "opened_during_call": "आपने यह ऐप कॉल के दौरान खोला है।",
    "control_x_call": "इस कॉल पर कोई आपकी स्क्रीन देख या चला सकता है।",
    "remote_access_app": "एक रिमोट-एक्सेस ऐप चल रहा है। वह यह स्क्रीन देख सकता है।",
    "screen_share": "आपकी स्क्रीन अभी साझा की जा रही है।",
    "paste_into_payee": "भुगतान का विवरण टाइप नहीं, पेस्ट किया गया है।",
    "rushed_entry": "राशि आपकी सामान्य गति से कहीं तेज़ी से डाली गई।",
    "started_from_link": "यह भुगतान किसी दूसरे ऐप में भेजे गए लिंक से शुरू हुआ है।",
    "qr_from_image": "यह QR कोड कैमरे से नहीं, सेव की गई तस्वीर से पढ़ा गया है।",
    "payee_trusted": "आप इस व्यक्ति को नियमित रूप से भुगतान करते रहे हैं।",
    "scheduled_payment": "यह आपके नियमित भुगतानों में से एक है।",
    "voice_synth_x_call": "इस कॉल की आवाज़ कृत्रिम रूप से बनाई गई हो सकती है।",
    "doc_deepfake": "आपको मिला दस्तावेज़ बदला हुआ हो सकता है।",
}

# The headline question for a Tier 1 nudge. One reason -> one question.
# Never a list. Asha answers one thing or nothing.
NUDGE_QUESTION = {
    "qr_from_image": "Scanning a QR code always SENDS money. Did you mean to send {amount}?",
    "is_collect_request": "Did you mean to SEND {amount}?",
    "started_from_link": "Did someone send you this link and ask you to pay?",
    "control_x_call": "Did someone on this call ask you to share your screen?",
    "opened_during_call": "Is someone on this call telling you to make this payment?",
    "remote_access_app": "Did someone ask you to install an app to fix something?",
    "screen_share": "Did someone ask you to share your screen?",
    "payee_in_suspect_registry": "This account has fraud complaints against it. Do you know this person?",
    "payee_fri_very_high": "Do you know this recipient personally?",
    "payee_fri_high": "Do you know this recipient personally?",
    "name_mismatch": "Is the name the bank shows the person you meant to pay?",
    "payee_age_lt_1d": "Have you met or spoken to this person outside this payment?",
    "is_new_payee": "Do you know this recipient personally?",
    "rushed_entry": "Is anyone telling you to hurry right now?",
    "balance_drain_gt_50pct": "Did you mean to send this much?",
    "amount_z_gt_3": "This is much more than you usually send. Did you mean to send {amount}?",
    "amount_z_gt_5": "This is far more than you usually send. Did you mean to send {amount}?",
    "voice_synth_x_call": "Is the person on this call someone you know personally?",
}

DEFAULT_QUESTION = "Did you start this payment yourself?"

# Every question is also asked in Hindi. The card shows both and speaks
# the one in her language.
NUDGE_QUESTION_HI = {
    "qr_from_image": "QR कोड स्कैन करने से पैसा हमेशा जाता है। क्या आप {amount} भेजना चाहते थे?",
    "is_collect_request": "क्या आप {amount} भेजना चाहते थे?",
    "started_from_link": "क्या किसी ने आपको यह लिंक भेजकर भुगतान करने को कहा है?",
    "control_x_call": "क्या इस कॉल पर किसी ने आपसे स्क्रीन साझा करने को कहा है?",
    "opened_during_call": "क्या इस कॉल पर कोई आपसे यह भुगतान करने को कह रहा है?",
    "remote_access_app": "क्या किसी ने कुछ ठीक करने के लिए आपसे कोई ऐप इंस्टॉल करवाया है?",
    "screen_share": "क्या किसी ने आपसे अपनी स्क्रीन साझा करने को कहा है?",
    "payee_in_suspect_registry": "इस खाते के खिलाफ़ धोखाधड़ी की शिकायतें हैं। क्या आप इस व्यक्ति को जानते हैं?",
    "payee_fri_very_high": "क्या आप इस व्यक्ति को निजी तौर पर जानते हैं?",
    "payee_fri_high": "क्या आप इस व्यक्ति को निजी तौर पर जानते हैं?",
    "name_mismatch": "क्या बैंक में दिखा नाम उसी का है जिसे आप भुगतान करना चाहते थे?",
    "payee_age_lt_1d": "क्या आप इस भुगतान के अलावा इस व्यक्ति से कभी मिले हैं या बात की है?",
    "is_new_payee": "क्या आप इस व्यक्ति को निजी तौर पर जानते हैं?",
    "rushed_entry": "क्या कोई आपसे अभी जल्दी करने को कह रहा है?",
    "balance_drain_gt_50pct": "क्या आप सच में इतनी राशि भेजना चाहते थे?",
    "amount_z_gt_3": "यह आपके सामान्य भुगतान से काफ़ी ज़्यादा है। क्या आप {amount} भेजना चाहते थे?",
    "amount_z_gt_5": "यह आपके सामान्य भुगतान से बहुत ज़्यादा है। क्या आप {amount} भेजना चाहते थे?",
    "voice_synth_x_call": "क्या इस कॉल पर बात करने वाले को आप निजी तौर पर जानते हैं?",
}

DEFAULT_QUESTION_HI = "क्या यह भुगतान आपने खुद शुरू किया है?"


def explain(signal: str, req: dict | None = None, lang: str = "en") -> str:
    table = HI if lang == "hi" else EN
    return table.get(signal, signal.replace("_", " "))


def nudge_question(signal: str, amount: float | None = None, lang: str = "en") -> str:
    if lang == "hi":
        q = NUDGE_QUESTION_HI.get(signal, DEFAULT_QUESTION_HI)
        money = f"₹{amount:,.0f}" if amount else "यह राशि"
    else:
        q = NUDGE_QUESTION.get(signal, DEFAULT_QUESTION)
        money = f"Rs {amount:,.0f}" if amount else "this amount"
    if "{amount}" in q:
        q = q.format(amount=money)
    return q
