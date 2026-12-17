"""Demo deck for the README gallery: a fictional cloud provider ("Aster Cloud") briefing a
fictional bank. Every name and number here is made up for illustration.

    python examples/demo_aster_cloud.py            # writes demo_aster_cloud.pptx
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from hwppt import Deck, GRID  # noqa: E402

L, W = GRID["left"], GRID["width"]
TABS = ["Why change", "Solution", "Roll-out"]
NOTE = "Source: illustrative figures for a fictional company"

d = Deck()

# 1 Cover
s = d.add("cover")
s.set("title", "AI-Ready Core Banking: A Practical Path to Modernize in 18 Months")
s.subtitle("Aster Cloud · Northwind Bank briefing · 2027")

# 2 Agenda
s = d.blank("Agenda")
s.agenda([
    {"title": "Why change now", "body": "Pressures on cost, speed and risk"},
    {"title": "The platform", "body": "One stack for data, AI and core systems"},
    {"title": "How we roll it out", "body": "Four waves, one region at a time"},
    {"title": "What you get", "body": "Measured results and next steps"},
])

# 3 Divider
d.add("divider").title("Why Change Now")

# 4 Maturity staircase + what changes
s = d.blank("Banks Are Moving from Digital Channels to AI-Native Operations")
s.section_tabs(TABS, 0)
s.staircase([
    {"level": "L1", "title": "Digital channels", "body": "Mobile and web front ends on a legacy core", "tag": "2015"},
    {"level": "L2", "title": "Cloud migration", "body": "Non-core workloads move to the cloud", "tag": "2020"},
    {"level": "L3", "title": "Data platform", "body": "One governed lake feeds risk and marketing", "tag": "2024"},
    {"level": "L4", "title": "AI-native bank", "body": "Agents work inside lending, service and risk", "tag": "2027"},
], goal={"title": "Real-time, AI-ready core"}, x=L, w=7.6, y=1.55, h=4.95)
s.highlights(L + 7.85, 1.6, W - 7.85, 4.9, [
    {"heading": "Unit of change", "body": "From one channel to the [[whole operating model]]"},
    {"heading": "Bottleneck", "body": "Batch core systems that close overnight"},
    {"heading": "Risk", "body": "Models need governed, explainable data"},
    {"heading": "Board question", "body": "Not whether to adopt AI, but [[how fast and how safely]]"},
], cols=1, title="What changes for the board")
s.source(NOTE)

# 5 Pressures
s = d.blank("Three Pressures Must Be Solved Together, Not One at a Time")
s.section_tabs(TABS, 0)
y = s.cards([
    {"icon": "banknote", "heading": "Cost to serve",
     "bullets": ["Run costs grow 9% a year", "70% of IT budget keeps the lights on", "Branch traffic keeps falling"]},
    {"icon": "timer", "heading": "Speed to market",
     "bullets": ["New products take 9-12 months", "Quarterly release windows", "Fintechs ship every week"]},
    {"icon": "shield-check", "heading": "Risk and compliance",
     "bullets": ["New rules on data residency", "Fraud is now real-time", "Audits need full lineage"]},
], y=1.55)
s.heading(L, y + 0.18, W, "What the new platform must deliver", align="l")
y = s.features(L, y + 0.6, W, [
    {"icon": "layers", "title": "One stack", "body": "Core, data and AI on one governed platform"},
    {"icon": "zap", "title": "Real time", "body": "Events instead of overnight batch"},
    {"icon": "lock-keyhole", "title": "Secure by design", "body": "Data stays in-country, encrypted end to end"},
    {"icon": "gauge", "title": "Cost visibility", "body": "Spend tracked by product and team"},
    {"icon": "plug", "title": "Open by default", "body": "Standard APIs for partners and fintechs"},
    {"icon": "user-check", "title": "Human oversight", "body": "Credit and payment decisions keep a human approver"},
], cols=2)
s.key_message("Fix cost, speed and risk with one platform, not three projects", w=7.6, y=y + 0.35)
s.source(NOTE)

# 6 Divider
d.add("divider-tech").title("The Platform")

# 7 Solution overview
s = d.blank("Aster Cloud Brings Core, Data and AI onto One Governed Platform")
s.section_tabs(TABS, 1)
s.solution_overview(
    scenarios=[{"title": "Retail customers", "lines": ["Instant loans", "24/7 service agent", "Real-time alerts"]},
               {"title": "Client advisors", "lines": ["Tailored offers", "Portfolio insight", "Meeting briefs"]},
               {"title": "Risk and finance", "lines": ["Real-time fraud", "Stress testing", "Regulatory reports"]}],
    banner="One platform from customer channel to ledger",
    flow=["Connect", "Govern", "Analyze", "Act"],
    capabilities=[
        {"title": "Core modernization", "subtitle": "Cloud-native ledger", "bullets": ["Real-time postings", "Products launched as configuration"], "tiles": ["Accounts", "Payments", "Lending", "Cards"]},
        {"title": "Data platform", "subtitle": "One governed lake", "bullets": ["Streams from every channel", "One catalog with lineage"], "tiles": ["Streaming", "Catalog", "Lineage"]},
        {"title": "AI services", "subtitle": "Models and agents", "bullets": ["Models served next to the data", "Agents under one policy"], "tiles": ["Model hub", "Agents", "Guardrails", "Evaluation"]},
        {"title": "Security", "subtitle": "Zero Trust", "bullets": ["Bank-held keys", "Every access logged"], "tiles": ["Keys", "Residency", "Audit", "Access"]}],
    base="Aster Cloud infrastructure: 3 in-country availability zones",
    highlights=[
        {"heading": "Real time", "sub": "Event-driven core", "tag": "New",
         "body": ["Balances and limits update [[in milliseconds]]", "No overnight batch window"]},
        {"heading": "Governed AI", "sub": "Model guardrails",
         "body": ["Every model decision is [[logged and explainable]]", "Human approval for credit"]},
        {"heading": "Open", "sub": "Standard APIs",
         "body": ["Open banking APIs out of the box", "Runs alongside the legacy core"]},
        {"heading": "Lower cost", "sub": "Pay per use",
         "body": ["[[30-40% lower]] run cost target", "Spend visible by product"]}])
s.source(NOTE)

# 8 Hub
s = d.blank("One Agent Layer Serves Every Part of the Bank")
s.section_tabs(TABS, 1)
s.hub_spoke("Agent layer", [
    {"title": "Customer service", "body": "Answers and resolves in chat and voice", "icon": "messages-square"},
    {"title": "Lending", "body": "Pre-checks applications in minutes", "icon": "file-check"},
    {"title": "Fraud", "body": "Scores every payment in real time", "icon": "shield-alert"},
    {"title": "Compliance", "body": "Drafts reports with full lineage", "icon": "scale"},
    {"title": "Operations", "body": "Reconciles and flags exceptions", "icon": "workflow"},
    {"title": "IT", "body": "Writes tests and reviews changes", "icon": "code"},
], x=L, y=1.5, w=7.7, h=4.95, label_w=1.75, center_sub="Governed by one policy")
s.panel(L + 7.95, 1.55, W - 7.95, 5.05, "How the agents are governed")
s.panel_end(s.features(L + 8.15, 2.2, W - 8.35, [
    {"title": "Policies", "body": "One rule set decides what each agent may read and do"},
    {"title": "Human in the loop", "body": "Credit, payments and customer letters need approval"},
    {"title": "Evaluation", "body": "Each agent is tested on bank data before release"},
    {"title": "Audit trail", "body": "Every prompt, tool call and answer is kept for 7 years"},
    {"title": "Cost control", "body": "Each agent has a budget and a usage report per team"},
], h=4.25))
s.source(NOTE)

# 9 Process + compare
s = d.blank("Each Wave Moves One Product Line Without Stopping the Old Core")
s.section_tabs(TABS, 1)
y = s.process([
    {"title": "Assess", "desc": "Map products, data and dependencies"},
    {"title": "Mirror", "desc": "Stream data from the old core in real time"},
    {"title": "Build", "desc": "New services run beside the old ones"},
    {"title": "Switch", "desc": "Move customers in small batches"},
    {"title": "Retire", "desc": "Turn off the old module once stable"},
], y=1.55)
y = s.compare(
    ["Big-bang cut-over on one weekend", "Months of frozen change", "Rollback is all or nothing", "Risk sits with one go-live date",
     "Value arrives only at the end", "Teams learn the new stack too late"],
    ["One product line at a time", "Old and new run side by side", "Rollback per customer batch", "Risk spread across small steps",
     "Each wave pays back before the next", "Teams learn on the first product line"],
    labels=("Big-bang replacement", "Wave-by-wave migration"), y=y + 0.25)
s.key_message("Customers keep banking normally during every wave", w=6.8, y=y + 0.3)
s.source(NOTE)

# 10 Layers
s = d.blank("Security Is Built into Every Layer, Not Added at the End")
s.section_tabs(TABS, 1)
s.layers(L, 1.55, 7.4, 4.95, [
    {"name": "Access", "items": ["Zero Trust access", "Single sign-on", "Role-based control"]},
    {"name": "Data", "items": ["In-country storage", "Encryption with bank keys"]},
    {"name": "AI", "items": ["Model guardrails", "Prompt filtering", "Output checks"]},
    {"name": "Operations", "items": ["24/7 monitoring", "Audit logs", "Incident response"]},
], label_w=1.45)
s.panel(L + 7.65, 1.55, W - 7.65, 4.95, "What this means for the bank")
s.panel_end(s.features(L + 7.85, 2.2, W - 8.05, [
    {"icon": "lock", "title": "Keep control of keys", "body": "The bank holds the encryption keys; the provider cannot read data"},
    {"icon": "map-pin", "title": "Meet residency rules", "body": "Customer data never leaves the country"},
    {"icon": "file-text", "title": "Pass audits faster", "body": "Lineage and logs ready for the regulator"},
    {"icon": "shield-alert", "title": "Contain incidents", "body": "Each layer can be isolated without stopping the others"},
    {"icon": "eye", "title": "See every access", "body": "One dashboard shows who touched which data, and when"},
], h=4.15))
s.source(NOTE)

# 11 Map
s = d.blank("Regional Footprint Keeps Data in Country and Latency Low")
s.section_tabs(TABS, 2)
s.world_map([
    {"name": "Brazil", "title": "Latin America", "body": "São Paulo, Santiago"},
    {"name": "Europe", "title": "Europe", "body": "Frankfurt, Dublin"},
    {"name": "UAE", "title": "Middle East", "body": "Dubai, Riyadh"},
    {"name": "South Africa", "title": "Africa", "body": "Johannesburg"},
    {"name": "Singapore", "title": "Southeast Asia", "body": "Singapore, Jakarta, Bangkok"},
    {"name": "Japan", "title": "North Asia", "body": "Tokyo, Seoul"},
    {"name": "Australia", "title": "Oceania", "body": "Sydney"},
], kpis=[{"value": "14", "label": "regions"}, {"value": "42", "label": "availability zones"},
         {"value": "<20 ms", "label": "latency to 90% of customers"}])
s.source(NOTE)

# 12 Timeline + KPIs
s = d.blank("Four Waves over 18 Months, with Value Proven at Each Step")
s.section_tabs(TABS, 2)
y = s.timeline([
    {"date": "Q1 2027", "title": "Foundation", "desc": "Landing zone, security and data streaming live"},
    {"date": "Q2 2027", "title": "Wave 1: Cards", "desc": "Card processing moves; fraud scoring in real time"},
    {"date": "Q4 2027", "title": "Wave 2: Payments", "desc": "Instant payments and open banking APIs"},
    {"date": "Q2 2028", "title": "Wave 3: Lending", "desc": "Loan decisions in minutes with human approval"},
    {"date": "Q3 2028", "title": "Wave 4: Deposits", "desc": "Old core retired; one platform for all products"},
], y=2.1)
yk = s.kpis([{"value": "18", "label": "months to retire the old core"},
             {"value": "35%", "label": "lower run cost (target)"},
             {"value": "10x", "label": "more releases per year"}], y=y + 0.4)
yk = s.features(L, yk + 0.35, W, [
    {"icon": "target", "title": "Business gate", "body": "Agreed KPIs met for the products already moved"},
    {"icon": "shield-check", "title": "Risk gate", "body": "No open high-severity findings from audit or security"},
    {"icon": "users", "title": "People gate", "body": "Bank teams run the moved services without the vendor"},
], cols=3, title_size=13)
s.key_message("Each wave pays for part of the next", w=6.0, y=yk + 0.3)
s.source(NOTE)

# 13 Chart + side stats
s = d.blank("Card Fraud Losses Fell 52% from Q1 to Q6")
s.section_tabs(TABS, 2)
s.heading(L, 1.55, 7.6, "Card fraud losses per quarter, USD million", align="l", size=12)
s.chart("bar", L, 1.95, 7.6, 4.05, ["Q1", "Q2", "Q3", "Q4", "Q5", "Q6"],
        {"Fraud losses (USD M)": [4.8, 4.6, 4.7, 3.4, 2.6, 2.3]})
s.panel(L + 7.95, 1.55, W - 7.95, 4.5, "Pilot results")
s.kpis([{"value": "-52%", "label": "fraud losses"}, {"value": "80 ms", "label": "scoring time"}],
       x=L + 8.15, w=W - 8.35, y=2.25, band=False)
s.features(L + 8.15, 3.45, W - 8.35, [
    {"title": "What worked", "body": "Real-time scoring on streamed card events"},
    {"title": "What we changed", "body": "Analysts review only the top 2% of alerts"},
    {"title": "What is next", "body": "Same model on instant payments, with a weekly retrain"},
], h=2.4)
s.key_message("Scale real-time scoring to payments in Wave 2", w=6.6, y=6.22, size=12)
s.source(NOTE)

# 14 Strategy house
s = d.blank("The Target State: One Platform, Three Pillars, One Foundation")
s.section_tabs(TABS, 2)
y = s.strategy_house("An AI-ready bank that changes weekly, not yearly", [
    {"title": "Real-time core", "bullets": ["Event-driven ledger", "Open APIs", "Weekly releases", "Products as configuration", "No overnight batch"], "icon": "server"},
    {"title": "Governed data", "bullets": ["One catalog", "Full lineage", "Quality checks", "Streams from every channel", "Data stays in country"], "icon": "database"},
    {"title": "Trusted AI", "bullets": ["Agents in every line", "Human approval", "Explainable models", "Tested before release", "One policy for all agents"], "icon": "brain-circuit"},
], [{"title": "Security", "items": ["Zero Trust", "Bank-held keys", "In-country data"]},
    {"title": "Operations", "items": ["24/7 monitoring", "FinOps", "Audit logs"]}],
    roof_sub="Built with the bank's teams, not for them")
s.key_message("Three pillars on one foundation: build once, reuse in every product line", w=8.0, y=y + 0.3)
s.source(NOTE)

# 15 Next steps
s = d.blank("Next Steps: Agree the Foundation and Start Wave 1 in Q1")
s.section_tabs(TABS, 2)
y = s.cards([
    {"icon": "users", "heading": "1. Form the team",
     "bullets": ["Name an executive sponsor", "Joint bank and Aster Cloud squad", "Weekly steering"]},
    {"icon": "target", "heading": "2. Fix the baseline",
     "bullets": ["Run cost per product", "Release frequency", "Fraud and service KPIs"]},
    {"icon": "rocket", "heading": "3. Start Wave 1",
     "bullets": ["Landing zone in 6 weeks", "Cards pilot with 5% of customers", "Review at day 90"]},
], y=1.55)
y = s.highlights(L, y + 0.3, W, 6.05 - (y + 0.3), [
    {"heading": "This month", "body": ["Sponsor named and squad formed", "Design workshop held", "Scope of Wave 1 agreed"]},
    {"heading": "Next 60 days", "body": ["Landing zone live", "Baseline signed off", "Cards pilot group chosen"]},
    {"heading": "By end of Q2", "body": ["Wave 1 results reviewed", "A [[go decision for Wave 2]]", "Wave 2 squad staffed"]},
], cols=3, title="Proposed timeline")
s.key_message("Decision today: name the sponsor and book the design workshop", w=7.6, y=y + 0.3)
s.source(NOTE)

# 16 Closing
s = d.add("closing")
s.subtitle("Next step: a half-day design workshop with your architecture team")

for w in d.check():
    print("CHECK", w)
out = Path(sys.argv[1] if len(sys.argv) > 1 else "demo_aster_cloud.pptx")
d.save(out)
print("saved", out)
