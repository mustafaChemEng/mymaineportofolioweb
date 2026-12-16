# -*- coding: utf-8 -*-
"""Project case studies. One dict per project; tools/build.py turns each into
projects/<slug>.html and a card on the home and projects pages.

HOW TO ADD OR REPLACE A FIGURE
  Every figure has a "src" path. If a file exists at that path when you run
      python3 tools/build.py
  the figure shows the image. If not, it shows a labelled "to be added" slot
  of the same size. So to add a P&ID: export it, save it at the "src" path
  listed below (WebP or PNG, at least 2000 px wide for wide figures), rebuild.

RESULT STATUS (be strict; this is what keeps the portfolio credible)
  "checked"  - confirmed against project files or a figure on the page.
  "reported" - from the report or model output, still being reconciled.
               Shown on the page with a "Reported" label.
  "hold"     - unresolved or contradicted. NOT rendered anywhere.
               Move to "reported" or "checked" only after reconciliation.
"""

PROJECTS = [
# =====================================================================================
dict(
  slug="digital-twin", anchor="twin", code="DT",
  kind="ind", period="Nov 2026",
  card_title="Python–AVEVA Digital Twin", card_key="dt",
  card_fig=dict(src="assets/img/twin-closed-loop.webp", alt="Closed-loop AVEVA run: level, valve opening and flows with the PI controller on"),
  title="Python–AVEVA Digital Twin Demonstrator",
  subtitle="Closed-loop level control of a dynamic AVEVA Process Simulation model, driven step by step from Python",
  overview=("A demonstrator that connects Python to a dynamic tank model in AVEVA Process Simulation 2025. "
            "Python advances the model every 2 s, runs a PI level controller around it and logs every step to SQLite, "
            "with live dashboards. It is the core loop of a digital twin, built and tested on a simulated plant."),
  meta=[("m.type","Individual project"),("m.period","November 2026"),
        ("m.software","AVEVA Process Simulation 2025 (dynamic), Python, SQLite, matplotlib, Streamlit"),
        ("m.status","Completed demonstrator; code public on GitHub")],
  objective=("<p>Show that a process simulator can be driven step by step from external code, the way a digital twin is fed by a plant, "
             "and that a controller tuned from first principles holds the tank level through a feed disturbance and follows a set-point change.</p>"),
  process=("<p>A single tank with a feed stream and an outlet valve <b>V2</b>. The level controller <b>LIC</b> measures the tank level and moves V2. "
           "The test sequence is the same in every run:</p>"
           "<ol class='steps'><li>Start from a saved steady state (inflow equals outflow, level 50 % of 2 m).</li>"
           "<li>At t = 120 s the feed pressure rises by 50 kPa, so the inflow rises from 3,514 to 3,949 kg/h (+12 %).</li>"
           "<li>At t = 600 s the level set point steps from 0.50 to 0.60.</li>"
           "<li>Compare a run with V2 fixed (no control) against a run with the PI controller on.</li></ol>"),
  mine=("<p>This is an individual project. I built the dynamic AVEVA model, derived the plant gains, designed and tuned the controller, "
        "wrote the Python bridge, logging and dashboards, and ran and analysed the tests.</p>"),
  team=None,
  method=("<ul class='pts'>"
          "<li><b>Model:</b> dynamic tank model in AVEVA Process Simulation 2025, with an initialisation run that holds the plant until inflow equals outflow and saves that state as the start snapshot.</li>"
          "<li><b>Coupling:</b> Python drives the model through AVEVA's .NET Scripting Interface, stepping it every 2 s in lock-step with the controller.</li>"
          "<li><b>Control:</b> velocity-form PI controller with proportional action on the measurement, tuned with SIMC rules from first-principles plant gains (Kc 16.6, τI 264 s).</li>"
          "<li><b>Data:</b> every step written to SQLite; a live matplotlib dashboard and a Streamlit browser dashboard read from it.</li></ul>"),
  results=[
    ("Inflow disturbance (feed pressure +50 kPa at t = 120 s)", "3,514 → 3,949 kg/h (+12 %)", "checked", "Fig. DT.2 inflow trace (plotted as 0.976 → 1.097 kg/s); dashboard readout in Fig. DT.1"),
    ("Peak level error, no control (before the set-point step)", "6.5 cm", "checked", "Fig. DT.2: level rises from 0.50 to about 0.53 of 2 m by t = 600 s"),
    ("Peak level error, PI controller on", "0.8 cm (0.76 cm logged)", "checked", "Run KPIs “max_dev_cm 0.76” at the end of Fig. DT.1"),
    ("Reduction in peak level error", "≈ 88 %", "checked", "(6.5 − 0.8) / 6.5 = 0.877"),
    ("Level held within ±2 cm of set point after the disturbance", "Yes, never left the band", "checked", "Run KPIs “settling 0 s (never left the band)”, |e| < 0.01 of 2 m"),
    ("Integral of absolute error (IAE), PI on vs no control", "≈ 86 % lower", "reported", "Run logs; open-loop IAE to be added to the page"),
    ("Run speed", "4.6× faster than real time", "checked", "1,200 s simulated in 262 s wall time (run KPIs in Fig. DT.1)"),
  ],
  findings=("<p>The difficult part was not the controller. The model drifted when it was switched to Dynamics, so every run now starts from a saved, balanced snapshot. "
            "With that in place, the SIMC-tuned controller held the level through the disturbance and then followed the set-point step.</p>"
            "<p class='note'>This is a demonstrator: the plant is the simulation itself, and the same loop is built to take real sensor data next.</p>"),
  figures=[
    dict(n="DT.1", kind="video", src="assets/media/digital_twin_screen.mp4", poster="assets/img/twin-poster.webp", ratio="16x9", wide=True,
         label="Recorded run", caption="Recorded closed-loop run (time-lapsed): live dashboard (left), AVEVA Process Simulation model (top right), Python loop (bottom right).",
         alt="Screen recording: Python stepping a dynamic AVEVA Process Simulation tank model with a PI controller while a live dashboard plots level, valve and flows."),
    dict(n="DT.2", src="assets/img/twin-open-loop.webp", ratio="free", label="Simulation results",
         caption="AVEVA, valve V2 fixed (no control): after the disturbance at 120 s the level drifts away from the set point.",
         alt="Open-loop run: the valve stays fixed and the tank level drifts after the feed pressure rises."),
    dict(n="DT.3", src="assets/img/twin-closed-loop.webp", ratio="free", label="Simulation results",
         caption="AVEVA, PI controller on: the level holds through the disturbance, then follows the set-point step at 600 s.",
         alt="Closed-loop run: the PI controller opens the valve and holds the level, then tracks a set-point step at 600 s."),
    dict(n="DT.4", src="assets/img/projects/digital-twin/pid.webp", ratio="free", label="P&amp;ID",
         caption="P&amp;ID of T-101. Built and tested: level loop LT/LIC-101. Next stage, designed but not yet run: temperature loop TT/TIC-201 and TV-201, with feed-forward from TT-101.",
         alt="P&ID of jacketed tank T-101 with the level loop and the planned temperature loop"),
    dict(n="DT.5", src="assets/img/projects/digital-twin/architecture.webp", ratio="free", label="Architecture diagram",
         caption="Twin architecture: AVEVA Process Simulation, Python loop, SQLite and live dashboard. The temperature PI and feed-forward block is the next stage, not yet run.",
         alt="Architecture of the AVEVA and Python digital twin"),
  ],
  demo=True,
  refs=[("Code and results on GitHub: mustafaChemEng/aps-python-digital-twin", "https://github.com/mustafaChemEng/aps-python-digital-twin"),
        ("Note: Closing a PI loop around a dynamic AVEVA model from Python", "../blog.html#pi-loop")],
),
# =====================================================================================
dict(
  slug="power-to-methane", anchor="ptm", code="PM",
  kind="team", period="2026",
  card_title="Power-to-Methane Facility with DAC-TVSA Heat Integration", card_key="ptm",
  card_fig=dict(pos="62% 50%"),
  title="Heat Exchanger Network Design for Methane Production via CO₂ Capture and Hydrogen from Electrolysis",
  subtitle="Integrated Power-to-Methane facility with DAC-TVSA thermal coupling",
  overview=("A conceptual design of a plant that makes synthetic methane from hydrogen produced by electrolysis and CO₂ captured directly from air. "
            "The heat released by methanation and compression is recovered through a heat exchanger network and coupled to the thermal regeneration of the direct-air-capture unit."),
  meta=[("m.type","Team project · Graduation Project II"),("m.period","2026"),
        ("m.team","Mustafa A. Y. Adam, Elias Tareq, Mozan Osama"),
        ("m.advisor","Prof. Dr. Turgay Pekdemir"),
        ("m.role","Complete integrated process simulation (AVEVA Process Simulation); supporting hand calculations"),
        ("m.software","AVEVA Process Simulation · Excel (team balances) · Python (surrogate model)")],
  objective=("<p>Methanation is strongly exothermic, while capturing CO₂ from air needs heat to regenerate the sorbent. "
             "The objective was to design an integrated process in which recovered process heat covers the heating duties, "
             "including the DAC regeneration, with a heat exchanger network designed by pinch analysis.</p>"),
  process=("<ol class='steps'>"
           "<li><b>Hydrogen:</b> alkaline water electrolysis.</li>"
           "<li><b>CO₂ supply:</b> direct air capture by temperature-vacuum swing adsorption (DAC-TVSA).</li>"
           "<li><b>Compression:</b> three-stage compression of the reactant gas with intercooling.</li>"
           "<li><b>Methanation:</b> four adiabatic reactors in series with interstage cooling and a recycle.</li>"
           "<li><b>Product conditioning:</b> water knock-out to the methane-rich product.</li>"
           "<li><b>Heat integration:</b> a heat exchanger network that uses reactor and compressor heat for feed preheating and DAC regeneration.</li></ol>"),
  mine=("<p>I joined the team after the initial groundwork had begun. I independently developed the <b>complete integrated process simulation in AVEVA Process Simulation</b>, "
        "taking responsibility for the simulation workflow from the initial software setup and model development through to completion.</p>"
        "<p>I also carried out supporting engineering hand calculations for process and equipment design.</p>"
        "<p>I drew the preliminary P&amp;ID set from the flowsheet data: four sheets to ANSI/ISA-5.1, with a 620 °C high-high temperature alarm on every methanation bed (Fig. PM.5).</p>"),
  team=("<p>My teammates established the initial project requirements and completed most of the initial Excel calculations and material balances, "
        "which were the starting point for the simulation. Everything on this page that is not listed under “My contribution” is shown as team work.</p>"),
  method=("<ul class='pts'>"
          "<li><b>Simulation (my work):</b> steady-state AVEVA Process Simulation model of the whole plant, Peng–Robinson property method, built from the team's Excel material balance.</li>"
          "<li><b>DAC unit:</b> modelled in the AVEVA adsorption library as a two-bed, three-layer TVSA (alumina, silica gel, amine-silica) with linear-driving-force kinetics and dual-site Langmuir isotherms.</li>"
          "<li><b>Heat integration:</b> pinch analysis with ΔTmin = 10 °C to design the exchanger network.</li>"
          "<li><b>Optimisation:</b> an XGBoost surrogate model trained on 363 simulation case-study points to explore compressor pressure and intercooling temperature.</li></ul>"),
  results=[
    ("Heat exchangers in the integrated network", "14 (E1–E14)", "checked", "AVEVA heat-exchanger network flowsheet"),
    ("Methanation reactors", "4 adiabatic stages", "checked", "Fig. PM.1"),
    ("Production capacity, methane-rich product gas", "≈ 2,040 Nm³/h (1,455 kg/h) from ≈ 4,005 kg/h CO₂ at H₂:CO₂ = 4:1", "checked", "AVEVA product stream S_036 (Fig. PM.5, sheet 4)"),
    ("Compressor power, intercooler outlet 120 → 80 °C (2,500 kPa)", "≈ 3.3 % lower", "checked", "AVEVA case study, grid 2 (Fig. PM.4)"),
    ("Methane purity of the product", "98.5–98.8 mol % CH₄", "reported", "AVEVA case study, grid 1"),
    ("Reactor 1 outlet, feed-temperature runs before the recycle change", "925–961 °C vs 620 °C catalyst limit", "checked", "AVEVA case study, grid 3, feed 320–360 °C (Fig. PM.3)"),
    ("Reactor 1 outlet, base design with 70 % recycle", "606 °C, below the 620 °C limit", "checked", "P&amp;ID sheet 4 (Fig. PM.5)"),
    # Held back until reconciled (not rendered):
    ("Total heat recovery", "67.28 MW", "hold", "Conflicts with TotalDuty 67.97 MW on the network flowsheet and a water-side check of about 76.7 MW"),
    ("Hot utility requirement", "zero", "hold", "Conflicts with a 67.28 MW heater duty in the earlier network"),
  ],
  findings=("<p>The case-study data used to train the surrogate model showed first-reactor outlet temperatures of 925–961 °C in every run of the feed-temperature grid, far above a 620 °C catalyst limit. "
            "Tracing it back showed that the recycle split drives the exotherm. Raising the recycle to 70 % of the Reactor 1 outlet brought the base design down to 606 °C, "
            "and the P&amp;ID adds a 620 °C high-high alarm on every bed (Fig. PM.5). Lowering the intercooling temperature reduced compressor power by about 3 % at the reported product purity.</p>"
            "<p>Open point: the absolute duties in the case-study export (compressor work and total cooling) are larger than a hand energy balance gives for 2,040 Nm³/h, so this page reports the relative saving only until the model is re-checked.</p>"),
  figures=[
    dict(n="PM.1", src="assets/img/ptm-flowsheet.webp", ratio="free", wide=True, label="AVEVA flowsheet",
         caption="Integrated plant flowsheet in AVEVA Process Simulation: electrolyser, compression train, four methanation reactors and utility headers.",
         alt="AVEVA Process Simulation flowsheet of the Power-to-Methane plant with electrolyser, compressors, four methanation reactors and utility headers"),
    dict(n="PM.2", src="assets/img/projects/power-to-methane/hen.webp", ratio="16x10", label="Heat exchanger network",
         caption="Cooling-water and heat-recovery network E1–E14 in AVEVA Process Simulation, after integration. On-screen values are working values, not reported results.", source="AVEVA PS"),
    dict(n="PM.3", src="assets/img/projects/power-to-methane/reactor-limit.webp", ratio="16x10", label="Reactor 1 temperature vs catalyst limit",
         caption="Reactor 1 outlet temperature across the feed-temperature grid: 925–961 °C in every run, against a 620 °C catalyst limit. These runs came before the recycle was raised to 70 %.", source="AVEVA case study, grid 3",
         alt="Line chart: reactor 1 outlet temperature rises from 925 to 961 °C as feed temperature rises from 320 to 360 °C, all far above the 620 °C limit"),
    dict(n="PM.4", src="assets/img/projects/power-to-methane/results.webp", ratio="16x10", label="Compressor power vs intercooler temperature",
         caption="Compressor power falls by 3.3 %, relative to the 120 °C case, as the intercooler HX3 outlet drops from 120 °C to 80 °C.", source="AVEVA case study, grid 2",
         alt="Line chart: compressor power falls linearly to 96.7 % of the 120 °C case at an 80 °C intercooler outlet"),
    dict(n="PM.5", src="assets/img/projects/power-to-methane/pid-set.webp", ratio="free", wide=True, label="P&ID set",
         caption="Preliminary P&amp;ID set, rev. A (4 Dec 2026), issued for review, not for construction. Sheets: electrolysis and H₂/O₂ treatment; DAC-TVSA; feed mixing and three-stage compression; methanation R1–R4 and product knock-out. Base design with 70 % recycle: R1–R4 outlets 606 / 507 / 436 / 383 °C. Controls in blue are proposals for the dynamic model. Full-size PDF linked below.", source="My P&amp;ID, drawn from the AVEVA flowsheet data",
         alt="Four P&ID sheets of the Power-to-Methane plant: electrolysis, direct air capture beds, three-stage compression, and four methanation reactors with temperature alarms"),
  ],
  refs=[("P&amp;ID set, rev. A (PDF, A1, 6.9 MB)", "../assets/docs/ptm-pid-set-revA.pdf"),
        ("Code: mustafaChemEng/PtM-Thermal-ML-Optimization (surrogate model and case-study data)", "https://github.com/mustafaChemEng/PtM-Thermal-ML-Optimization"),
        ("Note: A 960 °C warning hidden in the case-study data", "../blog.html#ptm-960")],
),
# =====================================================================================
dict(
  # TO CONFIRM: "Prilling Tower / Granulator U-101" is taken from the team PFD (Fig. GU.1);
  # check it against the original design documentation before merging.
  slug="green-urea", anchor="urea", code="GU",
  kind="team", period="Design III",
  card_title="Green Urea Plant Design", card_key="urea",
  card_fig=dict(pos="58% 50%"),
  title="Green Urea Plant Design",
  subtitle="A urea plant using captured CO₂ and green ammonia, simulated independently in two process simulators",
  overview=("A Design III team project: a full plant design for 41,667 kg/h of urea (1,000 t/d) at Aliağa, İzmir, based on the Bosch–Meiser process and fed with captured CO₂ and green ammonia. "
            "The process was simulated independently in AVEVA Process Simulation and in Aspen Plus by two team members."),
  meta=[("m.type","Team project (5 members) · Design III"),
        ("m.advisor","Prof. Dr. Musa Büyükada"),
        ("m.role","Complete AVEVA simulation; equipment design calculations"),
        ("m.software","AVEVA Process Simulation (my model) · Aspen Plus (a teammate's model) · Excel")],
  objective=("<p>Design a urea plant that replaces fossil feedstocks with captured CO₂ and green ammonia, size its main equipment, and check the process in two independent simulators.</p>"),
  process=("<p>In the Bosch–Meiser process, ammonia and CO₂ react at high pressure to form ammonium carbamate, which then dehydrates to urea and water. The plant sections are:</p>"
           "<ol class='steps'><li><b>CO₂ compression</b> of the captured CO₂ feed.</li>"
           "<li><b>NH₃ pumping</b> of the green ammonia feed to synthesis pressure.</li>"
           "<li><b>High-pressure synthesis loop:</b> reactor and stripper, with recycle of unconverted carbamate.</li>"
           "<li><b>Low-pressure decomposition</b> of the remaining carbamate.</li>"
           "<li><b>Vacuum evaporation</b> to concentrate the urea solution.</li>"
           "<li><b>Finishing</b> to solid urea product in the prilling tower / granulator (U-101).</li></ol>"),
  mine=("<p>I was responsible for developing the <b>complete process simulation in AVEVA Process Simulation</b>, covering CO₂ compression, NH₃ pumping, the synthesis loop, vacuum evaporation and finishing.</p>"
        "<p>I also carried out <b>equipment design calculations</b>, including a cooler and other equipment in the process, and worked on the vacuum system and the finishing-section tower: the prilling tower / granulator U-101.</p>"),
  team=("<p>A teammate independently developed the corresponding process model in <b>Aspen Plus</b>; I did not build that model. "
        "We worked together on the overall project, each responsible for our own simulation platform. Other team members contributed the report and the Excel-based calculations.</p>"),
  method=("<ul class='pts'><li><b>Simulation (my work):</b> full steady-state flowsheet in AVEVA Process Simulation.</li>"
          "<li><b>Cross-check:</b> an independently built Aspen Plus model of the same plant (teammate).</li>"
          "<li><b>Equipment design (my work):</b> hand calculations for a cooler and other equipment, the vacuum system and the prilling tower / granulator U-101.</li></ul>"),
  results=[
    ("Plant capacity", "41,667 kg/h urea (693.75 kmol/h)", "reported", "Design basis: 1,000 t/d, 330 days per year"),
    ("Fresh feeds", "CO₂ 30,840 kg/h · NH₃ 23,868 kg/h", "reported", "Design basis at 99 % overall plant efficiency: 700.8 and 1,401.5 kmol/h"),
    ("Synthesis loop", "15,000 kPa, 190 °C; reactor 60.5 m³", "reported", "Plug-flow reactor, 1.65 m ID × 19.8 m (Design III report §4.1)"),
    ("Urea product in my AVEVA model", "41,610 kg/h", "reported", "AVEVA flowsheet, Fig. GU.2: 99.9 % of the design target"),
    ("Cooler duty and size", "1,305 kW; 186 tubes (43.9 m²)", "reported", "Hand sizing, Design III report §6.2: 25 mm tubes × 3.0 m, tempered water 60 → 65 °C"),
    ("Vacuum decomposer", "2.03 m ID × 7.0 m", "reported", "Two vacuum stages at 25 kPa and 2 kPa (absolute), kept below 140 °C"),
    ("Prilling tower U-101", "10.2 m ID × 34.5 m", "reported", "2 mm prills cooled to 45 °C (Design III report §7.2)"),
    ("CO₂ compressor power", "3,145 kW (hand) · 2,863 kW (Aspen)", "reported", "4 stages, Design III report §3.1"),
    ("Economics (team, Aspen Process Economic Analyzer)", "Capital 28.1 M USD · IRR 28.4 % · payback 3.65 years", "reported", "Design III report §8"),
  ],
  findings=("<p>The cooler is the clearest design decision in the plant. Ordinary cooling water at 30 °C would chill the tube walls below the urea "
            "crystallisation point and block the tubes, so the design uses tempered water at 60 → 65 °C to bring the stream from 120 °C to 90 °C at 25 kPa.</p>"),
  figures=[
    dict(n="GU.1", src="assets/img/projects/green-urea/pfd.webp", ratio="free", wide=True, label="PFD",
         caption="Process flow diagram of the green urea plant (Design III team document): CO₂ compressor train K-101, NH₃ pump P-101, synthesis reactor R-101, high-pressure stripper C-101, low-pressure decomposer V-101, vacuum flash separator V-102 and prilling tower / granulator U-101.",
         alt="Process flow diagram of the green urea synthesis plant"),
    dict(n="GU.2", src="assets/img/projects/green-urea/aveva-flowsheet.webp", ratio="16x9", wide=True, label="AVEVA process flowsheet",
         caption="Complete AVEVA Process Simulation flowsheet of the plant.", source="AVEVA PS"),
  ],
  refs=[],
),
# =====================================================================================
dict(
  slug="bio-smr", anchor="biosmr", code="BS", extra_anchors=["syngas"],
  kind="team", period="Design I & II",
  card_title="Bio-SMR: Cattle Manure to Hydrogen", card_key="bio",
  # Card shows the gas cooler / knock-out drum region of the interim AVEVA screenshot until the
  # full flowsheet export (three PFRs) arrives; the case page still marks BS.1 as interim.
  card_fig=dict(pos="30% 50%", interim=False),
  title="Bio-SMR: Cattle Manure-to-Hydrogen Process",
  subtitle="Two-semester academic feasibility and process design project",
  overview=("The project investigated the technical and economic feasibility of producing hydrogen-rich gas from small-cattle manure: "
            "anaerobic digestion to biogas, steam methane reforming in a plug-flow reactor, and purification to a hydrogen product. "
            "It is an academic feasibility and design project, not a published research paper or a commercial installation."),
  meta=[("m.type","Team project · Chemical Engineering Design I &amp; II (two semesters)"),
        ("m.role","Economic analysis and reactor sizing (Design I); complete AVEVA process simulation (Design II)"),
        ("m.software","AVEVA Process Simulation (my model) · Aspen Plus (a teammate's model) · Excel")],
  objective=("<p>Decide whether hydrogen-rich gas from small-cattle manure is technically and economically viable, and if so, design the process.</p>"),
  process=("<ol class='steps'><li>Collection and preparation of cattle manure.</li>"
           "<li>Anaerobic digestion to generate biogas.</li>"
           "<li>Biogas processing and methane utilisation.</li>"
           "<li>Steam methane reforming in a plug-flow reactor (PFR), then high- and low-temperature water-gas shift.</li>"
           "<li>Downstream gas processing.</li>"
           "<li>Hydrogen purification.</li></ol>"),
  mine=("<p><b>Design I:</b> I carried out the <b>economic analysis</b> (capital and operating cost estimates with CEPCI-scaled cost correlations) and contributed to the <b>reactor design</b>.</p>"
        "<p><b>Design II:</b> I independently developed the <b>complete process simulation in AVEVA Process Simulation</b>, which was used to cross-check the high-pressure gas separation and the overall material balance.</p>"),
  team=("<p>A teammate developed the corresponding simulation in <b>Aspen Plus</b>. Across the two semesters the team worked on:</p>"
        "<p><b>First semester:</b> market research, manure availability in Bolu, technical feasibility and the design of the digestion, compression, heat-exchange and reactor sections.</p>"
        "<p><b>Second semester:</b> full chemical process design, process simulation, and equipment and process development.</p>"),
  method=("<ul class='pts'><li><b>Simulation (my work):</b> complete AVEVA Process Simulation flowsheet from biogas to purified hydrogen: three plug-flow reactors (steam reformer, high-temperature shift and low-temperature shift), then the cooler, knock-out drum, MEA absorber and PSA.</li>"
          "<li><b>Cross-check:</b> an independent Aspen Plus model (teammate).</li>"
          "<li><b>Economics (my work, Design I):</b> equipment cost estimates scaled with CEPCI, installation factors and operating costs.</li></ul>"),
  results=[
    ("Manure feed basis, Bolu Province", "34,039 kg/h (299,000 t/year)", "reported", "Design I: 130,000 small cattle × 230 lb × 10 t per 1,000 lb per year"),
    ("Reactor volumes", "Reformer 17 m³ · HT shift 12 m³ · LT shift 9 m³", "reported", "Design I reactor design; shift stages at about 350 °C and 200 °C"),
    ("Biogas compression", "110 → 2,500 kPa", "reported", "Design I pipeline and compressor design"),
    ("Purification feed (syngas after shift)", "600 kmol/h at 300 °C, 2,096 kPa", "reported", "Design II basis: 65 % H₂, 15 % CO₂, 18 % H₂O, 1.7 % CO (mol)"),
    ("Hydrogen product in my AVEVA model", "99.5 mol % H₂; 380.5 kmol/h (801 kg/h)", "reported", "AVEVA product stream at 1,879 kPa and 42 °C (Design II report, p. 50)"),
    ("Purification equipment", "Cooler 417 m² · MEA absorber 0.75 m × 5.6 m packing · PSA beds 0.91 m × 3.64 m", "reported", "Design II report §2–5"),
  ],
  findings="",
  figures=[
    # BS.1 is INTERIM: the screenshot shows solver warning icons and an unclear "H2.z[N2] 0.994211" label.
    # It is marked "to be replaced" on the page and kept off the homepage card. Replace the file, then delete interim=True.
    dict(n="BS.1", src="assets/img/syngas-aveva.webp", ratio="free", wide=True, label="AVEVA flowsheet", interim=True,
         caption="Downstream gas processing and hydrogen purification section in AVEVA Process Simulation: syngas cooler, knock-out drum, absorber and PSA unit.",
         alt="AVEVA flowsheet of syngas cooling, knock-out drum, absorber and PSA for hydrogen recovery"),
  ],
  refs=[("Related code: mustafaChemEng/Syngas-Production-Process", "https://github.com/mustafaChemEng/Syngas-Production-Process")],
),
# =====================================================================================
dict(
  slug="biogas-psa", anchor="psa", code="PSA",
  kind="neutral", tag="Graduation Project I", period="Jan 2026",
  card_title="Biogas Upgrading by Pressure Swing Adsorption", card_key="psa",
  title="Biogas Upgrading by Pressure Swing Adsorption",
  subtitle="A dynamic two-bed PSA model in AVEVA Process Simulation: work in progress",
  overview=("Raw biogas is about 60 % methane and 40 % CO₂. A pressure swing adsorption (PSA) unit removes the CO₂ on zeolite while two beds take turns adsorbing and regenerating. "
            "I built a dynamic two-bed model of that unit in AVEVA Process Simulation and scripted its cycle. The pressure swing runs as designed; "
            "the model does not yet separate methane from CO₂, and that is the next step."),
  meta=[("m.type","Graduation Project I"),("m.period","January 2026"),("m.advisor","Dr. Özlem Ateş Duru"),
        ("m.status","Model built · separation is the next step"),
        ("m.software","AVEVA Process Simulation (dynamic) · MATLAB (cycle-data analysis)")],
  objective=("<p>Build a dynamic PSA model that can later be optimised and connected to plant data as a digital twin.</p>"),
  process=("<p>Two-bed Skarstrom cycle for a CH₄/CO₂ (60/40) feed on zeolite 13X. The cycle runs as four scripted steps: "
           "pressurise bed 1 (30 s), bed 1 produces (20 s), pressurise bed 2 (30 s), bed 2 produces (20 s), while the other bed vents.</p>"),
  mine=("<p>I built the two-bed PSA model in AVEVA Process Simulation, scripted the valve sequence as AVEVA scenarios, and exported the cycle data to MATLAB for analysis.</p>"),
  team=None,
  method=("<ul class='pts'><li>1-D packed-bed model with linear-driving-force kinetics, extended Langmuir isotherms and Ergun pressure drop.</li>"
          "<li>Cycle control: each step is an AVEVA scenario that sets the supply, product and vent valve positions, then runs for a fixed time (Fig. PSA.2).</li>"
          "<li>Cycle data exported to MATLAB for convergence and bed-loading analysis.</li>"
          "<li>Next stage, defined but not yet run: NSGA-II optimisation of purity, recovery and specific energy through the Python–AVEVA bridge.</li></ul>"),
  results=[
    ("Cycle", "4 scripted steps, 100 s per cycle", "checked", "AVEVA scenario editor (Fig. PSA.2)"),
    ("Bed pressure swing in the AVEVA run", "about 150 ↔ 430 kPa, beds in antiphase", "checked", "AVEVA junction-pressure trend (Fig. PSA.1)"),
  ],
  findings=("<p>The pressure swing works: the two beds alternate between about 150 and 430 kPa. The product purity, however, stays near the 60 mol % methane of the feed, "
            "so the beds are not yet adsorbing CO₂ selectively. Finding the cause in the bed model comes before any optimisation.</p>"),
  figures=[
    dict(n="PSA.1", src="assets/img/projects/biogas-psa/pressure-trend.webp", ratio="free", wide=True, label="Pressure swing",
         caption="Junction pressures of the two beds in the AVEVA run: each bed swings between about 150 and 430 kPa, in antiphase with the other.", source="AVEVA PS",
         alt="AVEVA trend of two bed pressures alternating between about 150 and 430 kPa"),
    dict(n="PSA.2", src="assets/img/projects/biogas-psa/cycle-step.webp", ratio="free", label="Scripted cycle step",
         caption="Step 2 of the cycle in the AVEVA scenario editor: bed 1 produces while bed 2 vents; the scenario sets each valve, then runs for 20 s.", source="AVEVA PS",
         alt="AVEVA scenario editor listing valve position commands for cycle step 2"),
  ],
  refs=[],
),
# =====================================================================================
dict(
  slug="safawater", anchor="safawater", code="SW",
  kind="concept", period="Dec 2025",
  card_title="SafaWater: Off-Grid Water Purification (Concept)", card_key=None,
  card_fig=dict(pos="50% 50%"),
  title="SafaWater: Off-Grid Water Purification",
  subtitle="Concept project, currently paused; not deployed and not funded",
  overview=("A concept for communities without a reliable grid: ultrafiltration (UF) and reverse osmosis (RO) powered by solar panels, with a battery for the evening and a fuel cell as backup when the battery runs low. "
            "SafaWater is a concept and is paused. It has not been deployed or funded."),
  meta=[("m.type","Clean-technology venture concept"),("m.status","Concept · paused"),("m.software","AVEVA Process Simulation")],
  objective=("<p>Model the power side and the water side together, to see whether a solar-plus-storage system can run a small UF–RO train through the day and night.</p>"),
  process=("<p>Feed water passes through ultrafiltration and then reverse osmosis. Solar panels power the train in daylight; a battery covers the evening; a fuel cell takes over as backup when the battery runs low.</p>"),
  mine=("<p>I modelled the power network and the UF–RO train together in AVEVA Process Simulation.</p>"),
  team=None,
  method=("<ul class='pts'><li>Combined electrical and process model in AVEVA Process Simulation, so that power supply and water production are solved together.</li></ul>"),
  results=[],
  findings=("<p class='note'>Production figures are not shown while they are checked against the correct model version.</p>"),
  figures=[
    dict(n="SW.1", src="assets/img/safawater-aveva.webp", ratio="free", wide=True, label="AVEVA flowsheet",
         caption="Earlier AVEVA version: solar panels and wind turbines with battery storage feeding the UF–RO train. The current concept replaces wind with a fuel-cell backup.",
         alt="Earlier AVEVA flowsheet of solar panels, wind turbines and a battery powering an ultrafiltration and reverse osmosis train"),
  ],
  refs=[("Note: Modelling SafaWater in AVEVA Process Simulation", "../blog.html#safawater")],
),
# =====================================================================================
dict(
  slug="sharbot", anchor="sharbot", code="SH",
  kind="neutral", tag="Modelling project", period="May – Jul 2025",
  card_title="Sharbot Fermentation Lifecycle Model", card_key=None,
  card_fig=dict(pos="50% 50%"),
  title="Sharbot Fermentation Lifecycle Model",
  subtitle="Dynamic model of sugar → ethanol → vinegar in MATLAB/Simulink",
  overview=("A dynamic model of a two-stage fermentation: yeast converts sugar to ethanol, then acetic-acid bacteria convert ethanol to acetic acid, with the switch from anaerobic to aerobic conditions."),
  meta=[("m.period","May – July 2025"),("m.software","MATLAB / Simulink")],
  objective=("<p>Predict how sugar, ethanol, acetic acid, CO₂ and pH change through the whole fermentation lifecycle.</p>"),
  process=("<p>Stage 1 (anaerobic): yeast growth and ethanol production with CO₂ release. Stage 2 (aerobic): acetic-acid bacteria oxidise ethanol to acetic acid; falling pH inhibits growth.</p>"),
  mine=("<p>I built the Simulink model: Monod growth kinetics, CO₂ release, pH inhibition and the stage switch.</p>"),
  team=None,
  method=("<ul class='pts'><li>Monod kinetics for both organisms, product and pH inhibition terms, solved in Simulink.</li></ul>"),
  results=[],
  findings="",
  figures=[
    dict(n="SH.1", src="assets/img/sharbot-simulink.webp", ratio="free", wide=True, label="Simulink model",
         caption="Simulink model: yeast and acetic-acid bacteria growth, ethanol, acetic acid, CO₂ and pH.",
         alt="Simulink block diagram of the Sharbot fermentation model"),
    dict(n="SH.2", src="assets/img/sharbot-scope.webp", ratio="free", label="Simulation results",
         caption="Product concentrations and pH over time.", alt="Simulink scope showing concentrations and pH over time"),
  ],
  refs=[("Note: Simulating the lifecycle of Sharbot fermentation", "../blog.html#sharbot")],
),
]

# Homepage selection, in order (first one is the wide feature card).
HOME = ["digital-twin", "power-to-methane", "green-urea", "bio-smr"]

# Smaller tools on the projects page (existing, public GitHub repositories).
SMALL = [
  ("Batch reactor, A → B → C", "https://github.com/mustafaChemEng/BatchReactor_AtoBtoC_Simulation", "MATLAB/Simulink model of series reactions to find the best stopping time."),
  ("CSTR simulation", "https://github.com/mustafaChemEng/CSTR-Reactor-Simulation", "Python model of reactions in a continuous stirred-tank reactor."),
  ("Crude oil pipeline design", "https://github.com/mustafaChemEng/Crude-Oil-Pipeline-System-Design", "C++ program that picks the optimum pipe diameter and pump for a refinery crude line."),
  ("Green hydrogen toolbox", "https://github.com/mustafaChemEng/green-hydrogen-toolbox", "Streamlit app with modules for renewable power, electrolyser sizing and water cost."),
]
