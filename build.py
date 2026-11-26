import html
WA="https://wa.me/917571054064?text=Hello%20Shri%20Ramsakal%20Innovation%2C%20I%20would%20like%20to%20discuss%20a%20project."
NAME="Shri Ramsakal Innovation"
NAV=[("index.html","Home"),("services.html","Services"),("projects.html","Projects"),("contact.html","Contact"),("about.html","About Us")]
WAICON='<a class="whatsapp-float" href="%s" target="_blank" rel="noopener" aria-label="Chat on WhatsApp"><svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3.2A12.2 12.2 0 0 0 5.5 21.6L4 28l6.6-1.7A12.2 12.2 0 1 0 16 3.2Zm0 22.2c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.9 1 1-3.8-.3-.4A10 10 0 1 1 16 25.4Zm5.5-7.5c-.3-.2-1.8-.9-2.1-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.1 8.1 0 0 1-2.4-1.5 9 9 0 0 1-1.7-2.1c-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.4.3-.6s0-.4 0-.6-.7-1.7-1-2.3c-.2-.5-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4s-1.2 1.2-1.2 2.8 1.2 3.2 1.4 3.4a12.4 12.4 0 0 0 4.8 4.2c.7.3 1.2.5 1.6.6.7.2 1.3.2 1.8.1.6-.1 1.8-.7 2.1-1.4.3-.7.3-1.3.2-1.4s-.3-.2-.6-.4Z"/></svg></a>'%WA

PROJECTS=[
("smartsheet","SmartSheet Solutions","Web application","https://archnakumari-in.github.io/SmartSheet-MVP-Integrated-one/","Coaching centre management software with a clean admin dashboard.",
 "A simple coaching institute management system. Admins can manage students, courses, fee payments and daily attendance, and export reports. The dashboard is connected to a Spring Boot backend API.",["Student records","Course management","Fee collection","Attendance","CSV reports"],["Web app","Spring Boot API","Dashboard"],"#3b5bdb,#7b83ff","SS"),
("priyanka-beauty-parlour","Priyanka Beauty Parlour","Client website","https://archnakumari-in.github.io/Butipalar/","Ladies beauty parlour website for Sector 70, Noida, with bridal packages and price list.",
 "A warm, conversion-focused website for a ladies beauty parlour. It covers hair, skin, makeup, nails and mehndi services, bridal packages, a price list, gallery, reviews, FAQs and a WhatsApp appointment form.",["Bridal packages","Price list","Gallery and reviews","WhatsApp booking","Google Maps"],["Business website","Responsive","WhatsApp"],"#c2255c,#f06595","PB"),
("elora-unisex-salon","ELORA Unisex Salon","Demo website","https://archnakumari-in.github.io/ELORA_UNISEX_SALON_DEMO/","Premium salon demo with services, offers, lookbook and appointment booking.",
 "A premium, editorial-style website for a unisex salon. It includes hair, skin, grooming and bridal services, popular prices, a first-visit offer, lookbook gallery, testimonials and a booking enquiry on WhatsApp.",["Services and prices","First-visit offer","Lookbook gallery","Booking enquiry","Map and hours"],["Salon","Demo","Responsive"],"#7048e8,#da77f2","EL"),
("autocare-garage","AutoCare Garage","Demo website","https://archnakumari-in.github.io/RAMSAKAL_AUTOCARE_WEBSITE_DEMO/","Car and bike service centre website with packages and WhatsApp enquiry.",
 "A dependable website for a car and bike service centre. It presents service categories, sample packages, an about section and a quick enquiry form that continues on WhatsApp.",["Car and bike services","Service packages","Quick enquiry","Click-to-call","Workshop details"],["Garage","Demo","Responsive"],"#e8590c,#fcc419","AC"),
("urban-table","The Urban Table","Demo website","https://archnakumari-in.github.io/Restaurant-Cafe/","Restaurant and cafe website with menu, gallery, offers and table reservation.",
 "An elegant restaurant and cafe website with a filterable menu (breakfast, lunch, dinner), story section, gallery, weekday offer and a table reservation enquiry form.",["Menu with categories","Gallery","Offers","Table reservation","WhatsApp link"],["Restaurant","Cafe","Responsive"],"#2b8a3e,#94d82d","UT"),
("careplus-clinic","CarePlus Clinic","Demo website","https://archnakumari-in.github.io/CAREPLUS-CLINIC/","Healthcare clinic website with services, doctors and appointment enquiry.",
 "A trustworthy, patient-friendly clinic website. It lists general consultation, dental, skin and pediatric services, doctor profiles, a gallery, contact details and an appointment enquiry that opens WhatsApp.",["Medical services","Doctor profiles","Appointment enquiry","Click-to-call","Clinic gallery"],["Healthcare","Demo","Responsive"],"#0b7285,#3bc9db","CP"),
]
TEAM=[("arjun-kumar","Arjun Kumar","Senior Software Engineer","assets/team/arjun-kumar.jpg","center 12%"),
("aarush-raj","Aarush Raj","Senior Software Engineer","assets/team/aarush-raj.jpg","center 20%"),
("archna-kumari","Archna Kumari","Full Stack Developer","assets/team/archna-kumari.jpg","center 30%")]

def page(fn,title,body,desc="",head_extra=""):
    nav="".join('<a href="%s"%s>%s</a>'%(h,' class="active" aria-current="page"' if h==fn or (fn.startswith("project-") and h=="projects.html") or (fn in [t[0]+".html" for t in TEAM] and h=="about.html") else "",l) for h,l in NAV)
    d=desc or "%s: websites, web applications and digital solutions. Innovate. Integrate. Deliver."%NAME
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#080d1b"><meta name="description" content="{html.escape(d)}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(d)}">
<title>{html.escape(title)}</title><link rel="icon" href="assets/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css"><link rel="stylesheet" href="v2.css"></head>
<body><div class="nebula" aria-hidden="true"><i></i><i></i><i></i></div><canvas id="stars" aria-hidden="true"></canvas><div class="noise" aria-hidden="true"></div><div class="scroll-progress" id="scrollProgress"></div>
<header class="site-header"><a class="brand" href="index.html" aria-label="{NAME} home"><img src="assets/logo.svg" alt="" class="brand-mark"><span>SHRI RAMSAKAL <b>INNOVATION</b></span></a>
<button class="menu-toggle" id="menuToggle" aria-label="Open navigation" aria-expanded="false"><i></i><i></i></button>
<nav class="nav" id="nav">{nav}<a class="nav-cta" href="contact.html">Hire us <span>↗</span></a></nav></header>
<main>{body}</main>
<footer class="footer"><div class="footer-top"><a class="brand footer-brand" href="index.html"><img src="assets/logo.svg" alt="" class="brand-mark"><span>SHRI RAMSAKAL <b>INNOVATION</b></span></a><p>Innovate. Integrate. Deliver.<br>Thoughtful digital experiences, built with purpose.</p><a class="back-top" href="#top">BACK TO TOP ↑</a></div>
<div class="footer-bottom"><span>© <span id="year"></span> {NAME.upper()}. ALL RIGHTS RESERVED.</span><div><a href="projects.html">PROJECTS</a><a href="https://github.com/archnakumari-in" target="_blank" rel="noopener">GITHUB ↗</a><a href="https://www.linkedin.com/in/archna-kumari-1246942a6/" target="_blank" rel="noopener">LINKEDIN ↗</a><a href="{WA}" target="_blank" rel="noopener">WHATSAPP ↗</a></div></div></footer>
{WAICON}<script src="site.js"></script></body></html>'''

def w(fn,s): open(fn,"w",encoding="utf-8").write(s)
def thumb(p): return f'<div class="pthumb" style="background:linear-gradient(135deg,{p[8]})">{p[9]}<small>{p[2].upper()}</small></div>'
def pcard(p,i=0):
    return f'''<a class="pcard reveal" href="project-{p[0]}.html">{thumb(p)}<div class="pbody"><h3>{p[1]}</h3><p>{p[4]}</p><div class="work-tags">{"".join("<span>%s</span>"%t for t in p[7])}</div><span class="pmore">View details <span>→</span></span></div></a>'''
CTA='<section class="cta-band"><h2>Have a project in mind?<br>Let’s build it together.</h2><div class="hero-actions" style="justify-content:center"><a class="button button-primary" href="contact.html">Contact us <span>↗</span></a><a class="text-link" href="%s" target="_blank" rel="noopener">Chat on WhatsApp <span>→</span></a></div></section>'%WA

# HOME
home=f'''<section class="hero2"><div class="reveal visible"><span class="tag"><span class="pulse-dot"></span> Software · Websites · Web Apps</span>
<h1><span class="gold">Shri Ramsakal</span><br>Innovation</h1><p class="sub">IT SOLUTION</p><p class="pillars">INNOVATE &nbsp;|&nbsp; INTEGRATE &nbsp;|&nbsp; DELIVER</p>
<p class="lead">We design and build modern websites and web applications that help businesses grow. Explore our live projects and see the quality for yourself.</p>
<div class="hero-actions"><a class="button button-primary" href="projects.html">View our projects <span>↗</span></a><a class="text-link" href="contact.html">Get a free consultation <span>→</span></a></div>
<div class="stats"><div><b>6</b><span>Live projects</span></div><div><b>3</b><span>Developers</span></div><div><b>100%</b><span>Mobile friendly</span></div></div></div></section>
<section class="section"><div class="section-heading reveal"><div><p class="overline">LIVE WORK, OPEN TO EVERYONE</p><h2>Our <span class="gradient-text">projects.</span></h2></div><a class="text-link" href="projects.html">See all projects <span>→</span></a></div>
<div class="pgrid">{"".join(pcard(p) for p in PROJECTS[:3])}</div></section>
<section class="section"><div class="section-heading reveal"><div><p class="overline">WHAT WE DO</p><h2>Services for <span class="gradient-text">every business.</span></h2></div><a class="text-link" href="services.html">All services <span>→</span></a></div>
<div class="service-grid" style="margin-bottom:90px">
<a class="service-card reveal" href="services.html"><h3>Website design<br>& development</h3><p>Fast, responsive business websites that win trust.</p><span class="card-arrow">↗</span></a>
<a class="service-card reveal delay-1" href="services.html"><h3>Web applications<br>& dashboards</h3><p>Management systems and tools that simplify daily work.</p><span class="card-arrow">↗</span></a>
<a class="service-card reveal delay-2" href="services.html"><h3>Backend &<br>API development</h3><p>Reliable Java and Spring Boot services and integrations.</p><span class="card-arrow">↗</span></a></div></section>{CTA}'''
w("index.html",page("index.html",f"{NAME} | IT Solution: Innovate. Integrate. Deliver.",home))

# SERVICES
S=[("Website design & development","Modern, responsive websites that make a strong first impression.",["Business websites","Landing pages","Portfolio sites"],"✳"),
("Web applications & dashboards","Useful tools that organise information and help teams work better.",["Admin panels","Management systems","Dashboards"],"⌘"),
("Backend & API development","Secure, reliable application logic and APIs.",["Java","Spring Boot","REST APIs"],"{ }"),
("Database & integrations","Structured data and integrations that keep your product connected.",["SQL","Data workflows","Third-party APIs"],"◈"),
("UI improvement & responsive design","Make an existing site easier to use on every screen.",["Mobile-first","UI polish","Accessibility"],"▧"),
("WhatsApp enquiry & booking forms","Let customers enquire or book in one tap, straight on WhatsApp.",["Booking forms","Click-to-call","Google Maps"],"↗")]
PR=[("Discover","We learn your business, audience and goals."),("Design","We shape structure and visual direction."),("Develop","We build and test on every device."),("Deliver","We launch and hand over the essentials.")]
sv=f'''<section class="section page-hero"><p class="overline">WHAT WE DO</p><h1>Our <span class="gradient-text">services.</span></h1><p>Practical digital solutions shaped around your goals, not one-size-fits-all templates.</p></section>
<section class="section"><div class="service-grid" style="margin:30px 0 70px">{"".join(f'<article class="service-card reveal"><div class="service-top"><span></span><span class="service-icon">{s[3]}</span></div><h3>{s[0]}</h3><p>{s[1]}</p><div class="service-tags">{"".join("<span>%s</span>"%t for t in s[2])}</div></article>' for s in S)}</div>
<div class="section-heading reveal"><div><p class="overline">HOW WE WORK</p><h2>From idea to <span class="gradient-text">live.</span></h2></div></div>
<div class="process-steps steps">{"".join(f'<article class="process-step reveal"><span>0{i+1}</span><div class="step-symbol">{i+1}</div><h3>{a}</h3><p>{b}</p></article>' for i,(a,b) in enumerate(PR))}</div></section>{CTA}'''
w("services.html",page("services.html",f"Services | {NAME}",sv))

# PROJECTS
pj=f'''<section class="section page-hero"><p class="overline">LIVE WORK</p><h1>Our <span class="gradient-text">projects.</span></h1><p>Select any project to see its details, preview it right here, or open the live website in a new tab.</p></section>
<section class="section"><div class="pgrid">{"".join(pcard(p) for p in PROJECTS)}</div></section>{CTA}'''
w("projects.html",page("projects.html",f"Projects | {NAME}",pj))

# PROJECT DETAIL
for i,p in enumerate(PROJECTS):
    prev,nxt=PROJECTS[i-1],PROJECTS[(i+1)%len(PROJECTS)]
    b=f'''<section class="section page-hero"><a class="crumb" href="projects.html">← All projects</a><p class="overline" style="margin-top:22px">{p[2].upper()}</p><h1>{p[1]}</h1><p>{p[4]}</p></section>
<section class="section"><div class="pdetail"><div class="reveal"><h2>About this project</h2><p class="body-copy">{p[5]}</p><h2 style="margin-top:26px">What’s inside</h2><ul>{"".join("<li>%s</li>"%f for f in p[6])}</ul><div class="work-tags">{"".join("<span>%s</span>"%t for t in p[7])}</div>
<a class="button button-primary bigbtn" href="{p[3]}" target="_blank" rel="noopener">Visit live website <span>↗</span></a><p style="margin-top:18px"><a class="text-link" href="contact.html">Want a website like this? Contact us <span>→</span></a></p></div>
<div class="frame reveal delay-1"><div class="bar"><i></i><i></i><i></i><span style="margin-left:10px">{p[3].replace("https://","")}</span><a href="{p[3]}" target="_blank" rel="noopener">Open ↗</a></div><iframe src="{p[3]}" title="{p[1]} live preview" loading="lazy"></iframe></div></div>
<nav class="profile-pager" aria-label="Projects" style="margin-bottom:90px"><a href="project-{prev[0]}.html"><small>← PREVIOUS</small><b>{prev[1]}</b></a><a class="next" href="project-{nxt[0]}.html"><small>NEXT →</small><b>{nxt[1]}</b></a></nav></section>'''
    w(f"project-{p[0]}.html",page(f"project-{p[0]}.html",f"{p[1]} | {NAME}",b,p[4]))

# CONTACT
form='''<form class="contact-form reveal delay-1" id="enquiryForm"><div class="form-heading"><span>PROJECT ENQUIRY</span><span>LET’S TALK</span></div>
<label for="name">Your name <b>*</b></label><input id="name" name="name" placeholder="e.g. Priya Sharma" required maxlength="80">
<div class="form-two"><div><label for="phone">WhatsApp / Phone <b>*</b></label><input id="phone" name="phone" type="tel" placeholder="Your number" required maxlength="20"></div><div><label for="email">Email</label><input id="email" name="email" type="email" placeholder="you@example.com" maxlength="120"></div></div>
<label for="service">What do you need? <b>*</b></label><select id="service" name="service" required><option value="" disabled selected>Select a service</option><option>Business website</option><option>Landing page / Portfolio</option><option>Web application / Dashboard</option><option>Backend / API development</option><option>Website redesign</option><option>Something else</option></select>
<label for="budget">Approximate budget</label><select id="budget" name="budget"><option value="Not decided">Not decided yet</option><option>Under ₹10,000</option><option>₹10,000 – ₹25,000</option><option>₹25,000 – ₹50,000</option><option>₹50,000+</option></select>
<label for="message">Tell us about your project <b>*</b></label><textarea id="message" name="message" rows="4" placeholder="What would you like to build?" required maxlength="1200"></textarea>
<button class="button button-primary form-submit" type="submit">Send enquiry on WhatsApp <span>↗</span></button><p class="form-privacy">Your details go into a WhatsApp message. Nothing is stored by this website.</p><p class="form-status" id="formStatus" aria-live="polite"></p></form>'''
ct=f'''<section class="section page-hero"><p class="overline">GET IN TOUCH</p><h1>Let’s make<br>something <span class="gradient-text">matter.</span></h1></section>
<section class="section contact-page"><div class="contact-grid" style="margin:30px 0 90px"><div class="contact-copy reveal"><p>Tell us about your idea. We reply quickly on WhatsApp and call, and the first consultation is free.</p>
<div class="contact-direct"><span class="direct-icon">☎</span><div><small>CALL / WHATSAPP</small><a href="tel:+917571054064">+91 75710 54064</a></div></div>
<div class="contact-direct"><span class="direct-icon">↗</span><div><small>WHATSAPP</small><a href="{WA}" target="_blank" rel="noopener">Chat now ↗</a></div></div>
<div class="contact-direct"><span class="direct-icon">⌘</span><div><small>GITHUB</small><a href="https://github.com/archnakumari-in" target="_blank" rel="noopener">github.com/archnakumari-in ↗</a></div></div>
<div class="contact-direct"><span class="direct-icon">in</span><div><small>LINKEDIN</small><a href="https://www.linkedin.com/in/archna-kumari-1246942a6/" target="_blank" rel="noopener">Archna Kumari ↗</a></div></div>
<div class="availability"><span class="pulse-dot"></span> OPEN TO NEW PROJECTS</div></div>{form}</div></section>'''
w("contact.html",page("contact.html",f"Contact | {NAME}",ct))

# ABOUT (last page): founder + team
def dev(t): return f'<a class="dev reveal" href="{t[0]}.html"><div class="dp"><img src="{t[3]}" alt="{t[1]}" style="object-position:{t[4]}" loading="lazy"></div><h3>{t[1]}</h3><p>{t[2]}</p></a>'
ab=f'''<section class="section page-hero"><p class="overline">ABOUT US</p><h1>The people behind<br><span class="gradient-text">{NAME}.</span></h1></section>
<section class="section"><div class="founder"><div class="founder-img reveal"><img src="assets/ramchandra-founder.jpg" alt="Mr. Ramchandra, Founder of {NAME}"><div class="photo-tag"><span class="tag-dot"></span> FOUNDER · {NAME.upper()}</div></div>
<div class="reveal delay-1"><p class="role">FOUNDER</p><h2>Mr. Ramchandra</h2><p class="body-copy"><strong>Founder of {NAME}.</strong> He leads the company with one belief: technology should make business simpler, clearer and better. Under his vision the team delivers websites, web applications and IT solutions with honest communication and on-time delivery.</p><p class="body-copy">Innovate with new ideas. Integrate the right tools. Deliver results clients can trust.</p>
<div class="hero-actions"><a class="button button-primary" href="contact.html">Work with us <span>↗</span></a><a class="text-link" href="projects.html">See our projects <span>→</span></a></div></div></div>
<div class="team-title reveal"><p class="overline">OUR TEAM</p><h2>Meet our <span class="gradient-text">developers.</span></h2><p class="heading-note" style="margin:0 auto">Select a developer to open their profile.</p></div>
<div class="devs">{"".join(dev(t) for t in TEAM)}</div></section>{CTA}'''
w("about.html",page("about.html",f"About Us | {NAME}",ab))

# TEAM PROFILES
for i,t in enumerate(TEAM):
    nx=TEAM[(i+1)%3]; pv=TEAM[i-1]; first=t[1].split()[0]; last=t[1].split()[1]
    bio=f"{t[1]} is a {t[2]} at <strong>{NAME}</strong>, part of the team that designs and builds websites, web applications and digital products for clients."
    if t[0]=="archna-kumari": bio=f"Archna Kumari is a <strong>Full Stack Developer</strong> at <strong>{NAME}</strong>. She builds complete products, from responsive front-end websites to Spring Boot APIs, and has delivered live projects such as SmartSheet Solutions, Priyanka Beauty Parlour, ELORA Salon, AutoCare Garage, The Urban Table and CarePlus Clinic."
    fsrc,fst,fpos=t[3],"",t[4]
    if t[0]=="archna-kumari": fsrc,fst,fpos="assets/team/archna-full.jpg","aspect-ratio:9/16;max-width:380px;margin:0 auto;","center"
    b=f'''<section class="section profile-hero" style="padding-top:150px"><a class="back-link" href="about.html">← BACK TO ABOUT US</a><div class="profile-grid">
<div class="profile-photo-wrap reveal"><div class="photo-frame profile-frame" style="{fst}"><img src="{fsrc}" alt="{t[1]}" class="founder-photo" style="object-position:{fpos}"><div class="photo-shine"></div></div></div>
<div class="profile-copy reveal delay-1"><p class="overline">{t[2].upper()}</p><h1>{first}<br><span class="gradient-text">{last}</span></h1><p class="body-copy">{bio}</p>
<dl class="detail-list"><div><dt>Name</dt><dd>{t[1]}</dd></div><div><dt>Role</dt><dd>{t[2]}</dd></div><div><dt>Company</dt><dd>{NAME}</dd></div></dl>
<div class="hero-actions"><a class="button button-primary" href="contact.html">Start a project <span>↗</span></a><a class="text-link" href="projects.html">View projects <span>→</span></a></div></div></div>
<nav class="profile-pager" aria-label="Team"><a href="{pv[0]}.html"><small>← PREVIOUS</small><b>{pv[1]}</b></a><a class="next" href="{nx[0]}.html"><small>NEXT →</small><b>{nx[1]}</b></a></nav></section>'''
    w(f"{t[0]}.html",page(f"{t[0]}.html",f"{t[1]} | {t[2]} | {NAME}",b))
