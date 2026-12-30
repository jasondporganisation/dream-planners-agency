from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
import sys
NAVY=RGBColor(0x14,0x2B,0x4C); TEAL=RGBColor(0x1F,0x8A,0x8A); GREY=RGBColor(0x44,0x4B,0x55); LIGHT=RGBColor(0xF3,0xF5,0xF8)
p=Presentation(); p.slide_width=Inches(13.333); p.slide_height=Inches(7.5)
blank=p.slide_layouts[6]
def box(s,x,y,w,h,fill):
    r=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,x,y,w,h); r.fill.solid(); r.fill.fore_color.rgb=fill; r.line.fill.background(); return r
def text(s,x,y,w,h,lines,size=24,color=GREY,bold=False):
    tb=s.shapes.add_textbox(x,y,w,h); tf=tb.text_frame; tf.word_wrap=True
    for i,l in enumerate(lines):
        para=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        b=bold
        if isinstance(l,tuple): l,b=l
        para.text=l; para.space_after=Pt(10)
        for r in para.runs: r.font.size=Pt(size); r.font.color.rgb=color; r.font.bold=b; r.font.name="Calibri"
    return tb
def logo(s,x,y,d=Inches(0.8),dark=False):
    c=s.shapes.add_shape(MSO_SHAPE.OVAL,x,y,d,d); c.fill.solid(); c.fill.fore_color.rgb=TEAL; c.line.fill.background()
    tf=c.text_frame; tf.text="DP"; r=tf.paragraphs[0].runs[0]; r.font.size=Pt(int(d/Inches(1)*24)); r.font.bold=True; r.font.color.rgb=RGBColor(255,255,255)
def slide(num,title,lines,notes,size=24):
    s=p.slides.add_slide(blank)
    box(s,0,0,p.slide_width,Inches(1.3),NAVY)
    box(s,0,Inches(1.3),Inches(0.25),Inches(6.2),TEAL)
    box(s,Inches(10.8),Inches(1.6),Inches(2.2),Inches(5.0),LIGHT)
    big=s.shapes.add_textbox(Inches(10.8),Inches(2.8),Inches(2.2),Inches(2)); t=big.text_frame; t.text=f"{num:02d}"
    t.paragraphs[0].runs[0].font.size=Pt(96); t.paragraphs[0].runs[0].font.bold=True; t.paragraphs[0].runs[0].font.color.rgb=RGBColor(0xC9,0xD6,0xE3)
    logo(s,Inches(12.2),Inches(0.25))
    text(s,Inches(0.6),Inches(0.3),Inches(12),Inches(0.9),[title],34,RGBColor(255,255,255),True)
    text(s,Inches(0.8),Inches(1.7),Inches(9.8),Inches(5),lines,size)
    text(s,Inches(0.6),Inches(6.9),Inches(12),Inches(0.4),[f"Dream Planners · Career preview 2027 · {num}/8"],12,TEAL)
    s.notes_slide.notes_text_frame.text=notes
# 1 title
s=p.slides.add_slide(blank); box(s,0,0,p.slide_width,p.slide_height,NAVY); box(s,Inches(9.5),0,Inches(3.833),p.slide_height,TEAL); box(s,Inches(0.6),Inches(4.3),Inches(2),Inches(0.08),TEAL)
logo(s,Inches(0.6),Inches(0.8),Inches(1.4))
text(s,Inches(0.6),Inches(2.2),Inches(8.6),Inches(2),["Is a career in financial planning right for you?"],40,RGBColor(255,255,255),True)
text(s,Inches(0.6),Inches(4.6),Inches(8.6),Inches(1.5),["An honest conversation · Dream Planners","What the job is, what it costs to start, and what the first year is really like"],22,RGBColor(0xDD,0xE6,0xF0))
s.notes_slide.notes_text_frame.text=("I'm not going to tell you how much you'll earn, because it varies hugely and I can't predict it for you. "
 "What I can do is tell you what the job is, what it costs to start, and what the first year is really like. "
 "If by the end you think it's not for you, that's a good outcome too.")
slide(2,"What the job is",[("Understand → Analyse → Recommend → Review",True),"Areas: protection · health · savings · retirement","National schemes are part of the job: CPF, MediShield Life, CareShield Life","Sometimes the right answer is: you're already covered, buy nothing","Also: admin, compliance records, follow-ups, and constant learning"],
 "Made-up example: a couple in their thirties with a new baby. What happens if one income stops, how hospital bills are covered, what CPF already does. Stress fact-find and needs-based advice.")
slide(3,"The licensing path",["1. Meet MAS minimums: 21+ at appointment; A Level / IB / poly diploma / degree (MAS Notice FAA-N26)","2. Pass CMFAS at the Singapore College of Insurance: RES5, M9, M9A (+ HI for health insurance)","3. Fit and proper checks, appointment by the principal, name on the MAS register","4. Then, and only then, advise clients. At least 30 hours of CPD every year after that"],
 "Before step 4, nobody advises anyone, not even family. MAS has banned people for advising without being appointed. RES5 is the big one: 150 questions, 3 hours, Part II needs 80%. Plan real study time.",22)
slide(4,"A realistic first year",[("Months 1–2:",True),"Study, exams (maybe a resit), training, role-play",("Months 2–3:",True),"First client meetings with your mentor in the room",("Months 4–12:",True),"Building a client base, mostly through people you know and referrals. Some months are quiet."],
 "Rejection is normal. Some people leave in the first year. No Singapore figure is published; one Korean regulator figure put 13-month retention at life insurers at about 41.5% in 2021 (not Singapore). That's why we'd rather you decide carefully now.",22)
slide(5,"Costs and how income works",[("CMFAS exam fees (SCI, non-member, weekday, first attempts):",True),"RES5 S$218.00 · M9 S$130.80 · M9A S$130.80 · HI S$109.00 · Total S$588.60","Resits cost the same again",("Income:",True),"Commission-based, variable and not guaranteed","Other costs: transport, phone, time without a fixed salary"],
 "Reimbursement depends on the principal's current written scheme; we'll show you the written terms before you commit. Do NOT state any reimbursement or allowance amount. If asked how much people earn: 'It genuinely varies and I'm not allowed to make promises. We can walk through the principal's written terms.' Fees from SCI exam pages, checked Nov 2026; re-check before use.",22)
slide(6,"Who does well, who doesn't",[("Does well:",True),"Curious, disciplined, likes people, OK with rejection, honest even when it costs a sale",("Struggles:",True),"Needs a fixed salary now, wants quick money, dislikes admin and rules"],
 "If you need a steady monthly salary in the next year, this may not be the right time, and that's OK. The people who last care about getting it right for the client more than closing.")
slide(7,"What Dream Planners gives you",["A named mentor and weekly one-to-one coaching","A structured 90-day plan linked to your exams and our training pack","Role-play before real clients; your mentor in the room for first meetings","Check-ins at Day 7, 30, 60 and 90 on skills, habits, quality and wellbeing, never income targets","A small intake, sized to what we can properly supervise"],
 "Mention the 90-day onboarding plan (05-onboarding-90-days.md) and that the honest career preview handout covers costs and support.",22)
slide(8,"Your questions, and next steps",["Ask us anything, including the awkward questions","Take home: the one-page honest career preview","Before you commit: you'll see the principal's written terms (exam reimbursement, any allowance, any clawback)","No pressure. Deciding it's not for you is a fine outcome"],
 "Prepared answers. 'Is it MLM?': 'No. Representatives are appointed by a licensed insurer and must be on the MAS register before advising. A representative's own income comes from advising clients. If you'd like to know how team leaders are paid, we'll explain it from the principal's written terms.' Do not deny that leaders may earn on team business. 'Do I have to sell to friends?': 'Many start with people they know, but you never pressure anyone; no is a fine answer.' 'Part-time?': depends on the principal's rules.",22)
p.save(sys.argv[1])
