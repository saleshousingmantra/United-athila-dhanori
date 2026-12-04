#!/usr/bin/env python3
"""Adds fact-bound sections to guide pages that were under 500 words (checklist threshold). Idempotent: the block is wrapped in
<!--ext-->...<!--/ext--> and replaced on each run. retrofit.py calls it LAST so regenerated pages keep it.
Rules: no price, date, review or distance that is not already on the site. Figures marked 'our arithmetic' are computed from the cost sheet table."""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXTRA = {}


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def ol(items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


EXTRA["blog/united-athila/united-athila-price-list"] = """
<h2 id="how-total-builds">How each total is built</h2>
<p>Every row follows the same steps: the agreement value, plus stamp duty at 7% of it, plus ₹30,000 registration, plus GST at 5% of it. For the 779 sq ft 2 BHK that is ₹75,25,000 plus ₹5,26,750 plus ₹30,000 plus ₹3,76,250, which gives ₹84,58,000. You can check any other row the same way, and if a figure does not add up, ask the sales team to explain.</p>
<h2 id="rate-per-sqft">Rate per sq ft of carpet area</h2>
<p>As our arithmetic on the table, the agreement value works out to about ₹9,660 per sq ft of carpet area for the 779 sq ft 2 BHK and the 1,059 sq ft 3 BHK alike, and the all-inclusive total to about ₹10,850 per sq ft across the rows we checked. A near-constant rate means the price moves with carpet area, so the bigger homes cost more mainly because they are bigger. Compare these figures with another project on the same all-inclusive basis.</p>
<h2 id="not-included">What the cost sheet does not show</h2>
""" + ul(["Maintenance deposit and monthly maintenance.", "Parking, if charged separately.", "Club and amenity charges, if any.", "Interiors, moving and loan processing fees."]) + """
<p>Ask for these in writing before you compare totals. Use the <a href="../../buying-guides/how-to-read-a-cost-sheet/">cost sheet guide</a> and the <a href="../../../total-flat-cost-calculator/">total cost calculator</a> to add them.</p>"""

EXTRA["blog/united-athila/united-athila-amenities"] = """
<h2 id="running-costs">Amenities and maintenance</h2>
<p>A swimming pool, a gymnasium and a clubhouse need staff, power and cleaning, and these costs usually return to residents as monthly maintenance. Ask what the monthly charge per sq ft is expected to be, what it covers and how much deposit is taken. Compare it with other projects, because a long list of amenities with a high maintenance charge is not always better value.</p>
<h2 id="by-household">Which amenities matter to which household</h2>
""" + ul(["Families with children: the kids' play area, landscaped gardens and indoor games.", "Senior residents: the senior citizen zone, the jogging track and the yoga deck.", "Fitness-minded residents: the gymnasium, the swimming pool and the jogging track.", "Working professionals: the multipurpose hall and the clubhouse for guests and events."]) + """
<h2 id="ready-when">When will they be ready</h2>
<p>The page says the list is indicative and subject to final sanctioned plans. Ask which amenities are ready at possession and which come later, and ask for the answer in writing. Renders are artist's impressions, so ask to see the sanctioned amenity plan and the tower you are considering on it.</p>
<h2 id="visit-check">Checking on a visit</h2>
<p>On a site visit, look at the clubhouse area, the podium and the entrance, and ask where each amenity sits relative to your tower. The <a href="../../../united-athila-site-visit-guide/">site visit guide</a> lists more questions.</p>"""

EXTRA["blog/united-athila/united-athila-floor-plans"] = """
<h2 id="total-vs-carpet">Carpet area against the larger figure</h2>
<p>The cost sheet also shows a larger figure that includes a share of common areas. When you compare Athila with another project, compare carpet area to carpet area, and divide the all-inclusive total by it. Our arithmetic on the cost sheet gives about ₹10,850 per sq ft of carpet area, but confirm it for the exact unit you want.</p>
<h2 id="plan-steps">Reading a plan in five steps</h2>
""" + ol(["Find the tower and floor so you know which plan applies.", "Read the area table and check the carpet area against the cost sheet.", "Walk through the home from the entrance and note what you meet first.", "Check door and window positions and how bedrooms and bathrooms relate.", "Place your largest furniture on the plan at the same scale."]) + """
<h2 id="which-type">Which type suits whom</h2>
<p>A 2 BHK suits couples and small families, a 2.5 BHK adds a flexible room for work or a nursery, and a 3 BHK suits families who need a room each. Read the <a href="../../buying-guides/2-bhk-vs-2-5-bhk-vs-3-bhk/">comparison guide</a> for how to decide.</p>
<h2 id="refuge-floor">Why the 7th floor is a refuge floor</h2>
<p>The plan list includes a 7th (refuge) floor in several towers. A refuge floor is an area designed as a safe place during an emergency, so ask the sales team how it is used and which units, if any, sit on that level.</p>"""

EXTRA["blog/united-athila/united-athila-rera-details"] = """
<h2 id="what-to-read">What to read on the registration page</h2>
""" + ol(["The promoter's name and whether it matches the agreement and brochure.", "The project address and the area, which should match Survey No. 6, Hissa No. 2, Dhanori.", "The number of towers and units registered, which you can compare with Towers G, H, I and J.", "The proposed completion date and any extension recorded.", "The designated bank account, which is where your instalments should go.", "Any complaints or orders recorded against the project."]) + """
<h2 id="phases">Towers and phases</h2>
<p>Large projects are sometimes registered in phases. Ask whether the number PM1260002602534 covers the tower you are considering, and if it does not, ask for the number that does.</p>
<h2 id="before-agreement">Before you sign the agreement</h2>
<p>Check that the area, price, payment schedule, possession date and amenities in the agreement match the registration and the cost sheet. A property lawyer should read it with you. RERA puts the promoter's declared plan on record, but it does not by itself guarantee delivery, so keep a copy of every document you receive.</p>"""

EXTRA["blog/united-athila/united-athila-pune-overview"] = """
<h2 id="what-to-do-next">How to use this overview</h2>
<p>Read the snapshot, then pick the three things that matter most to your household, such as the commute, the budget and the home type. Open the <a href="../united-athila-price-list/">price list</a> for the budget, the <a href="../united-athila-floor-plans/">floor plans</a> for the home, and the <a href="../../locality/living-in-dhanori-pune/">locality guide</a> for the area.</p>
<h2 id="who-fits">Who the project fits</h2>
<p>The mix of 2, 2.5 and 3 BHK homes means the project can serve couples, small families and families that need a third room. Select commercial inventory is also listed, so the development is not only residential, and you may want to ask how the commercial and residential areas are separated.</p>
<h2 id="pre-launch">A project in pre-launch</h2>
<p>Because the project is described as being in pre-launch, plans and prices are indicative and may change. Read the <a href="../../buying-guides/what-is-pre-launch-and-early-bird-pricing/">pre-launch guide</a> and verify the registration before paying anything.</p>"""

EXTRA["blog/locality/hospitals-near-dhanori"] = """
<h2 id="two-levels">Plan for two levels of care</h2>
<p>Separate everyday care from emergencies. The local clinics and nursing homes listed are useful for routine visits, while the larger hospitals in Kharadi and on Nagar Road matter for serious events. Decide which hospital your family would go to in an emergency before you need it, and check the route from Dhanori Jakat Naka at different hours.</p>
<h2 id="household">Think about who lives in the home</h2>
<p>Families with young children will want paediatric cover, and households with older parents will care about cardiac care and a dependable ambulance. A person with a chronic condition may already have a preferred hospital, so measure the time to it, not only the distance.</p>
<h2 id="paperwork">Keep the paperwork ready</h2>
""" + ul(["Check which hospitals accept your health insurance for cashless claims.", "Save the hospital, ambulance and family doctor numbers on every phone at home.", "Keep medical records and insurance cards together.", "Ask the society how an ambulance gets access to the tower at night."]) + """
<h2 id="call-first">Call before you rely on a listing</h2>
<p>A listing shows a place exists, not that it offers the service you need. Call and ask about emergency hours, specialists and fees.</p>"""

EXTRA["blog/locality/schools-near-dhanori"] = """
<h2 id="shortlist">Build a shortlist in three steps</h2>
""" + ol(["Decide the board you want, such as CBSE or ICSE, and the grades you need.", "Mark each school on a map and test the route at school-run hours.", "Call or visit and ask about the fee, the admission process, the bus and any waiting list."]) + """
<h2 id="admission">Admission timing</h2>
<p>Admission dates, age cut-offs and fees change every year and differ between schools, so ask each school office for the current rules. Living near a school does not guarantee a seat, so do this before you book if schooling drives your move.</p>
<h2 id="visit">What to see on a visit</h2>
""" + ul(["Classrooms, playground and sports facilities.", "How children are dropped and collected, and how safe that area is.", "School bus routes and timings from Dhanori, and the cost.", "How the school communicates with parents."]) + """
<h2 id="plan-b">Have a second choice</h2>
<p>Keep at least two schools on your list in case a seat is not available, and check that both are within a practical distance of home.</p>"""

EXTRA["blog/locality/living-in-dhanori-pune"] = """
<h2 id="who-suits">Who the location suits</h2>
<p>Dhanori's position close to Viman Nagar, Lohegaon, Yerwada and Kalyani Nagar, and to the airport and Ramwadi metro station, suits households whose work or family ties are in East Pune. If your daily commute is to the west of Pune, test it carefully, because distances in Pune do not reflect travel times.</p>
<h2 id="locality-checklist">What to do on a locality visit</h2>
""" + ul(["Drive from Dhanori Jakat Naka to your workplace at your usual hour.", "Visit a school, a clinic and a grocery shop you would use.", "Ask residents about water supply and power cuts.", "Check the area at night and on a weekend."]) + """
<h2 id="airport-note">Living near an airport</h2>
<p>Being 4 to 5 km from the airport is convenient for frequent flyers, and it also means you should check the flight paths and noise at the times you are at home. Visit at different hours and ask nearby residents.</p>
<h2 id="more">More about the area</h2>
<p>Read the guides to <a href="../schools-near-dhanori/">schools</a>, <a href="../hospitals-near-dhanori/">hospitals</a> and <a href="../roads-metro-and-airport-near-dhanori/">roads, metro and the airport</a>.</p>"""

EXTRA["blog/locality/roads-metro-and-airport-near-dhanori"] = """
<h2 id="how-you-would-use">How you would use each option</h2>
<p>Think about which you would use most. A road commute depends on traffic and parking at the other end, the metro depends on how you reach Ramwadi station and how you get from the destination station, and the airport depends on your travel pattern. Most households use a mix, so check each leg.</p>
<h2 id="first-last-mile">The first and last mile</h2>
<p>A station is not the same as a station you can walk to. Count the time to reach Ramwadi by auto, bus or your own vehicle, the parking if you drive, and the walk at the far end. Compare the total journey, not only the distance.</p>
<h2 id="settle-on-site">Questions to settle on site</h2>
""" + ul(["How does the project entrance connect to the 24 m and 30 m roads?", "What is the traffic at the Dhanori Jakat Naka junction at 9 am and 6 pm?", "Where do autos and shared vehicles wait, and are they easy to get at night?", "Which bus routes serve the area and how often do they run?"]) + """
<h2 id="official">Confirm plans with official sources</h2>
<p>The page says a direct airport metro link is proposed, not operating. Rely on Pune Metro announcements for what is open today, because only what is operating counts when you move in.</p>"""

EXTRA["blog/buying-guides/2-bhk-vs-2-5-bhk-vs-3-bhk"] = """
<h2 id="five-years">Think five years ahead</h2>
<p>List who will live in the home in five years. If a child may need a room or a parent may move in, a larger type avoids a second move. If the household is stable, a 2 BHK keeps the loan and the EMI lower. Compare per sq ft of carpet area as well as the total.</p>
<h2 id="affordability">Test affordability, not eligibility</h2>
<p>A bank may offer more than you can repay comfortably. Use the <a href="../../../home-loan-emi-calculator/">EMI calculator</a> for each option and see what share of your income the EMI takes. Keep a reserve for maintenance and a period without income.</p>
<h2 id="difference">What the extra money buys</h2>
<p>From the cost sheet, the first 2.5 BHK costs about ₹5.6 lakh more than the first 2 BHK (₹90.22 lakh against ₹84.58 lakh, our arithmetic), and the first 3 BHK about ₹9.4 lakh more than the 2.5 BHK. Decide whether the extra room is worth that to you.</p>"""

EXTRA["blog/buying-guides/how-to-read-a-cost-sheet"] = """
<h2 id="check-math">Check the arithmetic yourself</h2>
<p>Take the agreement value and multiply by 0.07 for stamp duty and by 0.05 for GST, add ₹30,000 registration, and add all four. If your total differs from the sheet, ask why. Rates can change, so always use the figures on the sheet you are given, and ask for a fresh one if the date is old.</p>
<h2 id="extras">Lines that may be missing</h2>
""" + ul(["Maintenance deposit and the first year's maintenance.", "Parking, which may be a separate charge.", "Club and amenity membership.", "Legal and documentation fees.", "Loan processing fees if you borrow."]) + """
<h2 id="compare">Comparing two sheets</h2>
<p>Put the two sheets side by side, list each line, and divide each total by the carpet area. The lower figure gives more space for the money. Ask each sales team to explain any line the other sheet does not have, and read the <a href="../../united-athila/united-athila-price-list/">price list</a> for the Athila figures.</p>"""

EXTRA["blog/buying-guides/what-is-pre-launch-and-early-bird-pricing"] = """
<h2 id="benefits-risks">Benefits and risks</h2>
<p>The benefit of a pre-launch is a wider choice of units and a possible introductory price. The risks are that plans may change, the price may rise or fall, and the project may be at an early stage. Compare the introductory price with what the project would cost at a normal launch, and do not rely on a deadline alone.</p>
<h2 id="documents">Documents to ask for</h2>
""" + ul(["A receipt that states the amount, the purpose and the date.", "Refund terms in writing, including any deduction.", "A cost sheet that shows what the all-inclusive price covers.", "The RERA registration number and the declared possession date."]) + """
<h2 id="avoid">Mistakes to avoid</h2>
<p>Do not pay under pressure of a deadline, do not pay in cash, and do not assume that interest registered in pre-launch fixes a unit or a price unless it is written. Read the <a href="../how-to-read-a-cost-sheet/">cost sheet guide</a> and the <a href="../../united-athila/united-athila-rera-details/">RERA details</a> before you pay.</p>"""

EXTRA["total-flat-cost-calculator"] = """
<h2 id="how-to-use">How to use the calculator step by step</h2>
""" + ol(["Get the cost sheet for the exact unit in writing.", "Type each line into its own field and leave a field empty if it does not apply.", "Check the carpet area so that the per sq ft figure uses carpet area.", "Compare the total with your budget and the loan you can raise."]) + """
<h2 id="why-total">Why the total matters more than the base price</h2>
<p>A lower base price can hide higher parking, club or deposit charges, while a higher one may include them. Adding every line gives a total payable that you can compare across projects, and dividing it by carpet area gives a rate per sq ft that is easier to compare than a headline rate.</p>
<h2 id="after-possession">Costs after possession</h2>
<p>The calculator covers payments to the developer and the government. Plan separately for interiors, moving, furniture and monthly maintenance, and remember processing fees if you take a loan.</p>
<h2 id="record">Keep a record</h2>
<p>Take a screenshot of the result with the date and keep it with your cost sheet. If a figure changes later you can see which line moved. Next, use the <a href="../home-loan-emi-calculator/">EMI calculator</a> and read the <a href="../blog/buying-guides/how-to-read-a-cost-sheet/">cost sheet guide</a>.</p>"""

EXTRA["home-loan-emi-calculator"] = """
<h2 id="example">A worked example</h2>
<p>As our own illustration, take a loan of ₹80 lakh at 9% a year for 20 years. The monthly rate is 0.75% and there are 240 instalments, which gives an EMI of about ₹71,980 using the formula above, and a total repayment of about ₹1.73 crore, of which about ₹93 lakh is interest. This is an illustration, not an offer.</p>
<h2 id="tenure">What tenure does</h2>
<p>A longer tenure lowers the EMI and raises the total interest. Try the same loan at 15, 20 and 25 years and find where the EMI is comfortable without making the total too large. Ask whether your bank charges for part prepayment.</p>
<h2 id="rate">What a rate change does</h2>
<p>On a floating-rate loan the rate can move. Test the EMI at a rate one or two points above today's and check that you can still pay it. If you cannot, borrow less or pay more upfront.</p>
<h2 id="beyond">Beyond the EMI</h2>
<p>The EMI is only part of the monthly cost, because maintenance, parking and utilities come on top. Read the <a href="../home-loan-checklist-for-new-flat/">home loan checklist</a> and the <a href="../total-flat-cost-calculator/">total cost calculator</a>.</p>"""

EXTRA["home-loan-checklist-for-new-flat"] = """
<h2 id="sequence">A sensible sequence</h2>
""" + ol(["Check your credit score and clear any overdue dues.", "Ask two or three banks for in-principle eligibility.", "Choose the home and confirm the project is approved by your bank.", "Pay the token only after you have the cost sheet and the refund terms.", "Sign the agreement after a lawyer has read it, then submit the loan papers.", "Track each disbursement against the construction stage."]) + """
<h2 id="mistakes">Common mistakes</h2>
""" + ul(["Taking the maximum loan offered instead of what you can service comfortably.", "Ignoring the processing fee and prepayment terms when comparing rates.", "Forgetting that rent and EMI may overlap if possession is delayed.", "Not reading the sanction letter before accepting it."]) + """
<h2 id="after">After you get the loan</h2>
<p>Keep copies of every sanction letter, receipt and statement, and set a reminder for the date the full EMI starts. Test your numbers on the <a href="../home-loan-emi-calculator/">EMI calculator</a>.</p>"""

EXTRA["united-athila-site-visit-guide"] = """
<h2 id="after-visit">After the visit</h2>
<p>Within a day, write down what you saw, what you were told and what you still need. Compare the cost sheet with the <a href="../blog/united-athila/united-athila-price-list/">price list</a>, the plan with the <a href="../blog/united-athila/united-athila-floor-plans/">floor plans</a> and the registration with the <a href="../blog/united-athila/united-athila-rera-details/">RERA details</a>. Anything that does not match is a question for the sales team.</p>
<h2 id="carry">What to carry</h2>
""" + ul(["A notebook or phone for notes and photographs.", "Your budget and approximate loan eligibility.", "A measuring tape or the dimensions of your main furniture.", "A printed list of the questions above."]) + """
<h2 id="second">Why a second visit helps</h2>
<p>A first visit is often guided and brief. A second visit at a different hour shows traffic, noise and light as you would live with them. Walk to the nearest bus stop or shop and stand at the junction near Dhanori Jakat Naka at rush hour.</p>
<h2 id="plan-with-family">Plan it with the family</h2>
<p>Agree beforehand on the three things that matter most, and decide that nobody signs or pays on the day.</p>"""

EXTRA["united-athila-location-map"] = """
<h2 id="landmarks">Landmarks to anchor your search</h2>
<p>Use Dhanori Jakat Naka as your starting point, and save the linked places to one map list so you can compare times on the same day. The <a href="../blog/locality/living-in-dhanori-pune/">locality guide</a> gives approximate distances and the map gives the live time.</p>
<h2 id="walk">Walk the area</h2>
""" + ul(["Walk from the entrance to the nearest shop and bus stop.", "Note street lighting, footpaths and crossings.", "Look at what is being built on adjacent plots.", "Stand at the junction at rush hour and watch the traffic."]) + """
<h2 id="residents">Ask nearby residents</h2>
<p>Residents of nearby buildings can tell you about water supply, power cuts, flooding in the monsoon and noise. Their answers are more useful than any map.</p>"""

EXTRA["united-athila-brochure"] = """
<h2 id="order">Read the brochure in this order</h2>
""" + ol(["The disclaimer, to see what the developer does not promise.", "The area table, to see which areas are carpet and which are larger.", "The amenity list, to see which are marked as later phases.", "The specifications, to see brand names or only categories.", "The RERA number, which you should verify on the official site."]) + """
<h2 id="vs-agreement">Brochure versus agreement</h2>
<p>A brochure is marketing material. The agreement for sale is the document that binds both sides, so every figure you care about should appear in it. Compare the two line by line before signing.</p>
<h2 id="save">Keep a dated copy</h2>
<p>Save the version you received and note the date, so if a later version changes a number you can ask why. Read the <a href="../blog/united-athila/united-athila-price-list/">price list</a> alongside it.</p>"""

EXTRA["united-athila-possession-date"] = """
<h2 id="tower-wise">Tower-wise dates</h2>
<p>Where a project has several towers, completion often happens tower by tower. Ask for the declared date for the tower you are considering. The project has Towers G, H, I and J, so ask which are in the registration.</p>
<h2 id="request">What to request in writing</h2>
""" + ul(["The declared possession date and any extension recorded.", "The compensation clause for delay in the agreement.", "The expected date of the occupation certificate.", "The amenities that will be ready at handover."]) + """
<h2 id="buffer">Plan a buffer</h2>
<p>Plan finances as if possession could be later than declared, keep rent money for extra months, and avoid ending your lease too early. See the <a href="../blog/united-athila/united-athila-rera-details/">RERA details</a>.</p>"""

EXTRA["united-athila-reviews-is-it-worth-buying"] = """
<h2 id="scorecard">Make a simple scorecard</h2>
<p>Score each project on the same points: a verifiable RERA registration, the total cost per sq ft of carpet area, the location for your commute, amenities ready at handover, the developer's record and the clarity of the agreement. Give each a score from 1 to 5 and add them up, adjusting the weights to your own priorities.</p>
<h2 id="where">Where to look for information</h2>
""" + ul(["The MahaRERA website for registration, updates and complaints.", "Completed projects by the same developer, visited in person.", "Residents of nearby buildings and independent local brokers.", "Court and consumer forum records, which a lawyer can search for you."]) + """
<h2 id="no-verdict">We do not give a verdict</h2>
<p>Whether a project is worth buying depends on your budget, timeline and risk appetite. The <a href="../united-athila-possession-date/">possession date guide</a> helps you form your own view.</p>"""

EXTRA["carpet-area-vs-built-up-vs-super-built-up"] = """
<h2 id="method">A quick comparison method</h2>
<p>Take two offers and divide each total payable by the carpet area on the agreement. The lower figure gives more usable space for the money. Do not use the super built-up area, because its share of common areas differs between projects.</p>
<h2 id="rera-carpet">The RERA carpet area</h2>
<p>RERA defines carpet area as the net usable floor area, so a registered project should state the carpet area for each unit. Ask for the figure in the agreement and compare it with the brochure.</p>
<h2 id="next">Next steps</h2>
<p>See the <a href="../blog/united-athila/united-athila-floor-plans/">floor plans</a> and the <a href="../total-flat-cost-calculator/">total cost calculator</a>.</p>"""

for _slug, _t in {"flats-in-dhanori": "Dhanori", "flats-in-pune": "Pune", "flats-under-90-lakh-in-dhanori": "a budget under ₹90 lakh"}.items():
    EXTRA[_slug] = """
<h2 id="shortlist-method">A shortlist method for """ + _t + """</h2>
""" + ol(["Write your budget as a total payable figure, not a base price.", "List the carpet area you need and the bedrooms.", "Mark the three places you travel to most and test each route at your usual hour.", "Ask each project for a written cost sheet and compare the total per sq ft of carpet area.", "Visit your two best options twice, once with the sales team and once without."]) + """
<h2 id="before-paying">Before paying anything</h2>
<p>Verify the RERA registration, read the draft agreement and ask for refund terms in writing. A token paid in a hurry is the most common cause of regret. Use the <a href="../home-loan-emi-calculator/">EMI calculator</a> and the <a href="../united-athila-site-visit-guide/">site visit guide</a>.</p>"""
EXTRA["flats-under-90-lakh-in-dhanori"] += """
<h2 id="under-90">What is under ₹90 lakh on the cost sheet</h2>
<p>On the cost sheet the five 2 BHK rows, from ₹84.58 lakh to ₹88.34 lakh, are below ₹90 lakh, while the first 2.5 BHK is ₹90.22 lakh, just above it. If you are close to your limit, ask whether any charge on the sheet is negotiable and what is extra.</p>"""

EXTRA["total-flat-cost-calculator"] += """
<h2 id="example-sheet">An example of how to fill it</h2>
<p>Suppose a cost sheet shows an agreement value, stamp duty, registration and GST. Type each into its own field exactly as printed, and leave anything not on your sheet blank. If your sheet has a line that has no field, such as a legal fee or a parking charge, add it to the nearest field and note it. The total updates as you type.</p>
<h2 id="compare-two">Comparing two projects</h2>
<p>Run the calculator once for each project using that project's own cost sheet and write down the total and the total per sq ft of carpet area. Then ask each sales team why the numbers differ, which is often because one includes items that the other charges separately.</p>"""
EXTRA["home-loan-emi-calculator"] += """
<h2 id="read-result">How to read the result</h2>
<p>The monthly EMI is what you would pay each month, the total interest is what the loan costs over its life, and the income figure shows the take-home pay a lender applying a common rule of thumb might look for. Use all three together, and remember that other loans and fixed commitments reduce what you can comfortably borrow.</p>"""
EXTRA["blog/buying-guides/2-bhk-vs-2-5-bhk-vs-3-bhk"] += """
<h2 id="visit-both">Visit both layouts</h2>
<p>Stand in the rooms if a sample or plan is available, and picture your daily routine, such as where you work, where children study and where guests sleep. Ask for the exact carpet area of the unit in each type and read the <a href="../../united-athila/united-athila-floor-plans/">floor plans guide</a>. A layout that fits your furniture and habits matters more than a bigger number.</p>"""
EXTRA["blog/locality/schools-near-dhanori"] += """
<h2 id="trial-run">Do a trial school run</h2>
<p>Drive the route at the hour children would travel and note the time and the traffic at the school gate. A school that looks close on a map can take long at pick-up time, so decide on the real journey, and ask other parents how the bus service works.</p>"""
EXTRA["united-athila-location-map"] += """
<h2 id="route-test">A simple route test</h2>
<p>Pick the three places you will go most often, such as your workplace, a school or hospital and a market. Open each on the map from the project, set the departure time you would really leave, and note the journey time on a weekday morning, a weekday evening and a weekend. Do it again on the day you visit.</p>"""
EXTRA["home-loan-checklist-for-new-flat"] += """
<h2 id="copies">Keep copies together</h2>
<p>Make a folder with copies of identity, address and income documents, the cost sheet, the booking receipt and the agreement. Banks ask for them more than once, and having them ready speeds up the sanction. Note the date each was submitted.</p>"""
EXTRA["blog/locality/hospitals-near-dhanori"] += """
<h2 id="insurance">Check your insurance</h2>
<p>Ask your insurer which hospitals nearby are on its cashless network, and whether pre-existing conditions or maternity are covered. Keep the policy number and a contact for the insurer in your phone, because an emergency is a bad time to look for them.</p>"""
EXTRA["blog/buying-guides/how-to-read-a-cost-sheet"] += """
<h2 id="ask-writing">Ask for it in writing</h2>
<p>Take a photograph of every page of the cost sheet you are shown and note who gave it to you and on what date. If a figure changes later, you can show which line moved. Use the <a href="../../../total-flat-cost-calculator/">total cost calculator</a> to add the lines yourself.</p>"""
EXTRA["blog/united-athila/united-athila-pune-overview"] += """
<h2 id="questions">Questions for the sales team</h2>
""" + ul(["Which tower and floor are the units I am considering on?", "Which amenities are ready at possession?", "What is the declared possession date for my tower?", "What is the payment schedule and what does the token adjust against?"])
EXTRA["blog/locality/living-in-dhanori-pune"] += """
<h2 id="daily-life">Daily life</h2>
<p>Visit on a weekday morning and a weekend evening to see how the area feels, where people shop and how crowded the roads are. Talk to residents of nearby buildings about water supply and traffic, and compare what they say with what you read here.</p>"""


def apply(path, html):
    f = os.path.join(ROOT, path, "index.html")
    if not os.path.exists(f):
        print("missing", path)
        return False
    s = open(f, encoding="utf8").read()
    s = re.sub(r"\n?<!--ext-->.*?<!--/ext-->", "", s, flags=re.S)
    block = "\n<!--ext-->" + html + "<!--/ext-->\n"
    m = re.search(r'\n?<h2 class="relh">', s) or re.search(r'\n?<div class="helpful">', s)
    if not m:
        ms = list(re.finditer(r'<p class="soft-cta">', s))
        m = ms[-1] if ms else None
    if not m:
        print("no anchor", path)
        return False
    s = s[:m.start()] + block + s[m.start():]
    open(f, "w", encoding="utf8").write(s)
    return True


def main():
    n = sum(apply(p, h) for p, h in EXTRA.items())
    print("lengthened pages:", n, "of", len(EXTRA))


if __name__ == "__main__":
    main()
