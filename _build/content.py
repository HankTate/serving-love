# Page content for serving.love. Copy rewritten from the live site (read 2026-12-14) with em dashes removed.
FORMS = {
    "contact": ("CpTsujZefwf3zVDimdDe", "CONTACT Form", 2800),
    "love-challenge-signup": ("8e1kEAET9ibHI8xi0Xgo", "LOVE CHALLENGE Signup", 700),
    "speaking-request": ("CN9Q95mpXgRaZ7M7yfXh", "Speaking Request", 1374),
    "discovering-joy-request": ("0tVXUK8wKO6EilqbjQMJ", "Discovering JOY Request", 879),
    "order-slfj": ("K49mQOmYyi09cPTCEMbf", "Order SLFJ", 650),
}

PDF = "/assets/pdf/"
IMG = "/assets/img/"


def btn(text, href, cls="btn"):
    ext = href.startswith("http")
    tgt = ' target="_blank" rel="noopener"' if ext else ""
    return f'<a class="{cls}" href="{href}"{tgt}>{text}</a>'


def img(file, alt, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{IMG}{file}" alt="{alt}" loading="lazy" decoding="async">'


def hero(label, h1, lead, extra="", sub=""):
    s = f'<p class="sub">{sub}</p>' if sub else ""
    return f'''<section class="hero"><div class="wrap">
<p class="label">{label}</p><h1>{h1}</h1>{s}<p class="lead">{lead}</p>{extra}
</div></section>'''


def quotes(items, cls="quotes"):
    return f'<div class="{cls}">' + "".join(
        f'<figure class="q"><blockquote>{q}</blockquote><figcaption>{n}</figcaption></figure>' for q, n in items) + "</div>"


def stats(items):
    return '<div class="stats">' + "".join(
        f'<div><b>{n}</b><span>{l}</span>{f"<small>{d}</small>" if d else ""}</div>' for n, l, d in items) + "</div>"


def facts(items):
    return '<dl class="facts">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in items) + "</dl>"


def steps(items):
    return '<ol class="steps">' + "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in items) + "</ol>"


def crisis(text):
    return f'<aside class="crisis" role="note"><h3>If you are struggling right now</h3><p>{text}</p></aside>'


def form(slug):
    fid, name, h = FORMS[slug]
    return f'''<div class="formbox"><iframe src="https://link.pfnls.com/widget/form/{fid}" style="width:100%;height:{h}px;border:none;border-radius:8px" id="inline-{fid}" data-layout="{{'id':'INLINE'}}" data-trigger-type="alwaysShow" data-trigger-value="" data-activation-type="alwaysActivated" data-activation-value="" data-deactivation-type="neverDeactivate" data-deactivation-value="" data-form-name="{name}" data-height="{h}" data-layout-iframe-id="inline-{fid}" data-form-id="{fid}" title="{name}"></iframe></div>
<script src="https://link.pfnls.com/js/form_embed.js" defer></script>'''


CLIENTS = [("blockbuster-125.png", "Blockbuster"), ("Texas-AM-125.jpg", "Texas A&amp;M University"), ("DR-Horton-125.jpg", "D.R. Horton"),
           ("marathon-oil-125.jpg", "Marathon Oil"), ("Department-of-Energy-125.jpg", "U.S. Department of Energy"), ("BELL-125.jpg", "Bell"),
           ("GE-125.jpg", "General Electric"), ("Texas-Commerce-Bank-125.png", "Texas Commerce Bank"), ("thomson-media-logo-125.jpg", "Thomson Media"),
           ("IBM-125.jpg", "IBM"), ("Anadarko-125.jpg", "Anadarko Petroleum"), ("HoustonISD-125.png", "Houston Independent School District"),
           ("Motorola-125.jpg", "Motorola"), ("BJ-Services-125.jpg", "BJ Services"), ("Gulf-States-Toyota-125.png", "Gulf States Toyota"),
           ("Deloitte-Touche-125.jpg", "Deloitte &amp; Touche"), ("Lotus-Software-110.jpg", "Lotus Software"), ("CSI-125.png", "CSi, Creating Satisfied Clients")]


def clients():
    return '<p class="label">Selected clients</p><div class="logos">' + "".join(img(f, a, "logo") for f, a in CLIENTS) + "</div>"


TRACK = stats([("250+", "Workshops delivered", ""), ("25,000+", "Attendees trained", ""), ("30", "Years of training", ""), ("40+", "Radio &amp; TV interviews", "")])

WEIDNER = ("“Having watched Hank deliver more than 200 workshops during a 30-year period, his consistent quality and phenomenal impact are simply unmatched. If you are looking for a speaker who is fantastic, truly gifted, and guaranteed to deliver meaningful, memorable, and motivating content, look no further than Hank.”", "Jonathan Weidner, SETHSA")

CRISIS_TXT = "If you or someone you love is in crisis, please reach out for immediate help. In the US, call or text <strong>988</strong> to reach the Suicide &amp; Crisis Lifeline, any time, day or night. You are not the only one who is hurting."

PAGES = []


def page(slug, title, desc, body, nav=None, schema=None, noindex=False):
    PAGES.append(dict(slug=slug, title=title, desc=desc, body=body, nav=nav, schema=schema or [], noindex=noindex))


# ---------------- HOME ----------------
page("", "Serving.LOVE | Intentional Lovingkindness, Love Challenges &amp; Joy",
     "Serving.LOVE helps people practice intentional lovingkindness through practical Love Challenges, stories, encouragement, workshops, and the book Serving.LOVE Finding JOY.",
     f'''<section class="hero home"><div class="wrap split">
<div><p class="label">Broken hearts loving on broken hearts</p>
<h1>Intentional Lovingkindness That Helps You Find Joy</h1>
<p class="sub">Where caring is the strategy.</p>
<p class="lead">Lovingkindness isn't a feeling you wait for. It's a decision you make, and it returns joy to the one who gives it. Serving.LOVE teaches ordinary people to love others on purpose, one challenge at a time.</p>
<p class="actions">{btn("Take this week's Love Challenge", "/love-challenge/")}</p></div>
<div class="hero-side">{img("ServingLOVE-Logo-light-v2-fonts-trns-1000w_webp.webp", "Serving.LOVE logo", "herologo")}
<div class="bigstat"><b>80</b><span>Love Challenges</span><small>Practical, doable ways to show love, care, and compassion, starting today.</small></div></div>
</div></section>
<section class="band quote-band"><div class="wrap"><p class="pull">“Intentional lovingkindness returns joy to the giver.”</p></div></section>
<section class="band"><div class="wrap split">
<div><p class="label">The problem we're solving</p>
<h2>Most people want to love others well. Very few know where to start.</h2>
<p>Self-centeredness, busyness, and the plain fear of doing it wrong keep good people on the sidelines. So the neighbor goes ungreeted. The grieving friend goes uncalled. The hurting kid in the back row stays invisible.</p>
<p>Serving.LOVE removes the guesswork. We teach caring as a practice: specific, repeatable, and small enough to start this afternoon. The most common response we hear is four words long: “I can do that!”</p></div>
<div class="photos">{img("hero-home.webp", "Family and friends of different generations embracing outdoors.")}{img("sl_wheelchair_08.webp", "Two men laughing together outdoors, one using a wheelchair.")}</div>
</div></section>
<section class="band alt"><div class="wrap">
<p class="label">Choose your path</p><h2>Three ways in</h2>
<p class="intro">Whether you're one person wanting to live differently, a leader carrying hurting people, or an organization trying to build a culture of care, there's a door for you.</p>
<div class="cards">
<article class="card"><p class="label">For individuals</p><h3>The Love Challenge</h3><p>A weekly, one-idea challenge delivered to your inbox. Read it in a minute, do it in a day, feel it for a week. Backed by the 80 challenges in the book.</p><a class="more" href="/love-challenge/">Start this week →</a></article>
<article class="card"><p class="label">For leaders &amp; counselors</p><h3>Discovering Joy</h3><p>A one-hour workshop that lets a room of hurting youth or adults discover, anonymously and safely, that they are not the only one who's broken.</p><a class="more" href="/discovering-joy/">See how it works →</a></article>
<article class="card"><p class="label">For organizations</p><h3>Pennies for Praise</h3><p>Our flagship workplace workshop. Teams learn to notice and name each other's good work on purpose, and morale, retention, and trust follow.</p><a class="more" href="/pennies-for-praise/">Bring it to your team →</a></article>
</div></div></section>
<section class="band dark"><div class="wrap split">
<div><p class="label">The book</p><h2>Serving.LOVE Finding JOY</h2>
<p>Hank Tate's practical guide to discovering more joy in your life, built around 80 Love Challenges organized by the people already in your life: strangers, friends, family, your kids, your parents, your spouse.</p>
<p>It is not a book about feeling more love. It's a book about doing more love, and the joy that comes back.</p>
<p class="actions">{btn("Order the Book", "/order-slfj/")}</p></div>
<div class="center">{img("SLFJ-Cover-v21-MedQ-FRONT-COVER-scaled.webp", "Serving.LOVE Finding JOY book cover", "cover")}</div>
</div></section>
<section class="band"><div class="wrap">
<p class="label">What it looks like in practice</p><h2>A sample of the 80</h2>
<div class="cards four">
<article class="card"><p class="num">Challenge 2</p><h3>Smile</h3><p>The lowest-cost act of love there is, and the one most consistently skipped.</p></article>
<article class="card"><p class="num">Challenge 18</p><h3>Ask “How are you doing?”</h3><p>Then stay for the answer. Most people are never actually asked.</p></article>
<article class="card"><p class="num">Challenge 13</p><h3>Be there in their pain</h3><p>You don't have to fix it. You have to not leave.</p></article>
<article class="card"><p class="num">Challenge 5</p><h3>Tell them their impact</h3><p>Say out loud what someone changed in your life. They almost certainly don't know.</p></article>
</div></div></section>
<section class="band quote-band"><div class="wrap"><p class="pull">“Let us not love in word or talk but in deed and in truth.”</p><p class="cite">1 John 3:18</p></div></section>
<section class="band alt"><div class="wrap">
<p class="label">In their words</p><h2>What people say about Hank</h2>
{quotes([("“Hank “Pops” Tate is one of the rare ones who actually shows love. His love is active and real. He enthusiastically gives his time, attention, and even money he probably can't spare, to whomever may be in need.”", "Carlos Valera"),
         ("“Hank Tate is a “Walking Hug” who loves to love others. He walks up to a stranger, greets them, and makes them a friend.”", "Thomas Mangam"),
         ("“He offers unconditional love. He is unconditional with his belongings. He is unconditional with his valuable time. I'm proud to call him my Dad.”", "Mohammad")])}
<p class="actions">{btn("Read more reviews", "/reviews/", "btn ghost")}</p></div></section>
<section class="band dark cta"><div class="wrap">
<p class="label">Free, weekly, one minute to read</p><h2>Get the Love Challenge</h2>
<p>One intentional act of lovingkindness, every week. No fluff, no guilt, no long emails. Just something you can actually do.</p>
<p class="actions">{btn("Send me the challenge", "/love-challenge-signup/")}</p></div></section>''', nav="Home")

# ---------------- ABOUT ----------------
page("about-hank-tate", "Hank Tate | Author, Speaker &amp; Founder of Serving.LOVE",
     "Meet Hank Tate, founder of Serving.LOVE, author of Serving.LOVE Finding JOY, and speaker helping organizations build cultures of caring.",
     hero("About the founder", "Hank Tate", "“This is the calling that God has directed me to pursue.”") + f'''
<section class="band"><div class="wrap split">
<div>{img("Hank-about-1.webp", "Hank Tate", "portrait")}</div>
<div><p class="label">My story</p><h2>It started on the floor of a jail cell.</h2>
<p>For years I felt like a social failure. Rejection through school led me to a life of self-medication, trying desperately to hide brokenness I'd carried a long time.</p>
<p>One night, lying on the floor of a jail cell, I finally faced it: I could only find freedom by stopping my attempts to hide, and getting help. I walked out of that cell with a desire to be vulnerable with people.</p>
<p>That vulnerability was painful, and healing. It exposed me to judgment, but I was amazed at how many people respected me more for being honest about my failures. The more openly I shared, the more it opened other people's hearts. It also revealed a world of people just as broken as I was.</p>
<p>I became passionate about loving people, especially hurting people, which, it turns out, is everyone. Learning to love others became my life's passion, and it has been a healing balm to my own brokenness. I also discovered unexpected JOY.</p></div>
</div></section>
<section class="band alt"><div class="wrap">
<p class="label">Professional background</p><h2>Fifty years of leadership, long before this calling.</h2>
<p class="intro">Long before Serving.LOVE, Hank spent decades leading teams, advising executives, and speaking to rooms of every size. That experience now shapes how he teaches people to care on purpose.</p>
{stats([("50+", "Years of leadership", "Guiding teams, boards, and ministries."), ("250+", "Workshops led", "Built and taught from the ground up."), ("25,000+", "Attendees reached", "Across churches, companies, and campuses.")])}
<div class="split"><ul class="checks">
<li>Founder of six companies or non-profits</li><li>Served on 11 corporate or non-profit Boards</li><li>Speaking throughout the U.S., Canada, and Mexico</li><li>Fortune 1000, nonprofit, education, and government experience</li><li>Author of Serving.LOVE Finding JOY</li></ul>
<div class="center">{img("RHM-Logotype-v4-w-Font-trns1000.png", "Hank Tate Right Hand Man logo", "rhm")}<p><a class="more" href="https://righthandman.me" target="_blank" rel="noopener">Professional background → RightHandMan.me</a></p></div></div>
</div></section>
<section class="band"><div class="wrap">
<p class="label">Framily</p><h2>“Friends that are family.”</h2>
<p class="intro">In 1999, a close friend of my wife Jeannie asked us a question that redirected our lives: “My mom and dad died when I was young. Will you be my mom and dad?” We said yes. We've been saying yes ever since.</p>
{stats([("30+", "Add-On sons &amp; daughters", "Not adopted on paper. Adopted by heart."), ("40+", "Add-On grandkids", "And great-grandkids, and counting."), ("14", "Nationalities", "Our Framily spans the world."), ("80", "Love Challenges", "Everything we learned, made repeatable.")])}
</div></section>
<section class="band dark"><div class="wrap split">
<div><p class="pull">“It's like we hear God say, I trust you to heal hearts. Here's another one. Love this one too.”</p><p class="cite">Hank Tate</p></div>
<div>{img("God_Family_Dinner-2015-05-31__013-scaled.jpg", "18 of Hank Tate's large Framily", "wide")}</div>
</div></section>
<section class="band alt"><div class="wrap">
<p class="label">In their words</p><h2>What people say</h2>
{quotes([("“There are people who walk through difficult valleys and their whole being radiates something not indicative of their circumstances. That's Hank. If you are looking to unlock something that will bring about real joy in your life, you will want to keep reading.”", "Charlie Pomeroy"),
         ("“Hank is a man greatly endowed with the friendship gene: the gene that reciprocates, is faithful, honest, and keeps a long-term commitment. Hank is a caring connector who enters in to assist in whatever life brings along.”", "John Mills"),
         ("“Hank is a man who has a heart to help others. He is one of those people who will love you for who you are and not what you have done. Hank is a man of genuine hospitality.”", "Daniel Ales"),
         ("“The word which best describes Hank Tate for me would be ‘unconditional.’ He offers unconditional love. He is unconditional with his belongings. He is unconditional with his valuable time. I'm proud to call him my Dad.”", "Mohammad"),
         ("“Hank has such a huge capacity of showing Christ-like love to all whom he encounters. His non-judgmental nature draws you in. Hank lives his life giving love, acceptance, and compassion to all who are lucky enough to have their life cross paths with his.”", "Gwendolyn Wright"),
         ("“Pops, you make my mind explode with the compassionate way you love everyone and make us feel like a million dollars!”", "Sarah Painter")])}
</div></section>
<section class="band dark cta"><div class="wrap"><h2>Want Hank to speak to your group?</h2>
<p>Churches, schools, nonprofits, and companies. One hour that people talk about for months.</p>
<p class="actions">{btn("Speaking &amp; Workshops", "/speaking-workshops/")}</p></div></section>''', nav="About")

# ---------------- THE BOOK ----------------
CATS = [("General", "19", "Be intentional &amp; purposeful · Smile · Express gratitude · Sacrificial time · Be available · Listen · Generosity · Hospitality · Compassion"),
        ("Strangers", "10", "Smile · Say “Hi!” · Say “Thank you” · Call by name · Tipping · Courtesy · Fist bump · Allow others to help you"),
        ("Friends &amp; Family", "15", "Forgiveness · “I love you” · Write a thank-you · Speak praise · Tell them their impact · Be real, share your story · Text them · Call them"),
        ("Children (not yours)", "5", "Talk to them · Get on their level · Appropriate touch · Speak praise"),
        ("Your kids &amp; grandkids", "12", "Speak love · Cheering · Reading aloud · Teach things · Honor accomplishments · Make memories · Road trips · Go on dates"),
        ("Child discipline", "7", "Love + discipline · Don't punish for new things · Celebrate failure · Never discipline a group"),
        ("Your spouse", "5", "“I love you” · Touch · Dates · Help with chores · Protect their schedule"),
        ("Caring for parents", "4", "Communication · Seeing them · Share the grandkids · Care"),
        ("Group serving", "", "Volunteer alongside others who are serving and loving people. Joy multiplies in company.")]
page("the-book", "Serving.LOVE Finding JOY by Hank Tate | 80 Love Challenges",
     "Discover Serving.LOVE Finding JOY by Hank Tate, a practical guide with 80 Love Challenges designed to help you show intentional lovingkindness and find more joy.",
     hero("The book", "Serving.LOVE Finding JOY", "A practical guide to discovering more joy in your life, built on 80 Love Challenges you can start today.") + f'''
<section class="band"><div class="wrap split">
<div class="center">{img("SLFJ-Cover-v21-MedQ-FRONT-COVER-scaled.webp", "Serving.LOVE Finding JOY book cover", "cover")}</div>
<div><p class="label">Why this book exists</p><h2>Loving people on purpose brings joy to the one doing it.</h2>
<p>That's not a theory. It's what Hank and Jeannie Tate discovered over decades of opening their home, their calendar, and their hearts to people who were hurting.</p>
<p>This book hands you that discovery in a form you can use. Eighty specific challenges, organized by the people already in your life: strangers, friends, family, your kids, your parents, your spouse. Each one small enough to try today.</p>
<p>It also shares the source of that love: God's love, and the gift of Jesus.</p>
<p class="actions">{btn("Get the Book", "/order-slfj/")}</p></div>
</div></section>
<section class="band alt"><div class="wrap">
<p class="label">Inside</p><h2>What's in it</h2>
{steps([("Why I wrote this book", "Hank's story: the jail cell, the vulnerability, and the discovery that changed everything."),
        ("The 80 Love Challenges", "Nine categories covering every relationship you already have. Practical, specific, doable."),
        ("Where the joy comes from", "The Scripture and the source behind it, and how God redeems pain into a blessing for others.")])}
</div></section>
<section class="band"><div class="wrap">
<p class="label">The nine categories</p><h2>Every relationship you already have</h2>
<div class="cards three">''' + "".join(f'<article class="card"><h3>{n}{f" <span class=count>{c}</span>" if c else ""}</h3><p>{t}</p></article>' for n, c, t in CATS) + f'''</div>
</div></section>
<section class="band dark cta"><div class="wrap"><p class="pull">“If you can read, his life is a book. The next best thing is to read his book.”</p><p class="cite">Thomas Mangam</p>
<p class="actions">{btn("Order your copy", "/order-slfj/")}</p></div></section>''', nav="The Book",
     schema=[{"@type": "Book", "name": "Serving.LOVE Finding JOY", "author": {"@type": "Person", "name": "Hank Tate"},
              "description": "A practical guide to discovering more joy in your life, built on 80 Love Challenges.",
              "image": "https://serving.love/assets/img/SLFJ-Cover-v21-MedQ-FRONT-COVER-scaled.webp",
              "url": "https://serving.love/the-book/", "publisher": {"@type": "Organization", "name": "Educational Support Foundation"}}])

# ---------------- REVIEWS ----------------
REVIEWS = [("“There are people who walk through difficult valleys and their whole being radiates something not indicative of their circumstances. That's Hank. If you are looking to unlock something that will bring about real joy in your life, then you will want to keep reading.”", "Charlie Pomeroy"),
           ("“Hank “Pops” Tate is one of the rare ones who actually shows love. His love is active and real. He enthusiastically gives his time, attention, and even money he probably can't spare, to whomever may be in need.”", "Carlos Valera"),
           ("“Hank is a caring connector who enters in to assist in whatever life brings along. Hank is a blessing, and a good friend indeed.”", "John Mills"),
           ("“Hank is a man who has a heart to help others. He is one of those people who will love you for who you are and not what you have done.”", "Daniel Ales"),
           ("“Hank Tate is a caring and passionate person. He loves fiercely and intentionally.”", "Katherine Mooney"),
           ("“He offers unconditional love. He is unconditional with his belongings. He is unconditional with his valuable time. Because of all the above, I'm proud to call him my Dad.”", "Mohammad"),
           ("“Hank's non-judgmental nature draws you in. Should I have a complex situation that needs dealing with, Hank is my puzzle solver. His example encourages me to plant more joy in my heart.”", "Gwendolyn Wright"),
           ("“He walks up to a stranger, greets them, and makes them a friend. If you can read, his life is a book. The next best thing is to read his book.”", "Thomas Mangam"),
           ("“Pops, you make my mind explode with the compassionate way you love everyone and make us feel like a million dollars!”", "Sarah Painter")]
page("reviews", "Serving.LOVE Finding JOY Reviews &amp; Hank Tate Testimonials",
     "Read reviews of Serving.LOVE Finding JOY and testimonials about Hank Tate's impact as an author, speaker, encourager, and advocate for intentional caring.",
     hero("Reviews", "Reviews &amp; testimonials", "What readers, leaders, and Framily say about the book and the movement.") + f'''
<section class="band alt"><div class="wrap center narrow"><h2>Read the book? Say so.</h2>
<p>Reviews are how a small nonprofit reaches the next hurting person. It takes two minutes.</p>
<p class="actions">{btn("Leave a review on Facebook", "https://www.facebook.com/groups/servinglovecommunity")}</p></div></section>
<section class="band"><div class="wrap">{quotes(REVIEWS, "quotes masonry")}</div></section>''', nav="Reviews")

# ---------------- LOVE CHALLENGE ----------------
ARCHIVE = [("Strangers · Challenge 04", "Call people by name", "The barista wears a name tag. The delivery driver signed the slip. Using someone's name is the cheapest way on earth to tell a stranger they are not scenery."),
           ("Friends &amp; Family · Challenge 05", "Tell them their impact on your life", "Someone shaped you and has no idea. This week, tell one person exactly what they changed: specifically, out loud, with no hedging."),
           ("General · Challenge 13", "Be there in their pain", "You do not have to fix it. You do not have to know what to say. You have to not leave. Here's what showing up actually looks like."),
           ("Your kids &amp; grandkids · Challenge 08", "Make memories on purpose", "Kids don't remember the average Tuesday. Build one thing this month they'll still describe in twenty years."),
           ("General · Challenge 12", "Listening is emotional attention", "Most of us listen for our turn to talk. There's a different way, and it costs nothing but the discomfort of silence."),
           ("Strangers · Challenge 10", "Help the homeless", "The hardest one on the list, and the one that changes you fastest. Start with eye contact and a name.")]
page("love-challenge", "Weekly Love Challenge | Practical Acts of Kindness | Serving.LOVE",
     "Join the weekly Serving.LOVE Challenge for one simple, practical act of lovingkindness you can read in a minute, do in a day, and feel for a week.",
     hero("Love Challenge", "The Love Challenge", "One intentional act of lovingkindness, every week. Read it in a minute. Do it today.") + f'''
<section class="band"><div class="wrap split">
<div><p class="label">This week</p><h2>Challenge 18. Ask “How are you doing?”</h2>
<p>Then stay for the answer. Most people move through an entire week without one person genuinely asking, and without one person waiting long enough to hear the real reply.</p>
<p><strong>Your challenge this week:</strong> ask three people, and count silently to five before you say anything back.</p>
<p class="actions">{btn("Read a full challenge from the book", PDF + "THE-LOVE-CHALLENGE-18.pdf", "btn ghost dl")}</p></div>
<div class="photos">{img("sl_note_1.webp", "Notes of Encouragement")}{img("sl_groceries_4.webp", "Buying groceries for someone in need")}</div>
</div></section>
<section class="band dark cta"><div class="wrap"><p class="label">Free, weekly, one minute to read</p><h2>Never miss a challenge</h2>
<p>One intentional act of lovingkindness, every week. No fluff, no guilt, no long emails. Just something you can actually do.</p>
<p class="actions">{btn("Join the LOVE CHALLENGE", "/love-challenge-signup/")}</p></div></section>
<section class="band alt"><div class="wrap"><p class="label">The archive</p><h2>Recent challenges</h2>
<div class="cards three">''' + "".join(f'<article class="card"><p class="num">{a}</p><h3>{b}</h3><p>{c}</p></article>' for a, b, c in ARCHIVE) + f'''</div>
<p class="actions">{btn("Download a list of ALL the Challenges", PDF + "SLFJ-Love-Challenge-List.pdf", "btn dl")}</p></div></section>''', nav="Love Challenge")

# ---------------- DISCOVERING JOY ----------------
page("discovering-joy", "Discovering Joy | Helping Hurting Youth &amp; Adults Feel Less Alone",
     "Discovering Joy helps hurting youth and adults recognize they are not alone through guided discussion, encouragement, caring relationships, and practical support.",
     hero("A program of Serving.LOVE", "Discovering Joy", "Equipping leaders to have a healing, empowering impact on hurting youth and adults.") + f'''
<section class="band"><div class="wrap split">
<div><p class="label">Why it matters</p><h2>The people in your room are hurting, and you can't see it.</h2>
<p>Emotional pain. Addiction. Suicidal thinking. If you stood in front of a youth group and asked everyone who has ever felt rejected to stand up, almost no one would. They're embarrassed. They don't want anyone to know.</p>
<p>Discovering Joy trains leaders to break that silence safely, leading people to the realization that everyone around them is also broken. That realization can reduce the sense of isolation and open the door to conversation and appropriate support.</p></div>
<div>{img("Discovering-JOY-750.png", "Discovering JOY logo", "djlogo")}
<div class="bigstat light"><b>2nd</b><span>Leading cause of death, ages 10 to 24</span><small>Suicide is the second leading cause of death among young people aged 10 to 24 in the United States. Youth and young adults account for 13% of all suicides. Source: <a href="https://www.cdc.gov/suicide/facts/data.html" target="_blank" rel="noopener">CDC Suicide Prevention</a></small></div></div>
</div></section>
<section class="band alt"><div class="wrap">
<p class="label">The tool</p><h2>“Where Are You Hurting?”</h2>
<p class="intro">A single anonymous worksheet that lets a room discover, in about fifteen minutes, that no one in it is alone.</p>
<div class="split"><div>{steps([("Hand it out, folded", "Every person gets the Where Are You Hurting? worksheet and a pencil. They are told it's anonymous, and not to let anyone else see what they mark."),
        ("Mark what's real", "Read each question. If it's true in your life, mark YES. Refold, fold in half twice, drop it in the bucket for your row."),
        ("Mix and redraw", "The buckets are mixed and redistributed around the room so no one can tell whose is whose. Each person picks one back at random from the new bucket for their row."),
        ("Stand up", "The leader reads the questions aloud. If the sheet in your hand has YES marked, please stand up. The first question is: “Have you ever felt rejected?” Almost the entire room stands."),
        ("“Oh my gosh, I'm not the only one.”", "In that moment, a person's entire view of their own brokenness shifts. For some it quiets suicidal thinking born of feeling like an all-alone failure. For most it gives emotional permission to finally talk to someone.")])}</div>
<div class="photos">{img("Discovering-JOY.webp", "Students in a gym taking the Where Are You Hurting? survey")}{img("WHERE-ARE-YOU-HURTING-Survey-SAMPLE-800.webp", "Where Are You Hurting? survey")}</div></div>
<p>There is no charge for the leader package that provides the resources to present Discovering JOY in your group. The list is flexible and can be edited. Choose to bring more JOY to your group through this and possibly save some lives.</p>
</div></section>
<section class="band dark"><div class="wrap narrow">
<p class="label">Part two</p><h2>Then we point to where joy actually comes from.</h2>
<p>After the worksheet, the leader closes the session by walking the group through four things:</p>
<ul class="checks light"><li>Why there is so much pain in the first place.</li><li>That God loves them exactly as they are, and Jesus died for them.</li><li>That God redeems suffering, growing us and preparing us to comfort others.</li><li>That showing care and compassion to others brings joy to the one doing the loving.</li></ul>
</div></section>
<section class="band"><div class="wrap"><p class="label">What leaders say</p><h2>Reactions from the field</h2>
{quotes([("“This is a grenade that would explode self-condemnation!”", "Ministry leader"), ("“This would give emotional permission to talk about their pain!”", "College director"), ("“This would save lives!”", "Professional counselor")])}
</div></section>
<section class="band alt"><div class="wrap narrow"><p class="label">Questions</p><h2>Common questions</h2>
<details open><summary>How long is the workshop?</summary><p>About one hour, including the worksheet exercise and the closing session. It can be longer. We have plans for 1 to 3 day retreats that go deeper into discovering JOY and learning better how to love others.</p></details>
<details><summary>Who is it for?</summary><p>Youth groups and adult groups alike. It's designed to be led by youth leaders, counselors, pastors, teachers, and anyone else responsible for a room of people carrying pain.</p></details>
<details><summary>Is it really anonymous?</summary><p>Yes, that's the whole design. Sheets are folded, mixed, and redrawn so no one can trace a sheet back to a person, including the leader.</p></details>
<details><summary>What do I get as a leader?</summary><p>Discovering Joy provides a complete content package to support leaders in presenting the workshop. Contact us to request it.</p></details>
</div></section>
<section class="band"><div class="wrap split">
<div class="card"><h2>Get the leader package!</h2><p>There is no charge for the leader package that provides the resources to present Discovering JOY in your group. The package includes recommended planning and instructions along with a .docx file of the questions that can be edited and printed. Bring more JOY to your group and possibly save some lives. Or request Hank Tate, the creator of Discovering JOY, to present the workshop or a retreat.</p>
<p class="actions">{btn("Request a leader package or discussion with Hank", "/discovering-joy-request/")}</p></div>
<div class="card"><h2>Discovering JOY Retreat</h2><p>A very effective way to present Discovering JOY in your group is to have a two or three-day retreat. The Discovering JOY Retreat Overview below shares the conceptual plan for an effective three day retreat. Hank can be available for presenting a retreat.</p>
<p class="actions">{btn("Discovering JOY Retreat Overview", PDF + "Discovering-JOY-Retreat-Overview.pdf", "btn ghost dl")}</p></div>
</div></section>''', nav="Discovering Joy")

# ---------------- SPEAKING ----------------
page("speaking-workshops", "Hank Tate Speaker | Workplace Culture, Caring &amp; Leadership Workshops",
     "Bring Hank Tate to your organization for keynotes and workshops on workplace culture, caring leadership, employee appreciation, collaboration, and intentional kindness.",
     f'''<section class="hero"><div class="wrap split">
<div><p class="label">Speaking</p><h1>Hank Tate Speaking and Workplace Culture Workshops</h1>
<p class="lead">Bring Hank to your group. One hour that people are still talking about months later.</p>
<p class="actions">{btn("Invite Hank to speak", "/speaking-request/")} {btn("Pennies for Praise", "/pennies-for-praise/", "btn ghost light")}</p></div>
<div>{img("Hank-on-stage-SL-audience.webp", "Hank presenting keynote", "wide")}</div></div></section>
<section class="band"><div class="wrap"><p class="label">Formats</p><h2>Three ways Hank shows up</h2>
<p class="intro">Same practical, story-driven style in a boardroom, a sanctuary, or a youth room.</p>
<div class="cards">
<article class="card"><p class="label">For businesses &amp; organizations</p><h3>Pennies for Praise</h3><p>The flagship workshop on employee recognition and workplace culture. It turns appreciation from a vague good intention into a daily, countable habit.</p><a class="more" href="/pennies-for-praise/">See the full program →</a></article>
<article class="card"><p class="label">For churches &amp; conferences</p><h3>Serving.LOVE keynote</h3><p>Hank's story and the core message: intentional lovingkindness returns joy to the giver. Built around the 80 Love Challenges.</p><a class="more" href="/speaking-request/">Check availability →</a></article>
<article class="card"><p class="label">For youth &amp; adult groups</p><h3>Discovering Joy Workshop</h3><p>The one-hour “Where Are You Hurting?” experience. Anonymous, safe, and unforgettable. Best for youth groups, campus ministries, recovery groups, and counseling settings.</p><a class="more" href="/discovering-joy/">How it works →</a></article>
</div></div></section>
<section class="band alt"><div class="wrap split">
<div><h2>Thirty years on a stage</h2>
<p>Hank Tate is the founder of Serving.LOVE and the author of Serving.LOVE Finding JOY. He has delivered over 250 workshops across the United States, Canada, and Mexico, reaching more than 25,000 attendees, with sessions presented to Fortune 1000 companies, universities, government agencies, and school districts.</p>
<p>Long before Serving.LOVE, he was teaching project management, leadership, and process improvement inside those same organizations. Same practical, story-driven style he brings to a sanctuary or a youth group today, just with a whiteboard and a Gantt chart.</p>
<p>Clients have included Thomson Media, D.R. Horton, the U.S. Department of Energy, Motorola, Bell Canada, Bell Mexico, BJ Services, General Electric, and CSi.</p></div>
<div class="card"><h3>The essentials</h3>{facts([("Formats", "Keynote, workshop, sermon"), ("Audiences", "Corporate, church, youth"), ("Delivery", "In person or virtual"), ("Reach", "US, Canada, and Mexico"), ("Track record", "250+ sessions, 25,000+ attendees"), ("Response time", "Usually within 1 to 2 days")])}</div>
</div>
<div class="wrap">{TRACK}{clients()}{quotes([WEIDNER])}</div></section>
<section class="band"><div class="wrap"><p class="label">Topics</p><h2>What Hank speaks on</h2>
<ul class="topics"><li>Intentional lovingkindness</li><li>Finding joy through serving</li><li>Vulnerability as leadership</li><li>Building a culture of appreciation</li><li>Youth pain &amp; suicide prevention</li><li>Framily: loving beyond bloodline</li></ul></div></section>
<section class="band alt"><div class="wrap"><p class="label">Watch &amp; download</p><h2>See it and take it with you</h2>
<p class="intro">Full-length workshop recordings on YouTube, plus Hank's most-requested handouts. Free, no email required.</p>
<div class="cards">
<article class="card">{img("little-red-wagon-cover.png", "The Little Red Wagon of Success cover", "thumb")}<p class="label">Free PDF</p><h3>The Little Red Wagon of Success</h3><p>Hank's four-wheel picture of success: Prepared, Diligent, Honest, and Serving. Built on Scripture and thirty years of watching what actually holds up. A favorite handout for youth groups and graduating seniors.</p>
<p class="actions">{btn("Download the PDF", PDF + "LITTLE-RED-WAGON.pdf", "btn dl")} {btn("Watch the talk", "https://slfj.me/LIttle-Red-Wagon-Video", "btn ghost")}</p></article>
<article class="card">{img("pennies-for-praise-cover.png", "Pennies for Praise abstract cover", "thumb")}<p class="label">For organizations</p><h3>Pennies for Praise keynote abstract</h3><p>Learning objectives, outcomes, formats, client list, and the downloadable one-sheet for your program committee, all on the program page.</p>
<p class="actions">{btn("Download abstract", PDF + "PENNIES-FOR-PRAISE-Abstract.pdf", "btn dl")} {btn("Download keynote description", PDF + "PENNIES-FOR-PRAISE-Keynote-Description.pdf", "btn ghost dl")}</p></article>
<article class="card"><p class="label">Video</p><h3>Homeschool &amp; family workshops on YouTube</h3><p>Recorded sessions for homeschool conferences. Watch free, share freely.</p>
<p class="actions">{btn("Homeschool videos", "https://www.youtube.com/@HankTate")}</p></article>
</div></div></section>
<section class="band dark cta"><div class="wrap"><p class="label">Get started</p><h2>Ready to talk about your event?</h2>
<p>Date, audience, size, and what you are hoping people walk away with. Hank replies personally, usually within a day or two.</p>
<p class="actions">{btn("Invite Hank to speak", "/speaking-request/")}</p></div></section>''', nav="Speaking &amp; Workshops",
     schema=[{"@type": "Person", "name": "Hank Tate", "jobTitle": "Author, speaker, founder of Serving.LOVE", "url": "https://serving.love/about-hank-tate/",
              "knowsAbout": ["Workplace culture", "Employee recognition", "Caring leadership", "Youth suicide prevention", "Intentional lovingkindness"]}])

# ---------------- PENNIES ----------------
page("pennies-for-praise", "Employee Recognition &amp; Workplace Culture Workshop | Pennies for Praise",
     "Pennies for Praise is Hank Tate's workplace culture workshop helping leaders and employees build stronger teams through recognition, caring, appreciation, and trust.",
     hero("For businesses &amp; organizations", "Pennies for Praise: Build a Culture of Caring and Employee Appreciation",
          "What if the smallest gesture could create the biggest impact? A keynote and workshop on employee recognition and workplace culture, built on a true story of an executive whose penny reward sparked unexpected celebration and loyalty.",
          f'<p class="actions">{btn("Request PENNIES FOR PRAISE", "/speaking-request/")}</p>{TRACK.replace("stats", "stats onred")}') + f'''
<section class="band"><div class="wrap split">
<div><h2>Success is built on caring</h2>
<p>Inspired by a true story of an executive who rewarded outstanding employee contributions with a simple penny, leading to celebration and rejoicing because the gesture symbolized genuine recognition and care, this session shows that praise and caring cost little but yield immense returns in loyalty, productivity, and joy.</p>
<p>Drawing from 250+ workshops delivered to over 25,000 attendees across the United States, Canada, and Mexico, including Fortune 1000 companies and more than 40 radio and TV interviews, Hank Tate shares practical strategies from leaders of successful companies. Attendees leave with actionable tools: morning micro-greetings, five-minute praise posts, Management by Walking Around, and Hank's Business Health Assessment framework.</p>
{quotes([("“True success is built on caring. When leaders demonstrate love, kindness, and compassion, they create environments where everyone wins, including the customers. An internal culture of caring creates a culture of caring for customers, and greater success for the company.”", "Hank Tate")])}</div>
<div>{img("Hank-on-stage-3.webp", "Hank Tate speaking on stage", "wide")}
<div class="card"><h3>The essentials</h3>{facts([("Formats", "Keynote or Breakout"), ("Keynote length", "50 Minutes"), ("Breakout length", "Half or Full Day"), ("Audience", "Leaders, whole teams, or both"), ("Delivered in", "US, Canada, and Mexico"), ("Track record", "250+ sessions, 25,000+ attendees")])}</div>
<div class="card row">{img("pennies-for-praise-cover.png", "Pennies for Praise abstract cover", "thumb")}<div><h3>Pennies for Praise keynote abstract</h3>
<p class="actions">{btn("Download the abstract", PDF + "PENNIES-FOR-PRAISE-Abstract.pdf", "btn dl")} {btn("Download the keynote description", PDF + "PENNIES-FOR-PRAISE-Keynote-Description.pdf", "btn ghost dl")}</p></div></div></div>
</div></section>
<section class="band alt"><div class="wrap"><p class="label">Learning objectives</p><h2>What your people will learn</h2>
<p class="intro">Five objectives, delivered as a keynote or as an interactive breakout session.</p>
{steps([("Discover the Power of Caring Leadership", "How leaders at Microsoft, Delta, and Starbucks used empathetic meetings, profit-sharing, and tuition support to build loyalty and resilience."),
        ("Implement Practical Recognition Systems", "Morning micro-greetings, five-minute praise posts, and Management by Walking Around: recognition your managers can start using tomorrow morning."),
        ("Identify Hidden Culture Killers", "Filtered data that never reaches the top, and the toll of narcissistic leadership, where self-focus quietly erodes culture."),
        ("Build a Culture of Joy and Service", "Shoulder-tap rescues and co-worker caring that build trust and joy, mirroring the Serving.LOVE healing principles."),
        ("Measure and Improve Workplace Health", "The Business Health Assessment uses anonymous surveys to uncover honest insight and improve employee and customer relationships.")])}
</div></section>
<section class="band"><div class="wrap"><p class="label">What changes</p><h2>What your team walks out with</h2>
<p class="intro">Participants leave with a physical, absurdly simple mechanism for noticing and naming good work on purpose, and with the understanding that caring is not soft. It is strategy. It changes how people show up, how long they stay, and how much they trust the person next to them.</p>
<div class="cards"><article class="card"><h3>A habit, not a poster</h3><p>Appreciation becomes something people actually do each day, not a value painted on a break-room wall.</p></article>
<article class="card"><h3>Language for it</h3><p>Specific, non-awkward ways to tell a colleague what they did and why it mattered.</p></article>
<article class="card"><h3>Trust that compounds</h3><p>Teams that notice each other take more risks, escalate problems earlier, and stay longer.</p></article></div>
<p class="pull small">“Caring is not the soft part of the business. It's the part everything else rests on, including success with customers!”</p></div></section>
<section class="band alt"><div class="wrap"><p class="label">Who it is for</p><h2>Two audiences, one culture</h2>
<p class="intro">Pennies for Praise is built to be delivered to a leadership team, to a whole workforce, or to both in sequence.</p>
<div class="split"><div class="card"><p class="label">For managers &amp; leaders</p><h3>Lead so people want to stay</h3><ul class="checks">
<li>Model empathy from the top, the way Satya Nadella built it into Microsoft's meetings</li><li>Share the reward: Delta's profit-sharing as a caring decision, not just a finance one</li><li>Invest in your people: Starbucks' tuition support and what it bought in loyalty</li><li>Management by Walking Around, done on purpose and on a schedule</li><li>Spot filtered data before it becomes a blind spot</li><li>Run the Business Health Assessment: anonymous surveys that surface honest insight</li></ul></div>
<div class="card"><p class="label">For employees &amp; co-workers</p><h3>Make the team worth showing up for</h3><ul class="checks">
<li>Morning micro-greetings: the thirty-second habit that changes a floor</li><li>Five-minute praise posts that name the work, not just the person</li><li>Shoulder-tap rescues: noticing the co-worker who is underwater and stepping in</li><li>Say what they did and why it mattered, without it being awkward</li><li>Build the trust that makes people escalate problems early instead of hiding them</li></ul></div></div>
</div></section>
<section class="band"><div class="wrap"><p class="label">Formats &amp; lengths</p><h2>Two ways to bring it in</h2>
<p class="intro">Delivered across the United States, Canada, and Mexico. Every session is tailored to the organization before it is delivered.</p>
<div class="split"><div class="card"><p class="label">Keynote address</p><h3>Main stage, story driven</h3><p>A dynamic session for conferences, all-hands meetings, and leadership summits.</p></div>
<div class="card"><p class="label">Interactive breakout</p><h3>Working session, hands on</h3><p>Teams practice the recognition habits and leave with the mechanism in hand.</p></div></div></div></section>
<section class="band alt"><div class="wrap"><p class="label">Track record</p><h2>Thirty years in corporate training</h2>
<p class="intro">Long before Serving.LOVE, Hank was teaching project management, leadership, and process improvement inside Fortune 1000 companies, universities, government agencies, and school districts. Sessions have been delivered to Thomson Media, D.R. Horton, the U.S. Department of Energy, Motorola, Bell Canada, Bell Mexico, BJ Services, General Electric, and CSi.</p>
{TRACK}{clients()}</div></section>
<section class="band"><div class="wrap"><p class="label">What people say</p><h2>Two decades of the same review</h2>
{quotes([("“I have worked with Hank many times over the past 20 years. He has a unique combination of technical skills and people skills which serve him well when assisting clients through difficult times of transition. In addition, he is an excellent trainer blending technical acumen with real world experience.”", "Ray Sheen, PPI-Consulting"), WEIDNER])}
<p class="actions">{btn("Request PENNIES FOR PRAISE", "/speaking-request/")}</p></div></section>
<section class="band dark"><div class="wrap split"><div><h2>The book behind the workshop</h2>
<p>Serving.LOVE Finding JOY is the foundation of the workshop. It teaches and challenges people that being intentional to show caring to others brings JOY. In the business world, a company that has this attitude embedded in its culture sees it touch the lives of customers, leading to greater success for the company.</p>
<p class="actions">{btn("Order Serving.LOVE Finding JOY", "/order-slfj/")}</p></div>
<div class="center">{img("SLFJ-Cover-v21-MedQ-FRONT-COVER-scaled.webp", "Serving.LOVE Finding JOY book cover", "cover sm")}</div></div></section>''', nav="Pennies for Praise",
     schema=[{"@type": "Service", "name": "Pennies for Praise", "serviceType": "Employee recognition and workplace culture workshop",
              "provider": {"@type": "Person", "name": "Hank Tate"}, "areaServed": ["United States", "Canada", "Mexico"], "url": "https://serving.love/pennies-for-praise/"}])

# ---------------- ENCOURAGEMENT ----------------
page("encouragement", "Christian Encouragement &amp; Personal Support | Hank Tate",
     "Find practical Christian encouragement, caring support, and personal guidance from Hank Tate for people facing discouragement, pain, or difficult seasons.",
     hero("Encouragement", "Encouragement for Difficult Situations", "Two ways to be encouraged: together on Zoom, or one-on-one with Hank.", sub="You were never meant to carry it alone.") + f'''
<section class="band"><div class="wrap split">
<div><p class="label">Why this exists</p><h2>Almost everyone is carrying something. Almost no one says so.</h2>
<p>Some people come here because they're hurting and tired of pretending they aren't. Others come because they genuinely want to get better at loving the people around them, and they've discovered that wanting to isn't the same as knowing how.</p>
<p>Both belong here. In practice they turn out to be closer than they look. Learning to love others is one of the most reliable ways a person heals.</p>
<p>Hank has spent thirty years doing this, starting from his own brokenness. He is not a therapist and doesn't pretend to be. He's someone who has walked a hard road, refuses to flinch at yours, and knows what actually helps.</p></div>
<div class="photos">{img("sl_wheelchair_04.webp", "Two people talking in a library, one using a wheelchair")}{img("hero-blog.webp", "A woman offering flowers to an older woman")}</div>
</div></section>
<section class="band alt"><div class="wrap"><p class="label">Two ways in</p><h2>Choose what fits where you are</h2>
<p class="intro">One is a room of people discovering they're not the only one. The other is an hour with your name on it.</p>
<div class="split">
<article class="card"><p class="label">Option one · Free</p><h3>Group Encouragement on Zoom</h3>
<p>A live hour with a small group. Hank teaches something short and practical from the 80 Love Challenges, then it opens up: real questions, real struggles, from people who are in the same place you are.</p>
<p>Most people arrive convinced they're the only one. They leave knowing they aren't. That shift, by itself, does more than any advice.</p>
<p><strong>Good for you if:</strong> you want encouragement without being the center of attention, you're not sure where to start, or you'd rather listen for a while first.</p>
<p>Free to attend. Give if you're able and it helps. Never required, never asked twice.</p>
<p class="actions">{btn("Save my seat for the next one", "/contact/")}</p><p class="note">Group sessions are being set up now.</p></article>
<article class="card"><p class="label">Option two · Limited spots</p><h3>Personal Coaching with Hank</h3>
<p>One hour, one-on-one, about your actual situation: the relationship that's stuck, the pain you haven't said out loud, the person you want to love well and don't know how.</p>
<p>You set the agenda. Hank listens first, asks real questions, and you leave with something specific to do, not just a good feeling that fades by Thursday.</p>
<p><strong>Good for you if:</strong> you want focused attention on your own situation, you've been carrying something alone for a while, or you're ready to actually change how you show up.</p>
<p class="price"><b>$100</b> per session, one hour, by Zoom or phone.<br><b>$350</b> for four sessions, because change usually takes more than one conversation.</p>
<p>Sessions are limited so each one gets real attention. If cost is the only thing standing in your way, say so. Nobody is turned away over money.</p>
<p class="actions">{btn("Request a session", "/contact/")}</p></article>
</div></div></section>
<section class="band"><div class="wrap narrow"><h2>“Why is one free and the other isn't?”</h2>
<p>Fair question, and the answer is simple. The group sessions are free because no one should have to pay to be encouraged, and because a room full of people is exactly what most of us are missing. Personal coaching has a fee because there is one of Hank and only so many hours, and the fee is what keeps those hours available to the people who genuinely need them.</p>
<p>Nobody is ever turned away over money. If that's the only obstacle, say so.</p></div></section>
<section class="band alt"><div class="wrap"><p class="label">How it works</p><h2>What actually happens</h2>
{steps([("You reach out", "Tell us which one you want and one or two lines about what's going on. It does not have to be articulate. Hank reads every one of these himself."),
        ("We find a time", "Group sessions run on a set schedule. Personal sessions are booked around your week, including evenings."),
        ("You talk, Hank listens", "No script, no worksheet to fill out, no performance required. You set what the hour is about."),
        ("You leave with something to do", "Not homework. One specific, doable next step. Usually smaller than you'd expect."),
        ("You're not dropped afterward", "You can come back to a group session any time, and Hank follows up. That's the whole point of the word Framily.")])}
</div></section>
<section class="band"><div class="wrap split">
<div class="card"><p class="label">Being straight with you</p><h3>What this is not</h3>
<p>This is not therapy, and Hank is not a licensed counselor or a medical professional. He won't diagnose anything or treat anything. What he offers is encouragement, perspective from someone who has been in the dark himself, and practical help learning to love the people in your life.</p>
<p>If what you're carrying needs professional care, Hank will say so plainly and help you find it. That's not him passing you off. That's him caring about you accurately.</p></div>
<aside class="crisis" role="note"><p class="label">If you are in crisis right now</p><h3>Please don't wait for a session.</h3>
<p>If you or someone you love is in danger, call or text <strong>988</strong> in the US to reach the Suicide &amp; Crisis Lifeline. Any hour, any day. Someone will answer.</p>
<p>You are not the only one hurting. That is the single truest thing on this entire website.</p></aside>
</div></section>
<section class="band dark cta"><div class="wrap"><h2>Start with one message.</h2>
<p>You don't have to know what you need. You don't have to have the words. Just say something.</p>
<p class="actions">{btn("Reach out to Hank", "/contact/")}</p></div></section>''', nav="Encouragement")

# ---------------- PODCASTS ----------------
page("podcasts", "Serving.LOVE Podcast | Lovingkindness, Caring &amp; Finding Joy",
     "Listen to the Serving.LOVE Podcast for conversations, stories, and practical ideas about intentional lovingkindness, caring for others, and finding more joy.",
     hero("Podcast", "Serving.LOVE Podcast", "Conversations with people who decided to love someone on purpose, and found out what came back.") + f'''
<section class="band"><div class="wrap split">
<div><p class="label">What this is</p><h2>Ordinary people. Deliberate love. Unexpected joy.</h2>
<p>Every episode is a conversation with someone who chose to show up for another person (a neighbor, a stranger, a hurting kid, an aging parent) and is willing to talk honestly about what it cost and what it gave back.</p>
<p>No polish, no performance. Just real stories from people who are learning to love on purpose, the same way you are.</p></div>
<div>{img("Gemini_peole-at-table-16x9-1.webp", "Friends at the park table", "wide")}</div>
</div></section>
<section class="band dark cta"><div class="wrap"><p class="label">First episodes coming soon</p><h2>Be there for episode one.</h2>
<p>We haven't recorded any episodes yet. In the meantime, join The Love Challenge. You'll get a notice whenever there is a new episode.</p>
<p class="actions">{btn("Join the Love Challenge list", "/love-challenge-signup/")}</p></div></section>
<section class="band alt"><div class="wrap"><p class="label">Two ways in</p><h2>Come be part of it</h2>
<div class="split"><article class="card"><p class="label">Be a guest</p><h3>Tell your story</h3><p>Have you loved someone on purpose, and had it change you? Whether it was one afternoon or twenty years, that's an episode. You don't need to be a speaker or have anything figured out.</p><a class="more" href="/contact/">Tell me your story →</a></article>
<article class="card"><p class="label">Host Hank</p><h3>Invite Hank on your show</h3><p>Hank speaks on intentional lovingkindness, loving broken people, youth pain, and finding joy through serving. If you host a podcast and want a guest who'll be honest about his own brokenness, get in touch.</p><a class="more" href="/contact/">Book Hank as a guest →</a></article></div>
</div></section>''', nav="Podcasts")

# ---------------- GET INVOLVED ----------------
page("get-involved", "Support Serving.LOVE | Pray, Connect, Volunteer &amp; Give",
     "Support the mission of Serving.LOVE by praying, connecting, volunteering, sharing resources, and helping more people experience the power of intentional lovingkindness.",
     hero("Get involved", "Support Serving.LOVE", "Serving.LOVE runs on prayer, introductions, and generosity. All three matter.") + f'''
<section class="band"><div class="wrap"><div class="cards">
<article class="card"><p class="label">Pray</p><h3>Join the prayer team</h3><p>Pray with us for wisdom, for collaborative connections, and for the financial resources to establish Serving.LOVE and Discovering Joy.</p><a class="more" href="/contact/">Join the prayer team →</a></article>
<article class="card"><p class="label">Connect</p><h3>Make an introduction</h3><p>Introduce us to youth leaders, to organizations we could collaborate with, and to parents who have lost a child to suicide or an attempt.</p><a class="more" href="/contact/">Introduce someone →</a></article>
<article class="card"><p class="label">Give</p><h3>Fund the work</h3><p>Your gift puts the Discovering Joy workshop package into the hands of leaders who are standing in front of hurting rooms right now.</p><a class="more" href="/contact/">Give today →</a></article>
</div></div></section>
<section class="band alt"><div class="wrap"><p class="label">Where it goes</p><h2>What your gift does</h2>
{stats([("$25", "One leader package", "Equips a youth leader with the complete Discovering Joy workshop content."), ("$100", "Books into hands", "Puts copies of Serving.LOVE Finding JOY into a small group that can't buy them."), ("$500", "A workshop delivered", "Underwrites a Discovering Joy workshop for a group that could never afford one.")])}
<p class="actions">{btn("Make a gift", "/contact/")}</p></div></section>
<section class="band dark cta"><div class="wrap"><p class="label">And the free one</p><h2>Do a Love Challenge this week.</h2>
<p>The most valuable thing you can give this movement costs nothing: go love someone on purpose, and tell us what happened.</p>
<p class="actions">{btn("Get this week's challenge", "/love-challenge/")}</p></div></section>''', nav="Get Involved")

# ---------------- CONTACT ----------------
page("contact", "Contact Hank Tate | Speaking, Workshops &amp; Serving.LOVE",
     "Contact Hank Tate and Serving.LOVE about speaking, workshops, the Love Challenge, Discovering Joy, encouragement, partnerships, or general questions.",
     hero("Contact", "Contact Hank Tate and Serving.LOVE", "Speaking requests, workshop bookings, prayer team, introductions, or just to say hello. Hank replies personally.") + f'''
<section class="band"><div class="wrap formgrid">
<div><h2>Send a message</h2>{form("contact")}</div>
<div class="side"><div class="card"><p class="label">Before you write</p><h3>Booking a workshop?</h3><p>Include your group type, approximate size, your date window, and what you'd want people to walk away with. It saves a round trip.</p></div>
{crisis(CRISIS_TXT)}</div>
</div></section>''', nav="Contact")

# ---------------- FORM PAGES ----------------
def formpage(slug, title, desc, label, h1, lead, h2, fx, notes):
    side = facts(fx)
    page(slug, title, desc, hero(label, h1, lead) + f'''
<section class="band"><div class="wrap formgrid">
<div><h2>{h2}</h2>{form(slug)}</div>
<div class="side"><div class="card"><h3>The essentials</h3>{side}</div>{notes}</div>
</div></section>''')


formpage("love-challenge-signup", "Take the LOVE CHALLENGE | Serving.LOVE",
         "Sign up for the free Serving.LOVE Love Challenge. One small act of love, delivered by email from Hank Tate.",
         "Love Challenge", "Take the LOVE Challenge", "One small act of love each week, for people who want to serve but never know where to start. Sign up and Hank sends you a new challenge by email every week.",
         "Sign up", [("Starts", "With the next weekly email"), ("The ask", "One act of love, each week"), ("Time", "A minute to read, a few minutes to do"), ("Arrives by", "Email, from Hank at Serving.LOVE"), ("Cost", "Free, always")],
         '<div class="card"><p class="label">Who this is for</p><h3>Anyone with a few minutes a week</h3><p>You don\'t need a ministry, a budget, or a plan. You need one person in front of you and the willingness to notice them. That\'s the whole thing.</p></div>' + crisis(CRISIS_TXT))
formpage("speaking-request", "Invite Hank Tate to Speak | Serving.LOVE",
         "Request Hank Tate for a keynote, workshop, or sermon. Tell us about your event and Hank replies personally, usually within a day or two.",
         "Speaking", "Invite Hank to speak", "Keynotes, workshops, and Sunday mornings. Tell me about your event and I'll reply personally, usually within a day or two.",
         "Tell me about your event", [("Formats", "Keynote, workshop, sermon"), ("Typical length", "25 minutes to a full day"), ("Based in", "Texas, available internationally"), ("Virtual", "Yes"), ("Response time", "Usually within 1 to 2 days")],
         '<div class="card"><p class="label">Before you write</p><h3>What saves a round trip</h3><p>Include your group type, approximate size, your date window, and what you\'d want people to walk away with. Four sentences beats a formal RFP, and it lets me answer you properly the first time.</p></div><div class="card"><p class="label">Nonprofits and churches</p><p>The fee is flexible and always has been. If the budget is small or there isn\'t one, say so plainly in the form. It has never once been the reason I said no.</p></div>')
formpage("discovering-joy-request", "Bring Discovering JOY to Your Team | Serving.LOVE",
         "Request the Discovering JOY overview or leader package, or ask Hank Tate to present the workshop or a retreat for your group.",
         "Discovering JOY", "Bring Discovering JOY to your team", "A workshop for teams carrying more than they let on. Tell me about your group and I'll send the full overview, no pitch attached.",
         "Request the overview", [("Format", "Half day, Full Day, or Retreat"), ("Group size", "Works from 20 to 200"), ("Delivery", "In person"), ("Best for", "Youth or Adult Groups"), ("Response time", "Usually within 1 to 2 days")],
         '<div class="card"><p class="label">Before you write</p><h3>What saves a round trip</h3><p>Tell me what\'s actually going on with the team, not just the headcount. Burnout, a loss, a merger, a hard year. The honest version is what lets me tell you whether this is the right fit, or whether it isn\'t.</p></div><div class="card"><p class="label">A note on cost</p><p>Fees scale with the size and type of organization. Nonprofits, churches, and schools are quoted differently than corporate teams. Ask, and I\'ll be straight with you about the number before you invest more time.</p></div>')
formpage("order-slfj", "Order Serving.LOVE Finding JOY | Serving.LOVE",
         "Order Serving.LOVE Finding JOY by Hank Tate. Tell us who is ordering and you go straight to checkout at books.by.",
         "The Book", "Order Serving.LOVE Finding JOY", "Eighty ways to love people on purpose, and the joy that comes back. Tell me who's ordering and I'll take you straight to checkout.",
         "Tell me who's ordering", [("Book", "Serving.LOVE Finding JOY"), ("Author", "Hank Tate"), ("Inside", "80 Love Challenges"), ("Sections", "Nine relationship categories"), ("Checkout", "books.by/hank-tate"), ("After the form", "Straight to the bookstore")],
         '<div class="card"><p class="label">Before you order</p><h3>What\'s actually in it</h3><p>Three parts: why I wrote it, the 80 Love Challenges across nine relationship categories, and where the joy comes from. Every challenge is something you can do this week. None of it asks you to be a different kind of person than you already are.</p></div><div class="card"><p class="label">Where this takes you</p><p>Submitting the form sends you straight to books.by/hank-tate to finish your order. Your details come to me, not to the bookstore, so I can thank you properly and send you the Love Challenge if you want it. Ordering several copies for a group? Say so in the form and I\'ll get in touch.</p></div>')

# ---------------- LEGAL ----------------
def legal(slug, title, desc, h1, lead, sections):
    body = "".join(f"<h2>{h}</h2>" + "".join(f"<p>{p}</p>" for p in ps) for h, ps in sections)
    page(slug, title, desc, hero(h1.split()[0] if slug == "privacy-policy" else "Terms", h1, lead) +
         f'<section class="band"><div class="wrap narrow legal"><p class="note">Effective date: [set before launch]</p>{body}</div></section>')


legal("privacy-policy", "Privacy Policy | Serving.LOVE",
      "Read the Serving.LOVE Privacy Policy to learn how information may be collected, used, stored, and protected when you use the Serving.LOVE website.",
      "Privacy Policy", "What we collect, why, and what we will never do with it.", [
          ("Who we are", ["Serving.LOVE is a program of Educational Support Foundation, a non-profit organization. When this policy says “we,” “us,” or “our,” it means Educational Support Foundation operating as Serving.LOVE. This policy covers the website at serving.love and the programs we run through it: the Love Challenge email, Discovering Joy, Pennies for Praise, speaking and workshop bookings, group Encouragement sessions, and personal coaching."]),
          ("Information you give us", ["<strong>Contact details.</strong> Your name, email address, and, if you choose to give it, your phone number, when you subscribe to the Love Challenge, fill in a form, request a workshop, or book a coaching session.",
                                       "<strong>What you tell us.</strong> Whatever you write in a message, form, or booking request. If you reach out about something painful, that message is treated as private and is not shared.",
                                       "<strong>Organization details.</strong> If you book a workshop or speaking engagement, we collect your organization name, role, event date, and related logistics.",
                                       "<strong>Payment information.</strong> Coaching fees and donations are processed by third-party payment processors. We never see or store your full card number. We receive only a confirmation, the amount, and the last four digits."]),
          ("Information collected automatically", ["Like most websites, ours records basic technical information when you visit: IP address, browser and device type, pages viewed, and referring site. This is used to keep the site working and to understand which pages are useful.",
                                                   "<strong>Cookies.</strong> We use cookies for essential site function and for basic analytics. The forms on this site are provided by our CRM platform and may set their own cookies. You can block or delete cookies in your browser settings; parts of the site may not work as well if you do."]),
          ("Text messages (SMS)", ["We will not share your phone number or your SMS opt-in consent with any third parties or affiliates for marketing or promotional purposes. Phone numbers may be shared with our SMS service providers solely for the purpose of delivering messages on our behalf.",
                                   "Mobile information will never be sold or shared with third parties or lead generators for marketing purposes.",
                                   "You only receive texts from us if you actively opt in by checking an unchecked consent box or by texting us first. Message frequency varies. Message and data rates may apply. Reply STOP to any message to opt out at any time, or reply HELP for assistance. Opting out of texts does not remove you from our email list, and opting out of email does not affect texts. Each is separate."]),
          ("Email", ["If you subscribe to the Love Challenge, we send you a weekly email and occasional news about Serving.LOVE. Every email includes a one-click unsubscribe link, and we honor unsubscribes promptly. We do not rent, sell, or trade our email list.",
                     "If you bought the book or contacted us about a workshop, we may email you about Serving.LOVE, and you can unsubscribe from that just as easily."]),
          ("How we use your information", ["To send the Love Challenge and other material you asked for; to answer your message; to schedule and deliver workshops, speaking engagements, and coaching sessions; to process payments and donations; to keep records required of a non-profit; and to improve the site.",
                                           "We do not use your information to build advertising profiles, and we do not make automated decisions about you."]),
          ("Who we share information with", ["We do not sell your personal information. We never have and we will not.",
                                             "We share information only with service providers who help us operate (our CRM and messaging platform, our email platform, our payment processor, and our website host) and only to the extent they need it to do that work. They are not permitted to use your information for their own marketing.",
                                             "We may disclose information if we are legally required to, or if we believe in good faith that disclosure is necessary to prevent serious harm to someone."]),
          ("Books purchased elsewhere", ["Serving.LOVE Finding JOY is sold through Books.by. When you buy there, your purchase and payment information is handled under Books.by's privacy policy, not ours. We receive your name, email, and order details as the author of record. We will only add you to the Love Challenge email list if you ask us to."]),
          ("Workshop worksheets are anonymous", ["The Where Are You Hurting? worksheet used in Discovering Joy workshops is anonymous by design. Sheets are unsigned, folded, mixed, and redrawn so that no one, including the leader, can connect a sheet to a person. We do not collect, photograph, transcribe, or retain worksheet responses other than a count of the number of responses to questions to equip all leaders to understand the intensity of pain points. All worksheets are destroyed after counting responses."]),
          ("Children and young people", ["Our website is not directed to children under 13, and we do not knowingly collect personal information from anyone under 13. If you believe a child has given us personal information, contact us and we will delete it.",
                                         "Where we work with youth groups, we do so through the adult leaders responsible for those young people. We do not collect contact information directly from minors, and any minor participating in a workshop does so with the permission of their leader, parent, or guardian."]),
          ("Your choices and rights", ["You can unsubscribe from email at any time using the link in any message. You can stop texts by replying STOP. You can ask us what information we hold about you, ask us to correct it, or ask us to delete it. Send that request through our <a href=\"/contact/\">contact form</a> and we will respond within a reasonable time.",
                                       "Depending on where you live, you may have additional rights under laws such as the GDPR or state privacy laws. We will honor those rights regardless of where you are."]),
          ("How long we keep information", ["We keep contact information for as long as you want to hear from us, and for as long afterwards as we are required to for records and accounting. Financial records are kept as long as non-profit record-keeping rules require. When information is no longer needed, we delete it."]),
          ("Security", ["We use reputable platforms with industry-standard protections, limit who can access your information, and do not store payment card details ourselves. No system is perfectly secure, and we will not pretend otherwise. But we take this seriously, because some of what people tell us is deeply personal."]),
          ("Links to other sites", ["Our site links to other places: Books.by, YouTube, social media, and others. Once you leave our site, their privacy policies apply, not ours."]),
          ("Changes to this policy", ["If we change this policy we will update the effective date at the top, and if the change is significant we will say so by email."])])

legal("terms-and-policies", "Terms &amp; Policies | Serving.LOVE",
      "Review the terms, policies, and conditions that apply when using Serving.LOVE website content, services, resources, forms, and related materials.",
      "Terms &amp; Policies", "The book, coaching, workshops, donations, and how we handle the practical parts.", [
          ("Who you are dealing with", ["Serving.LOVE is a program of Educational Support Foundation, a non-profit organization. Payments for coaching and donations are made to Educational Support Foundation."]),
          ("The book", ["Serving.LOVE Finding JOY is sold and fulfilled by Books.by, an independent print-on-demand platform. Orders, shipping, damaged or defective copies, and returns are handled under Books.by's terms and their print guarantee, not by us. If something goes wrong with an order, contact Books.by first; if you get stuck, reach us through the <a href=\"/contact/\">contact form</a> and we will help you chase it."]),
          ("Group Encouragement sessions", ["Group sessions on Zoom are free to attend. Donations are welcome and entirely optional; you will never be asked twice.",
                                            "Please protect each other. What people share in a group session stays in that session. Do not record, screenshot, or repeat what you hear. We may remove anyone from a session who is disruptive, abusive, or who breaks that confidence.",
                                            "Sessions may be rescheduled or cancelled if something comes up; we will give as much notice as we can."]),
          ("Personal coaching", ["<strong>What it is.</strong> One hour, one-on-one with Hank Tate, by Zoom or phone, focused on encouragement, perspective, and practical help learning to love the people in your life.",
                                 "<strong>What it is not.</strong> Coaching is not therapy, not counseling, and not medical or mental-health treatment. Hank is not a licensed counselor, therapist, physician, attorney, or financial advisor, and nothing said in a session is a substitute for professional care. Nothing in a session creates a clinical, legal, or fiduciary relationship. If what you are carrying needs professional help, Hank will say so and help you find it."]),
          ("Coaching fees, scheduling, and cancellations", ["<strong>Fees.</strong> $100 per one-hour session, or four sessions for $350. Payment is due at the time of booking.",
                                                            "<strong>Rescheduling.</strong> You may reschedule or cancel at no charge with at least 24 hours' notice. Just let us know.",
                                                            "<strong>Late cancellations and no-shows.</strong> Cancellations inside 24 hours, and missed sessions, count as used. Life happens. If something genuinely unavoidable came up, tell us and we will almost always work with you.",
                                                            "<strong>Four-session packages.</strong> Sessions are for one person, non-transferable, and should be used within six months of purchase.",
                                                            "<strong>Refunds.</strong> If a session has not happened yet, you can have your money back. Just ask. Unused sessions in a package are refundable at the $100 single-session rate for sessions already taken. Completed sessions are not refundable.",
                                                            "Nobody is turned away over money. If cost is the only thing standing between you and this, say so."]),
          ("Speaking and workshops", ["Speaking engagements, Discovering Joy workshops, and Pennies for Praise sessions are arranged individually. Dates, fees or honoraria, travel, and cancellation terms are agreed in writing before the event and those terms govern that engagement."]),
          ("Donations", ["Donations support Serving.LOVE and are made to Educational Support Foundation. Donations are non-refundable unless made in error. Contact us promptly and we will fix it.",
                         "Coaching fees are not donations and are not tax-deductible, because you receive a service in exchange. Any receipt for a tax-deductible gift will come from Educational Support Foundation separately."]),
          ("If you are in crisis", ["Nothing on this website is an emergency service. We do not monitor messages around the clock, and we cannot respond to emergencies.",
                                    "If you or someone you love is in danger, call or text <strong>988</strong> in the United States to reach the Suicide &amp; Crisis Lifeline, or call <strong>911</strong>. Please do not wait for a reply from us."]),
          ("Email and text messages", ["By subscribing you agree to receive the Love Challenge email. By checking the SMS consent box or texting us first, you agree to receive texts. Message frequency varies; message and data rates may apply. Reply STOP to opt out of texts or HELP for help, and use the unsubscribe link in any email. Consent to receive messages is never a condition of purchasing anything."]),
          ("Our content", ["The text, images, worksheets, logos, and the Serving.LOVE and Discovering Joy names are owned by us. You are welcome to share links, quote us with attribution, and use the Love Challenges personally and with the people you lead.",
                           "Please do not reproduce or sell our material commercially, republish substantial portions, or present our workshops as your own program without written permission. If you want to use something in your ministry or organization, just ask. The answer is usually yes, especially for the Discovering JOY workshops. We want to train and equip many leaders to use the program to bless and save lives!"]),
          ("Your responsibilities", ["Give us accurate information, use the site lawfully, treat other participants with respect, and understand that what you do with the encouragement you receive is your own decision."]),
          ("Limits", ["We offer this work in good faith, but we cannot promise particular outcomes. To the fullest extent permitted by law, our liability arising from the site, a session, or a workshop is limited to the amount you paid us for that specific service. Nothing here limits liability that cannot legally be limited."]),
          ("Links to other sites", ["We link to other websites and services we think are useful. We do not control them and are not responsible for their content or their terms."]),
          ("Governing law", ["These terms are governed by the laws of the State of Texas, United States, without regard to conflict-of-law rules."]),
          ("Changes", ["We may update these terms. The effective date at the top will change, and continuing to use the site means you accept the update."])])

page("404", "Page not found | Serving.LOVE", "This page could not be found.",
     hero("Not found", "This page wandered off.", "The page you were looking for isn't here. Try the menu above, or start at the home page.",
          f'<p class="actions">{btn("Go to the home page", "/")}</p>'), noindex=True)
