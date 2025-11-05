import streamlit as st

st.set_page_config(page_title="Econometric", page_icon="👋", layout="wide")

# Sidebar navigation
st.sidebar.title("Navigation")
section = st.sidebar.selectbox(
    "Select Section:",
    [
        "Introduction",
        # "Data & Methodology",
        # "OLS Regression Equation",
        "Model Diagnostics",
        "Key Findings",
        "Policy Implications",
        # "Socioeconomic Context",
    ],
)

# Title
st.title("Econometric & Machine Learning Analysis of Education Data")

if section == "Introduction":
    # Slide 1: Introduction
    st.header("🎓 Introduction")
    st.write("""
    Education drives economic development. By identifying what shapes student outcomes, 
    we can help policymakers make smarter, more equitable decisions.
    """)

    # Slide 2: Data & Methodology
    st.header("📁 Data & Methodology")
    st.write("""
    We analyzed data from over 4,000 students using 14 predictors—ranging from socioeconomic status (ESCS) 
    and language background to psychological traits like anxiety and curiosity.

    Our model is based on multiple linear regression, extended with interaction terms and a quadratic term for ESCS. 
    These additions revealed patterns a purely linear model would miss.
    """)

    st.title("📐 OLS Regression Equation")

    st.write("This is the estimated regression equation for predicting PV1MATH:")

    st.latex(r"""
    \begin{aligned}
    \widehat{MATH} =\ & 569.59 + 26.59 \cdot socioeconomic status + \\
    & 4.87 \cdot socioeconomic status^2 + 9.75 \cdot socioeconomic status \cdot Gender \\
    & - 23.85 \cdot LANGN - 12.09 \cdot Gender - 39.77 \cdot IMMIG_3 \\
    & - 2.54 \cdot BELONG + 12.47 \cdot DISCLIM - 20.63 \cdot Mathematics Anxiety \\
    & + 4.96 \cdot Mathematics Anxiety \cdot Gender - 2.67 \cdot socioeconomic status \cdot Mathematics Anxiety \cdot Gender \\
    & + 9.26 \cdot Curiosity - 4.00 \cdot Working in household/take care of family members \\
    & - 3.67 \cdot Exercise a sport  + \varepsilon
    \end{aligned}
    """)

    st.caption(
        "Note: ε represents the error term. Coefficients are rounded to two decimal places."
    )

# Slide 3: Diagnostics
if section == "Model Diagnostics":
    st.header("🧪 Model Diagnostics")
    st.markdown("""
    - ✅ No severe multicollinearity (VIF check)
    - ⚠️ Breusch-Pagan test indicated heteroskedasticity
    - ✅ HC3 robust standard errors applied
    - ✅ Residuals approximately normal
    """)
    try:
        st.image(
            "src/content/img/residuals.png",
            caption="Residuals approximately normal",
            use_container_width=False,
            width=600,  # Adjust as needed for your preferred size
        )
    except FileNotFoundError:
        st.warning("SES x Language interaction plot not found")
    except Exception as e:
        st.warning(f"Error loading socioeconomic plot: {e}")

if section == "Key Findings":
    # Slide 4: Key Findings
    st.header("📌 Key Findings")
    st.write("""
    - **ESCS**: Strong positive effect (+26.6 points per unit)
    - **LANGN** & **IMMIG_3**: Linked to lower scores
    - **ANXMAT**: Large negative impact
    - **CURIOAGR**: Strong positive impact
    """)

    st.subheader("📈 Nonlinear & Interaction Effects")
    st.write("""
    - **Quadratic ESCS term**: Positive and significant — socioeconomic advantage compounds at higher levels.
    """)

    # Place the two Key Findings images side-by-side
    cols = st.columns(2)
    with cols[0]:
        st.image(
            "src/content/img/socioeco.png",
            caption="Socioeconomic factor on Achievement",
            use_container_width=True,
            width=600,
        )
    with cols[1]:
        st.image(
            "src/content/img/mathanx.png",
            caption="Interaction Math Anxiety x Gender on Achievement",
            use_container_width=True,
            width=600,
        )

    st.write("""- **ANXMAT × Gender**: Anxiety affects genders differently, highlighting the need for targeted interventions.
    """)

# Slide 5: Policy Implications
if section == "Policy Implications":
    st.header("🏛️ Policy Implications")
    st.write("""
    Based on our model, we recommend:

    1. **Address socioeconomic inequality** as primary intervention
    2. **Provide targeted language support** for non-German speakers  
    3. **Implement early intervention** programs addressing both factors
    4. **Consider compounding effects** of multiple disadvantages
    5. **Tackle math anxiety**
    6. **Foster curiosity and engagement**
    """)

    # Slide 6: Broader Context
    st.header("🌍 Socioeconomic Context")
    st.write("""
    Poverty isn’t a temporary setback—it’s a chronic condition for many. Our data reflects this: 
    socioeconomic status remains the strongest predictor of performance. 
    Addressing educational inequality requires systemic support beyond the classroom.
    """)

    # Slide 7: Machine Learning Transition
    st.header("🤖 Machine Learning Extension")
    st.write("""
    To complement our econometric model, we built a machine learning model to capture complex, nonlinear patterns. 
    This approach enhances predictive accuracy and deepens our understanding of student outcomes.
    """)

    # Technical details
    with st.expander("Technical Details"):
        st.markdown("""
        - **Data:** PISA 2022 Germany (4,469 students)
        - **Method:** regression modeling
        - **Significance:** p < 0.05 for all key findings
        - **Software:** Python (pandas, scikit-learn, scipy)
        """)

# Footer
st.markdown("---")
st.caption("• Education Data Analysis • 2025 *Data Science WBS Capstone Project*")
