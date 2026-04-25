import streamlit as st
import math

st.set_page_config(page_title="FitJourney", page_icon="🌿", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700&family=DM+Sans:wght@300;400;500&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: #0e1208; }
section.main > div { max-width: 700px; margin: 0 auto; padding: 2rem 1.5rem 5rem; }
h1,h2,h3 { font-family:'Syne',sans-serif !important; }
label, p { color: #b8c4a8 !important; }
label { font-size:0.75rem !important; text-transform:uppercase; letter-spacing:0.1em; font-weight:500 !important; }
input[type="number"] {
    background: #1a2110 !important; border: 1.5px solid #2e3d20 !important;
    border-radius: 10px !important; color: #e8f0d8 !important;
    font-family:'DM Sans',sans-serif !important; font-size:1rem !important;
}
input[type="number"]:focus { border-color: #5a8a30 !important; box-shadow: 0 0 0 3px rgba(90,138,48,0.18) !important; }
[data-baseweb="select"] > div {
    background: #1a2110 !important; border: 1.5px solid #2e3d20 !important;
    border-radius: 10px !important; color: #e8f0d8 !important;
}
[data-baseweb="select"] svg { fill: #5a8a30 !important; }
[data-baseweb="popover"] { background:#1a2110 !important; border:1px solid #2e3d20 !important; }
[role="option"] { background:#1a2110 !important; color:#e8f0d8 !important; }
[role="option"]:hover { background:#2e3d20 !important; }
[data-baseweb="slider"] [data-testid="stThumbValue"] { color:#5a8a30 !important; font-weight:600; }
[data-baseweb="slider"] div[role="slider"] { background:#5a8a30 !important; border-color:#5a8a30 !important; }
.stButton > button {
    width: 100%; background: transparent !important; color: #7ab840 !important;
    border: 2px solid #5a8a30 !important; border-radius: 12px !important;
    font-family: 'Syne', sans-serif !important; font-size: 1rem !important;
    font-weight: 700 !important; padding: 0.75rem !important; letter-spacing: 0.06em;
    transition: all 0.2s !important;
}
.stButton > button:hover { background: #1e3010 !important; border-color: #7ab840 !important; color: #a8d870 !important; }
[data-testid="stExpander"] {
    background: #141a0c !important; border: 1.5px solid #2e3d20 !important;
    border-radius: 12px !important; margin-bottom: 0.6rem !important;
}
[data-testid="stExpander"] summary { color: #e8f0d8 !important; font-family: 'Syne', sans-serif !important; font-weight: 600 !important; font-size: 0.95rem !important; }
[data-testid="stExpander"] svg { fill: #5a8a30 !important; }
[data-testid="stMetric"] { background: #141a0c; border: 1.5px solid #2e3d20; border-radius: 12px; padding: 1rem; }
[data-testid="stMetricValue"] { color: #7ab840 !important; font-family:'Syne',sans-serif !important; }
[data-testid="stMetricLabel"] { color: #6a7a58 !important; font-size:0.72rem !important; text-transform:uppercase; letter-spacing:0.08em; }
hr { border-color: #2e3d20 !important; }
[data-testid="stAlert"] { border-radius:12px !important; border-width:1.5px !important; }
.sec-head {
    font-family: 'Syne', sans-serif; font-size: 1.15rem; font-weight: 700;
    color: #a8d870; margin: 1.8rem 0 0.8rem;
    padding-bottom: 0.4rem; border-bottom: 1.5px solid #2e3d20;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style='text-align:center; padding:2.5rem 0 1.5rem;'>
  <div style='font-size:2.8rem; margin-bottom:0.5rem;'>🌿</div>
  <h1 style='font-family:Syne,sans-serif; font-size:2.4rem; font-weight:700;
             color:#a8d870; margin:0 0 0.3rem; letter-spacing:0.03em;'>FitJourney</h1>
  <p style='color:#4a5a38; font-size:0.95rem; margin:0;'>Your personal weight-loss companion</p>
</div>
""", unsafe_allow_html=True)

st.markdown("<div class='sec-head'>📋 Your Details</div>", unsafe_allow_html=True)

c1, c2 = st.columns(2)
with c1:
    age    = st.number_input("Age (years)",     min_value=10,  max_value=100, value=25)
    height = st.number_input("Height (cm)",     min_value=100, max_value=250, value=170)
with c2:
    gender = st.selectbox("Gender", ["Male", "Female"])
    weight = st.number_input("Current Weight (kg)", min_value=30.0, max_value=300.0, value=75.0, step=0.5)

activity = st.selectbox("Activity Level", [
    "Sedentary (desk job, little exercise)",
    "Lightly active (light exercise 1-3 days/week)",
    "Moderately active (exercise 3-5 days/week)",
    "Very active (hard exercise 6-7 days/week)"
])

target_loss = st.slider("Target weight loss (kg)", min_value=1.0, max_value=50.0, value=10.0, step=0.5)

st.write("")
go = st.button("Generate My Plan")

if go:
    h_m       = height / 100
    bmi       = weight / h_m**2
    tgt_wt    = weight - target_loss
    tgt_bmi   = tgt_wt / h_m**2
    bmr = (10*weight + 6.25*height - 5*age + (5 if gender=="Male" else -161))
    factors = {
        "Sedentary (desk job, little exercise)": 1.2,
        "Lightly active (light exercise 1-3 days/week)": 1.375,
        "Moderately active (exercise 3-5 days/week)": 1.55,
        "Very active (hard exercise 6-7 days/week)": 1.725,
    }
    tdee        = bmr * factors[activity]
    daily_cal   = round(tdee - 500)
    days_needed = math.ceil(target_loss * 7700 / 500)
    weeks       = math.ceil(days_needed / 7)
    protein_g   = round(weight * 1.6)
    carbs_g     = round((daily_cal * 0.40) / 4)
    fat_g       = round((daily_cal * 0.25) / 9)

    if bmi < 18.5:   bmi_cat, bmi_icon = "Underweight", "🔵"
    elif bmi < 25:   bmi_cat, bmi_icon = "Healthy Weight", "🟢"
    elif bmi < 30:   bmi_cat, bmi_icon = "Overweight", "🟡"
    else:            bmi_cat, bmi_icon = "Obese", "🔴"

    st.markdown("<div class='sec-head'>📊 Your BMI Result</div>", unsafe_allow_html=True)
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("BMI Score",     f"{bmi:.1f}",        bmi_cat)
    m2.metric("Category",      bmi_icon,            bmi_cat)
    m3.metric("Target Weight", f"{tgt_wt:.1f} kg",  f"-{target_loss} kg")
    m4.metric("Target BMI",    f"{tgt_bmi:.1f}",    "after loss")
    st.progress(min(int((bmi - 10) / 35 * 100), 100))
    st.caption("Scale: 10 (very low) to 45 (very high)   |   Healthy range: 18.5 to 24.9")

    st.markdown("<div class='sec-head'>🎯 Your Plan at a Glance</div>", unsafe_allow_html=True)
    p1, p2, p3, p4 = st.columns(4)
    p1.metric("Daily Calories", f"{daily_cal} kcal")
    p2.metric("Days to Goal",   str(days_needed))
    p3.metric("Weeks to Goal",  str(weeks))
    p4.metric("Your TDEE",      f"{round(tdee)} kcal")
    st.info(
        f"Based on a 500 kcal/day deficit — the safest sustainable rate (about 0.5 kg/week). "
        f"Your body burns {round(tdee)} kcal naturally each day. Eating {daily_cal} kcal creates the gap needed to reach your goal in roughly {weeks} weeks."
    )

    st.markdown("<div class='sec-head'>🥗 Daily Diet Plan</div>", unsafe_allow_html=True)
    st.write(f"Your daily targets: **{daily_cal} kcal** — Protein **{protein_g} g** · Carbs **{carbs_g} g** · Fats **{fat_g} g**")

    if gender == "Female":
        meals = {
            "🌅 Breakfast  (7 – 8 am)": [
                "2 boiled eggs + 1 slice whole-grain toast",
                "1 medium banana or apple",
                "1 cup green tea — no sugar",
            ],
            "🍎 Mid-morning snack  (10 – 11 am)": [
                "A small handful of mixed nuts — almonds, walnuts",
                "1 cup low-fat yogurt",
            ],
            "☀️ Lunch  (1 – 2 pm)": [
                "1 cup brown rice or 2 chapatis",
                "Lentil dal or grilled chicken — 100 g",
                "Mixed vegetable salad with lemon dressing",
                "1 cup buttermilk",
            ],
            "🌤️ Afternoon snack  (4 – 5 pm)": [
                "1 fruit — orange, pear, or guava",
                "5 to 6 whole-grain crackers",
            ],
            "🌙 Dinner  (7 – 8 pm)": [
                "Grilled fish or paneer — 100 g",
                "1 cup steamed vegetables — broccoli, carrot, beans",
                "1 small bowl vegetable soup",
                "1 chapati — skip rice at dinner",
            ],
        }
    else:
        meals = {
            "🌅 Breakfast  (7 – 8 am)": [
                "3 boiled eggs or a 2-egg vegetable omelette",
                "2 slices whole-grain toast with peanut butter",
                "1 cup green tea or black coffee",
            ],
            "🍎 Mid-morning snack  (10 – 11 am)": [
                "1 cup Greek yogurt with a handful of berries",
                "20 to 25 almonds",
            ],
            "☀️ Lunch  (1 – 2 pm)": [
                "1.5 cups brown rice or 3 chapatis",
                "Grilled chicken breast — 150 g — or fish",
                "Mixed salad with olive oil dressing",
                "1 cup dal or legumes",
            ],
            "🌤️ Afternoon snack  (4 – 5 pm)": [
                "Protein shake or 2 boiled eggs",
                "1 banana or 1 boiled sweet potato",
            ],
            "🌙 Dinner  (7 – 8 pm)": [
                "Grilled salmon or chicken — 150 g",
                "2 cups steamed vegetables",
                "1 bowl lentil soup",
                "1 to 2 chapatis — avoid white rice at night",
            ],
        }

    for meal_name, items in meals.items():
        with st.expander(meal_name, expanded=False):
            for item in items:
                st.write(f"• {item}")

    st.success("Drink 2.5 to 3 litres of water every day. Cut out sugary drinks, ultra-processed snacks, and eating after 9 pm.")

    st.markdown("<div class='sec-head'>🏃 Household Exercise Plan</div>", unsafe_allow_html=True)
    st.write("All exercises below need zero equipment — just floor space in your room. Aim for 5 to 6 days per week.")

    exercises = [
        {
            "title": "🚶  Brisk Walking — indoors or around your home",
            "target": "1 session · 30 to 45 minutes daily",
            "how": "Walk at a pace fast enough that you can talk but not sing. Use the stairs whenever you can instead of sitting still.",
            "burns": "200 to 300 kcal per session",
        },
        {
            "title": "⬇️  Squats",
            "target": "3 sets · 15 to 20 reps · rest 60 seconds between sets",
            "how": "Stand with feet shoulder-width apart. Lower your body as if sitting into a chair, keeping your back straight and knees behind your toes. Push back up through your heels.",
            "burns": "100 to 150 kcal per session",
        },
        {
            "title": "💪  Push-ups",
            "target": "3 sets · 10 to 15 reps · rest 45 seconds between sets",
            "how": "Hands slightly wider than shoulder-width, body in a straight line from head to heels. If too hard, start on your knees. Lower your chest to the floor and push back up.",
            "burns": "50 to 100 kcal per session",
        },
        {
            "title": "🧘  Plank Hold",
            "target": "3 sets · hold 20 to 40 seconds · rest 30 seconds",
            "how": "Rest on your forearms and toes. Keep your body completely straight — no sagging hips, no raised bum. Breathe steadily and hold.",
            "burns": "30 to 50 kcal per session",
        },
        {
            "title": "🦵  Jumping Jacks",
            "target": "3 sets · 30 reps · use as your warm-up",
            "how": "Jump feet apart while raising arms overhead, then jump feet together while lowering arms. Keep a steady rhythm. Great to start every session.",
            "burns": "100 to 150 kcal per session",
        },
        {
            "title": "🪑  Chair Dips — any sturdy chair works",
            "target": "3 sets · 10 to 12 reps · rest 60 seconds",
            "how": "Sit on the edge of the chair, grip the front edge with both hands, slide off and lower yourself by bending your elbows to 90 degrees, then push back up. Targets your triceps and shoulders.",
            "burns": "50 to 80 kcal per session",
        },
        {
            "title": "🏋️  Stair Climbing — if you have stairs at home",
            "target": "5 to 8 rounds · up and down counts as 1 round",
            "how": "Walk or jog up and down your stairs at a steady pace. Hold the railing for safety. Excellent for legs, glutes, and cardiovascular endurance.",
            "burns": "150 to 200 kcal per session",
        },
        {
            "title": "🤸  Mountain Climbers",
            "target": "3 sets · 20 reps (10 per leg) · rest 45 seconds",
            "how": "Start in a push-up position with arms straight. Drive your right knee toward your chest, return it, then drive your left knee. Alternate quickly. Keep your hips level throughout.",
            "burns": "80 to 120 kcal per session",
        },
    ]

    for ex in exercises:
        with st.expander(ex["title"], expanded=False):
            st.write(f"**Target:** {ex['target']}")
            st.write(f"**How to do it:** {ex['how']}")
            st.write(f"**Calories burned:** {ex['burns']}")

    st.info("Full session takes about 50 to 60 minutes. Total burn: roughly 700 to 1000 kcal per session.")

    st.markdown("<div class='sec-head'>📅 Weekly Schedule</div>", unsafe_allow_html=True)
    schedule = [
        ("Monday",    "Full workout + 30-min walk"),
        ("Tuesday",   "Squats · Push-ups · Plank only"),
        ("Wednesday", "Rest day — light stretching"),
        ("Thursday",  "Full workout + stair climbing"),
        ("Friday",    "Jumping jacks + mountain climbers"),
        ("Saturday",  "45-min walk + chair dips"),
        ("Sunday",    "Complete rest or gentle yoga"),
    ]
    for day, plan in schedule:
        icon = "😴" if "Rest" in plan or "rest" in plan or "yoga" in plan else "🏋️"
        st.write(f"{icon} **{day}** — {plan}")

    st.markdown("<div class='sec-head'>💡 Tips to Stay on Track</div>", unsafe_allow_html=True)
    tips = [
        "Weigh yourself **once a week**, same time, same clothes — not every day. Daily weight swings are just water, not fat.",
        "Sleep **7 to 8 hours** every night. Poor sleep raises ghrelin (your hunger hormone) and makes cravings much worse.",
        "Never skip breakfast — it stabilises blood sugar and stops you overeating at lunch.",
        "Swap white rice and white bread for **brown rice, oats, or chapati**. Same comfort, far less blood-sugar spike.",
        "Cut all sugary drinks completely. Just one can of cola a day adds 150 kcal — that undoes 20 minutes of exercise.",
        "Take progress photos every two weeks. The mirror and how your clothes fit tell more truth than the scale.",
        "If you miss a day, don't quit — just continue the next morning. **Consistency beats perfection every single time.**",
    ]
    for t in tips:
        st.write(f"✅ {t}")

    st.divider()
    st.caption("This plan is for general guidance only. Please consult a doctor or licensed nutritionist before starting any diet or exercise programme, especially if you have an existing medical condition.")
