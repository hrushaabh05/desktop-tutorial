import os
import os.path
OUT=os.path.dirname(os.path.abspath(__file__))
BLUE='#178af0'; NAVY='#0d1272'; INDIGO='#141ba7'; VIOLET='#4d53ca'; INK='#222222'; GREY='#5f6470'; LIGHT='#f2f6fc'; LINE='#dbe3ef'
FONT="'Poppins',Arial,Helvetica,sans-serif"
LOGO='https://www.syselectechnologies.in/wp-content/uploads/2022/04/Asset-1.png'
RFQ='https://syselectechnologies.in/rfq.html'

def utm(url,camp,content):
    sep='&' if '?' in url else '?'
    return f"{url}{sep}utm_source=email&utm_medium=email&utm_campaign={camp}&utm_content={content}"

def button(text,href,bg=BLUE,color='#ffffff'):
    return f'''<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:0 auto;"><tr><td align="center" bgcolor="{bg}" style="border-radius:30px;">
<a href="{href}" style="display:inline-block;padding:14px 34px;font-family:{FONT};font-size:15px;font-weight:600;color:{color};text-decoration:none;border-radius:30px;">{text}</a></td></tr></table>'''

def chip(text,href,bg='#ffffff',color=NAVY,border=BLUE):
    return f'<a href="{href}" style="display:inline-block;margin:4px 3px;padding:9px 16px;border:2px solid {border};border-radius:22px;background:{bg};font-family:{FONT};font-size:13px;font-weight:600;color:{color};text-decoration:none;">{text}</a>'

def stats(items):
    w=int(100/len(items))
    cells=''.join(f'''<td width="{w}%" align="center" style="padding:18px 6px;border-right:1px solid {LINE};">
<div style="font-family:{FONT};font-size:28px;font-weight:700;color:{BLUE};line-height:1;">{n}</div>
<div style="font-family:{FONT};font-size:12px;color:{GREY};padding-top:6px;line-height:1.4;">{l}</div></td>''' for n,l in items)
    cells=cells[::-1].replace(f'border-right:1px solid {LINE};'[::-1],'',1)[::-1]
    return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{LIGHT};border-radius:12px;"><tr>{cells}</tr></table>'

def h2(t,kicker=None):
    k=f'<div style="font-family:{FONT};font-size:11px;letter-spacing:2px;text-transform:uppercase;color:{BLUE};font-weight:700;padding-bottom:6px;">{kicker}</div>' if kicker else ''
    return f'{k}<div style="font-family:{FONT};font-size:21px;font-weight:700;color:{NAVY};line-height:1.3;padding-bottom:10px;">{t}</div>'

def p(t,size=15,color=INK,pad=14,align='left'):
    return f'<div style="font-family:{FONT};font-size:{size}px;line-height:1.65;color:{color};padding-bottom:{pad}px;text-align:{align};">{t}</div>'

def section(inner,bg='#ffffff',pad='28px 36px'):
    return f'<tr><td style="background:{bg};padding:{pad};">{inner}</td></tr>'

def cards(items,cols=2):
    """items: (icon,title,text,linktext,href,accent)"""
    rows=''
    for i in range(0,len(items),cols):
        tds=''
        for icon,title,text,lt,href,acc in items[i:i+cols]:
            link=f'<div style="padding-top:10px;"><a href="{href}" style="font-family:{FONT};font-size:13px;font-weight:700;color:{acc};text-decoration:none;">{lt} &rarr;</a></div>' if lt else ''
            tds+=f'''<td width="{int(100/cols)}%" valign="top" style="padding:6px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border:1px solid {LINE};border-top:4px solid {acc};border-radius:10px;background:#ffffff;"><tr><td style="padding:18px 16px;">
<div style="width:40px;height:40px;line-height:40px;border-radius:20px;background:{acc};color:#ffffff;text-align:center;font-family:{FONT};font-size:18px;font-weight:700;">{icon}</div>
<div style="font-family:{FONT};font-size:15px;font-weight:700;color:{NAVY};padding:12px 0 6px;">{title}</div>
<div style="font-family:{FONT};font-size:13px;line-height:1.55;color:{GREY};">{text}</div>{link}</td></tr></table></td>'''
        rows+=f'<tr>{tds}</tr>'
    return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0">{rows}</table>'

def steps(items):
    tds=''
    for n,(t,s) in enumerate(items,1):
        tds+=f'''<td valign="top" align="center" width="{int(100/len(items))}%" style="padding:0 6px;">
<div style="width:44px;height:44px;line-height:44px;margin:0 auto;border-radius:22px;background:{NAVY};color:#fff;font-family:{FONT};font-weight:700;font-size:17px;">{n}</div>
<div style="font-family:{FONT};font-size:14px;font-weight:700;color:{NAVY};padding-top:10px;">{t}</div>
<div style="font-family:{FONT};font-size:12px;color:{GREY};line-height:1.5;padding-top:4px;">{s}</div></td>'''
    return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>{tds}</tr></table>'

def signature():
    return f'''<table role="presentation" cellpadding="0" cellspacing="0" style="border-top:1px solid {LINE};width:100%;"><tr><td style="padding-top:18px;">
<div style="font-family:{FONT};font-size:14px;color:{INK};">Kind regards,</div>
<div style="font-family:{FONT};font-size:16px;font-weight:700;color:{NAVY};padding-top:8px;">Hrushaabh Mishra</div>
<div style="font-family:{FONT};font-size:13px;color:{GREY};">Director, Syselec Technologies Pvt. Ltd.</div>
<div style="font-family:{FONT};font-size:13px;padding-top:6px;"><a href="tel:+918108123468" style="color:{BLUE};text-decoration:none;">+91 81081 23468</a> &nbsp;|&nbsp; <a href="mailto:md@syselec.net" style="color:{BLUE};text-decoration:none;">md@syselec.net</a></div></td></tr></table>'''

def page(title,preheader,kicker,headline,sub,cta_text,cta_href,body_rows,camp):
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="x-apple-disable-message-reformatting"><title>{title}</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap" rel="stylesheet">
<style>@media only screen and (max-width:620px){{.wrap{{width:100%!important}} .px{{padding-left:20px!important;padding-right:20px!important}} .stack td{{display:block!important;width:100%!important}} .hero h1{{font-size:26px!important}}}}</style>
</head>
<body style="margin:0;padding:0;background:#e9eef6;">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;">{preheader}&#8199;&#65279;&#847;&#8199;&#65279;&#847;&#8199;&#65279;&#847;</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#e9eef6;"><tr><td align="center" style="padding:24px 10px;">
<table role="presentation" class="wrap" width="600" cellpadding="0" cellspacing="0" style="width:600px;max-width:600px;background:#ffffff;border-radius:14px;overflow:hidden;">
<tr><td style="padding:18px 36px;background:#ffffff;border-bottom:3px solid {BLUE};" class="px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
<td><a href="{utm('https://www.syselectechnologies.in/',camp,'logo')}"><img src="{LOGO}" width="150" alt="Syselec Technologies" style="display:block;border:0;width:150px;height:auto;"></a></td>
<td align="right" style="font-family:{FONT};font-size:12px;font-weight:600;color:{NAVY};letter-spacing:1px;">TESTING REDEFINED</td></tr></table></td></tr>
<tr><td class="hero px" bgcolor="{NAVY}" style="background:{NAVY};background-image:linear-gradient(135deg,{NAVY} 0%,{INDIGO} 55%,{BLUE} 100%);padding:44px 36px 40px;">
<div style="font-family:{FONT};font-size:12px;letter-spacing:2px;text-transform:uppercase;color:#9fd0ff;font-weight:700;">{kicker}</div>
<h1 style="margin:12px 0 12px;font-family:{FONT};font-size:31px;line-height:1.25;color:#ffffff;font-weight:700;">{headline}</h1>
<div style="font-family:{FONT};font-size:16px;line-height:1.6;color:#dbe9ff;padding-bottom:24px;">{sub}</div>
<table role="presentation" cellpadding="0" cellspacing="0"><tr><td bgcolor="#ffffff" style="border-radius:30px;"><a href="{cta_href}" style="display:inline-block;padding:14px 30px;font-family:{FONT};font-size:15px;font-weight:700;color:{NAVY};text-decoration:none;border-radius:30px;">{cta_text} &rarr;</a></td></tr></table>
</td></tr>
{body_rows}
<tr><td bgcolor="{NAVY}" style="background:{NAVY};padding:26px 36px;" class="px">
<div style="font-family:{FONT};font-size:13px;color:#ffffff;font-weight:600;">Syselec Technologies Pvt. Ltd.</div>
<div style="font-family:{FONT};font-size:12px;line-height:1.6;color:#aab4e6;padding-top:4px;">D-7/5, MIDC Wagle Estate, Indira Nagar, Off Road No.33, Thane West, Maharashtra 400604, India</div>
<div style="font-family:{FONT};font-size:12px;padding-top:10px;">
<a href="https://www.linkedin.com/company/79058362/" style="color:#9fd0ff;text-decoration:none;">LinkedIn</a> &nbsp;&middot;&nbsp;
<a href="https://www.facebook.com/SyselecTechnologies/" style="color:#9fd0ff;text-decoration:none;">Facebook</a> &nbsp;&middot;&nbsp;
<a href="https://instagram.com/syselec.in" style="color:#9fd0ff;text-decoration:none;">Instagram</a> &nbsp;&middot;&nbsp;
<a href="{utm('https://www.syselectechnologies.in/',camp,'footer')}" style="color:#9fd0ff;text-decoration:none;">syselectechnologies.in</a></div>
<div style="font-family:{FONT};font-size:11px;line-height:1.6;color:#8790c8;padding-top:14px;">You're receiving this because you've been in touch with Syselec Technologies.
<a href="{{{{unsubscribe_link}}}}" style="color:#9fd0ff;">Unsubscribe</a> or reply UNSUBSCRIBE.</div>
</td></tr>
</table></td></tr></table></body></html>'''

def write(name,html):
    open(os.path.join(OUT,name),'w').write(html)

# ---------- SF6 ----------
c='20261222-sf6'; u=lambda x:utm(RFQ,c,x)
rows=section(p('Dear Sir/Madam,')+p('SF6 keeps your GIS and circuit breakers insulated and arc-free only as long as the gas stays <b>in the equipment, dry and pure</b>. A slow leak or moisture in the gas can mean low-pressure alarms, lockouts and unplanned outages. And because SF6 is one of the most potent greenhouse gases, <b>every leak counts</b>.',pad=4),pad='32px 36px 8px')
rows+=section(h2('One team for the whole SF6 cycle','Detect &middot; Repair &middot; Check &middot; Recover')+cards([
 ('1','Leak detection','Pinpoint leaks on flanges, valves and gas compartments, so they can be fixed fast.','Quote for leak detection',u('leak-detection'),BLUE),
 ('2','Leak repair','A patented resin-based repair that can seal leaks while equipment stays charged and energised. No shutdown just to fix a leak.','Quote for leak repair',u('leak-repair'),VIOLET),
 ('3','Dew point &amp; gas quality','Check moisture and purity of the gas, so you know exactly when it needs treatment.','Quote for gas testing',u('dew-point'),INDIGO),
 ('4','Gas carts','Evacuate, filter, store and refill SF6 during maintenance. Recover and reuse it instead of venting.','Quote for gas carts',u('gas-cart'),NAVY)]).replace('One partner for the whole SF6 cycle','One team for the whole SF6 cycle'))
rows+=section(h2('What is your biggest SF6 headache right now?','30-second poll')+p('Tap one. It takes you straight to our quote form, and tells us what to send you.',size=14,color=GREY)+
 '<div style="text-align:center;">'+chip('Low-pressure alarms',u('poll-alarms'))+chip('Leak we can&#39;t shut down for',u('poll-energised-leak'))+chip('Moisture in the gas',u('poll-moisture'))+chip('Gas recovery during overhaul',u('poll-recovery'))+'</div>',bg=LIGHT)
rows+=section(h2('Budgeting before 31 March?')+p('Tell us your equipment and requirement, and we will send you the details and a quote. Select <b>&ldquo;SF6 Gas Purification / Leak Repair&rdquo;</b> on the form.')+button('Request a quote',u('main-cta'))+'<div style="height:26px"></div>'+signature())
write('sf6-gas-solutions.html',page('SF6 gas solutions | Syselec','Find and repair SF6 leaks, check gas quality, recover gas: Syselec for GIS and breakers.',
 'SF6 gas solutions','Find SF6 leaks before they trip your breaker','Leak detection, leak repair (even while energised), dew point testing and gas carts for GIS and SF6 breakers.','Request a quote',u('hero'),rows,c))

# ---------- FMEA ----------
c='20261222-fmea'; A='https://syselectechnologies.in/FMEA-lead-management/'; u=lambda x:utm(A,c,x)
rows=section(p('Dear Sir/Madam,')+p('Most plants have an FMEA on file for every product and process. Fewer can say those FMEAs are still <b>finding risks before they reach the line or the customer</b>. A completed FMEA and an effective FMEA are not always the same thing.',pad=4),pad='32px 36px 8px')
rows+=section(h2('Quick pulse check: how would your team answer?','Try it now')+
 ''.join(f'''<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-bottom:10px;background:#ffffff;border:1px solid {LINE};border-radius:10px;"><tr>
<td style="padding:14px 16px;font-family:{FONT};font-size:14px;color:{INK};line-height:1.5;"><b style="color:{BLUE};">Q{i}.</b> {q}</td>
<td align="right" style="padding:10px 14px;white-space:nowrap;">{chip('Yes',u(f'q{i}-yes'))}{chip('Not sure',u(f'q{i}-notsure'),bg=BLUE,color='#ffffff')}</td></tr></table>''' for i,q in enumerate([
 'Were your FMEAs reviewed after the last customer complaint or field failure?',
 'Do you prioritise actions with AIAG&ndash;VDA Action Priority, not only RPN?',
 'Can you show which FMEA actions actually reduced risk last year?'],1))+
 p('Any &ldquo;Not sure&rdquo;? The full assessment shows you where the hidden risks sit.',size=13,color=GREY,pad=0),bg=LIGHT)
rows+=section(stats([('25','questions'),('~10','minutes'),('50','maximum score'),('Free','no cost')]))
rows+=section(h2('From score to action in three steps')+steps([('Assess','Answer 25 questions online'),('Score','See strengths and hidden risks'),('Review','Book a 60-minute Hidden-Risk Review with our team')])+'<div style="height:24px"></div>'+button('Take the free assessment',u('main-cta')),pad='8px 36px 28px')
rows+=section(p('The assessment comes from the team behind <b>FMEA Executive</b>, our Design and Process FMEA software, based on the AIAG FMEA manual (4th edition) and supporting AIAG&ndash;VDA Action Priority. Useful for heads of quality, engineering, reliability and plant leadership, and for APQP, DFMEA and PFMEA teams.',size=14,color=GREY)+signature())
write('fmea-maturity-assessment.html',page('FMEA Maturity Assessment | Syselec','25 questions, about 10 minutes, max score 50. See where hidden risks sit in your FMEAs.',
 'Free FMEA Maturity Assessment','Completed FMEA or effective FMEA?','Find out in about 10 minutes, with a free 25-point check of your FMEA practice.','Take the free assessment',u('hero'),rows,c))

# ---------- Hot-line ----------
c='20261222-hotline'; K='https://www.syselectechnologies.in/ohe-maintenance-hot-line-tools/'; u=lambda x:utm(K,c,x)
rows=section(p('Dear Sir/Madam,')+p('Every planned shutdown for line maintenance means consumers without supply and pressure on the crew to finish quickly. <b>Live-line (hot-line) working</b> lets trained crews maintain energised lines, so many jobs are done without taking the line out of service, as long as the tools are right for the job and for the crew&#39;s safety.',pad=4),pad='32px 36px 8px')
rows+=section(stats([('168','products'),('13','categories'),('IEC &amp; ASTM','many items designed to these codes')]),pad='8px 36px 20px')
cats=[('Hot sticks &amp; temporary grounding','hot-sticks'),('Insulated hand tools','hand-tools'),('Insulated jumper tools','jumpers'),('Insulating cover-up','cover-up'),('Insulated scaffolds &amp; ladders','scaffolds'),('Bare-hand equipment','bare-hand'),('Compact networks','compact'),('Conductor support','conductor'),('De-energized network equipment','de-energized'),('Load handling','load'),('Instruments &amp; meters','instruments'),('Tool bags &amp; warning spheres','bags-spheres')]
rows+=section(h2('What is on your crew&#39;s job list this season?','Pick a category')+p('Tap what your crew needs most: it opens the catalogue, and tells us which tools to highlight for you.',size=14,color=GREY)+'<div style="text-align:center;">'+''.join(chip(n,u('cat-'+k)) for n,k in cats)+'</div>',bg=LIGHT)
rows+=section(h2('Plan purchases before 31 March')+p('Browse the catalogue and use <b>&ldquo;Request a Quote&rdquo;</b> on the items you need. Our team will reply with the details for your requirement.')+button('Browse the catalogue',u('main-cta'))+'<div style="height:26px"></div>'+signature())
write('hotline-tools.html',page('OHE hot-line tools | Syselec','Hot sticks, insulated tools, cover-up and grounding: 168 products in one catalogue.',
 'OHE maintenance hot-line tools','Live-line maintenance without the shutdown','168 hot-line tools across 13 categories, in one catalogue, ready for your quote request.','Browse the catalogue',u('hero'),rows,c))

# ---------- Simulator ----------
c='20261222-simulator'; L='https://www.syselectechnologies.in/iec-61850-training-simulation/'; uq=lambda x:utm(RFQ,c,x); ul=lambda x:utm(L,c,x)
rows=section(p('Dear Sir/Madam,')+p('Students and young engineers understand power systems best when they can <b>work on them with their own hands</b>, not only read about them. A good lab connects classroom theory to how a real network is run and controlled.',pad=4),pad='32px 36px 8px')
rows+=section(cards([
 ('&#9881;','Modular &amp; mobile','A power-system lab that fits your space and moves where training happens.','',None,BLUE),
 ('&#9783;','SCADA module','Learners see how a real network is monitored and controlled.','',None,VIOLET),
 ('&#9733;','For students and engineers','Built for classrooms and for practising engineers alike.','',None,INDIGO)],cols=3),pad='8px 30px 20px')
rows+=section(h2('Which one are you?','Choose your path')+cards([
 ('A','Head of department / training manager','Finalising lab budgets before 31 March? Get the details and a quote for your requirement.','Request a quote',uq('path-hod'),BLUE),
 ('B','Faculty or student','Start today with our free IEC 61850 virtual lab: 64 experiments, no cost.','Open the free lab',ul('path-student'),VIOLET)]),bg=LIGHT)
rows+=section(h2('Inside the free IEC 61850 lab','64 experiments')+'<div style="text-align:center;">'+''.join(chip(t,ul('topic-'+t.split()[0].lower()),bg=LIGHT,border=LINE) for t in ['GOOSE','Sampled values','SCL','Time sync','Testing','Cybersecurity','DER integration','Migration'])+'</div>',pad='24px 36px 8px')
rows+=section(p('Select <b>&ldquo;Power System Training Simulator&rdquo;</b> on our RFQ form and we will send you the details and a quote.',align='center')+button('Request a quote',uq('main-cta'))+'<div style="height:26px"></div>'+signature())
write('training-simulator.html',page('Power System Training Simulator | Syselec','Modular, mobile, SCADA-linked. Start free with our 64-experiment IEC 61850 virtual lab.',
 'Power System Training Simulator','A hands-on power-system lab for your students','Modular, mobile and SCADA-linked, so theory meets how a real network is run.','Request a quote',uq('hero'),rows,c))
print('ok')
