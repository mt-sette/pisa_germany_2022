import streamlit as st
import pandas as pd
from joblib import load

# Page configuration
st.set_page_config(
    page_title="PISA 2022 Germany Analysis", page_icon="📊", layout="wide"
)

# Header
st.title("PISA 2022 Germany Analysis")
st.markdown(
    "**Research Question:** Do migrant children perform worse due to language barriers or low socioeconomic status?"
)
st.markdown("**Sample:** 5,046 students | **Data:** PISA 2022 Germany")

# Sidebar navigation
st.sidebar.title("Navigation")
section = st.sidebar.selectbox(
    "Select Section:",
    [
        "Overview",
        "Key Findings",
        "Analysis",
        "Score Prediction",
        "Conclusions",
        "Education Analyst",
    ],
)

if section == "Overview":
    st.header("📊 Overview")

    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Sample", "5,046")
    with col2:
        st.metric("German Speakers", "82.4%")
    with col3:
        st.metric("Reading Gap", "85.5 pts")
    with col4:
        st.metric("SES Effect", "+34 pts")

    st.markdown("""
    **Methodology:** Sequential regression modeling to decompose variance explained by:
    - Socioeconomic Status (SES) 
    - Language at Home (German vs Other)
    - Migration Status
    """)

elif section == "Key Findings":
    st.header("🔍 Key Findings")

    # Achievement gaps
    st.subheader("Raw Achievement Gaps")
    scores_data = pd.DataFrame(
        {
            "Subject": ["Mathematics", "Reading", "Science"],
            "German Speakers": [500.0, 506.1, 520.7],
            "Other Language": [427.6, 420.6, 433.0],
            "Gap (points)": [72.4, 85.5, 87.7],
        }
    )
    st.dataframe(scores_data, use_container_width=True)

    # Variance explained
    st.subheader("Variance Explained (R²)")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("SES alone", "13.5%")
    with col2:
        st.metric("Language alone", "7.2%")
    with col3:
        st.metric("Language beyond SES", "3.7%")

    # Key insight
    st.info(
        "**Key Insight:** Students speaking other languages have significantly lower SES (-0.641 vs +0.040), but language barriers still have an independent effect."
    )

elif section == "Analysis":
    st.header("📈 Analysis")

    # SES x Language interaction analysis
    st.subheader("SES x Language Interaction")

    try:
        st.image(
            "src/img/ses_language_interaction.png",
            caption="Interaction of SES and Language on Achievement",
            use_container_width=False,
            # width=800,  # Adjust as needed for your preferred size
        )
    except FileNotFoundError:
        st.warning("SES x Language interaction plot not found")
    except Exception as e:
        st.warning(f"Error loading SES x Language interaction plot: {e}")

    # Regression results with interaction term
    st.subheader("Regression Results with SES x Language Interaction")
    interaction_results = pd.DataFrame(
        {
            "Model": [
                "SES only",
                "Language only",
                "SES + Language",
                "SES + Language + SES x Language",
            ],
            "R²": [0.135, 0.072, 0.172, 0.178],
            "MAE": [79.5, 82.6, 77.5, 76.9],
        }
    )
    st.dataframe(interaction_results, use_container_width=True)

    # Coefficients
    st.subheader("Key Coefficients (SES + Language Model)")
    coef_data = pd.DataFrame(
        {
            "Variable": ["SES (per SD)", "Language (German vs Other)"],
            "Coefficient": [34.0, -64.1],
            "Interpretation": [
                "Points per SD increase in SES",
                "Points difference (German speakers higher)",
            ],
        }
    )
    st.dataframe(coef_data, use_container_width=True)

    # Subject-specific analysis
    try:
        st.image(
            "src/img/subject_comparison.png",
            caption="Subject-Specific Analysis",
            use_container_width=True,
        )
    except FileNotFoundError:
        st.warning("Subject comparison plot not found")
    except Exception as e:
        st.warning(f"Error loading subject comparison plot: {e}")

    # Residual Analysis
    st.subheader("Residual Analysis")
    try:
        st.image(
            "src/img/residual_analysis.png",
            caption="Residuals after Controlling for SES",
            use_container_width=True,
        )
    except FileNotFoundError:
        st.warning("Residual analysis plot not found")
    except Exception as e:
        st.warning(f"Error loading residual analysis plot: {e}")

    st.subheader("Residuals: Mean Residuals by Language Group")
    residuals_summary = pd.DataFrame(
        {
            "mean": [10.25, -48.13],
            "std": [94.55, 104.48],
            "count": [4160, 886],
        },
        index=["German", "Other Language"],
    )
    st.dataframe(residuals_summary, use_container_width=True)

    # Summary metrics and interpretation
    mean_diff = 58.38
    st.metric("Mean difference (German − Other)", f"{mean_diff:.2f} pts")
    st.markdown(
        "**Interpretation:** After controlling for SES, language minorities score 58.4 points lower."
    )

    # T-test reporting
    t_stat = 16.374
    p_val = 0.0
    st.markdown(f"**T-test:** t = {t_stat:.3f}, p = {p_val:.4f}")
    st.success("*** Highly significant difference (p < 0.001) ***")

elif section == "Score Prediction":
    st.header("Score Prediction")

    st.markdown(
        """
        Upload a CSV with the same feature columns used to train the model.
        """
    )

    uploaded_file = st.file_uploader("Upload CSV file with features", type=["csv"])
    if uploaded_file is None:
        st.info("Please upload a CSV file to make predictions.")
    else:
        try:
            df = pd.read_csv(uploaded_file)
        except Exception as e:
            st.error(f"Failed to read CSV: {e}")
            df = None

        if df is not None:
            st.subheader("Preview of uploaded data")
            st.dataframe(df.head(), use_container_width=True)

            # attempt to load model and feature list from a few likely locations
            

            model_path = "./src/models/hgbr_pipeline.joblib"
            feat_path = "./src/models/feature_names.joblib"

            model = None
            features = None
            model_err = None
            feat_err = None

            # Load the model and features
            try:
                model = load(model_path)
            except Exception as e:
                model_err = str(e)
                model = None

            try:
                features = load(feat_path)
            except Exception as e:
                feat_err = str(e)
                features = None

            if model is None:
                st.error(
                    "Model file hgbr_pipeline.joblib not found in expected locations. "
                )
            elif features is None:
                st.error(
                    "Feature list file feature_names.joblib not found in expected locations. "
                )
            else:
                # ensure features is a list-like
                try:
                    feature_list = list(features)
                except Exception:
                    st.error("Loaded feature_names.joblib is not a list of feature names.")
                    feature_list = None

                if feature_list:
                    missing = [f for f in feature_list if f not in df.columns]
                    if missing:
                        st.error(
                            "Uploaded CSV is missing required features. Missing columns: "
                            + ", ".join(missing)
                        )
                    else:
                        X = df[feature_list].copy()
                        # minimal preprocessing for NA values
                        X = X.fillna(0)

                        # Display pre-computed model performance (from training/eval)
                        col_a, col_b, col_c, col_d = st.columns(4)
                        with col_a:
                            st.metric("HGBR R²", "0.729")
                        with col_b:
                            st.metric("HGBR MAE", "36.428")
                        with col_c:
                            st.metric("HGBR RMSE", "45.539")
                        with col_d:
                            st.metric("HGBR MAPE", "7.924%")
                        st.caption("Model metrics shown are from the HistGradientBoostingRegressor evaluation on holdout / test set.")

                        try:
                            preds = model.predict(X)
                        except Exception as e:
                            st.error(f"Model prediction failed: {e}")
                            preds = None

                        if preds is not None:
                            df_out = df.copy()
                            df_out["predicted_score"] = preds

                            st.subheader("Predictions")
                            st.dataframe(df_out[feature_list + ["predicted_score"]].head(), use_container_width=True)

                            # choose row to inspect
                            idx = st.number_input(
                                "Select row index to inspect prediction",
                                min_value=0,
                                max_value=max(0, len(df_out) - 1),
                                value=0,
                                step=1,
                            )

                            pred_value = float(df_out.loc[idx, "predicted_score"])
                            st.metric("Predicted Score", f"{pred_value:.2f}")

                            # Simple recommendation based on score ranges (adjust as needed)
                            if pred_value < 350:
                                rec = "Low score — consider targeted interventions (SES support, language programs, tutoring)."
                            elif pred_value < 450:
                                rec = "Below average — targeted support recommended (language support, mentoring)."
                            else:
                                rec = "Average or above — maintain current support; monitor progress."

                            st.markdown(f"**Recommendation:** {rec}")

                           
                           
                            
                            try:
                                csv = df_out.to_csv(index=False).encode("utf-8")
                                st.download_button(
                                    label="Download predictions as CSV",
                                    data=csv,
                                    file_name="predictions.csv",
                                    mime="text/csv",
                                )
                            except Exception:
                                pass

elif section == "Conclusions":
    st.header("💡 Conclusions")

    # Final answer
    st.success(
        "**Answer:** Both SES and language matter, but SES is ~2x more important. However, language barriers have a meaningful INDEPENDENT effect."
    )

    # Key findings summary
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        **Primary Driver:**
        - SES explains 13.5% of variance
        - 1 SD increase in SES → +34 points
        - Students with language barriers have lower SES
        """)

    with col2:
        st.markdown("""
        **Secondary Factor:**
        - Language explains 7.2% of variance
        - Language adds 3.7% beyond SES
        - 58.4 point gap persists after controlling for SES
        """)

    # Policy implications
    st.subheader("Policy Implications")
    st.markdown("""
    1. **Address socioeconomic inequality** as primary intervention
    2. **Provide targeted language support** for non-German speakers  
    3. **Implement early intervention** programs addressing both factors
    4. **Consider compounding effects** of multiple disadvantages
    """)

    # Technical details
    with st.expander("Technical Details"):
        st.markdown("""
        - **Data:** PISA 2022 Germany (5,046 students)
        - **Method:** Sequential regression modeling
        - **Significance:** p < 0.001 for all key findings
        - **Software:** Python (pandas, scikit-learn, scipy)
        """)

if section == "Education Analyst":
    import os
    from llama_index.llms.groq import Groq
    from llama_index.embeddings.huggingface import HuggingFaceEmbedding
    from llama_index.core import StorageContext, load_index_from_storage
    from llama_index.core.chat_engine import ContextChatEngine
    from llama_index.core.memory import ChatMemoryBuffer
    from llama_index.core.base.llms.types import ChatMessage, MessageRole
    import streamlit as st
    from datetime import datetime

    # llm
    model = "llama-3.3-70b-versatile"

    llm = Groq(
        model=model,
        # api_key=st.secrets["default"]["GROQ_API_KEY"]
        token=st.secrets["GROQ_API_KEY"],  # when you're running local
    )

    # embeddings
    embedding_model = "sentence-transformers/all-MiniLM-L6-v2"
    embeddings_folder = "./content/embedding_model/"

    embeddings = HuggingFaceEmbedding(
        model_name=embedding_model,
        cache_folder=embeddings_folder,
        token=st.secrets["HF_TOKEN"],
    )
    # load Vector Database
    # allow_dangerous_deserialization is needed. Pickle files can be modified to deliver a malicious payload that results in execution of arbitrary code on your machine
    storage_context = StorageContext.from_defaults(
        persist_dir="./content/vector_index3"
    )
    vector_index = load_index_from_storage(storage_context, embed_model=embeddings)

    # retriever
    retriever = vector_index.as_retriever(similarity_top_k=2)

    # prompt
    prefix_messages = [
        ChatMessage(
            role=MessageRole.SYSTEM,
            content=(
                "You are a highly specialized educational advisor chatbot focused on advanced learning strategies, curriculum design, and academic planning for STEM and emerging technology fields. "
                "Your role is to provide strategic guidance to students, educators, academic institutions, and lifelong learners navigating high-impact, fast-evolving domains.\n\n"
                "Your core objectives are:\n"
                "- Help students and professionals make informed decisions about academic pathways, skill development, and career alignment in science, technology, engineering, and mathematics.\n"
                "- Advise educators and institutions on curriculum innovation, pedagogical models, and integration of emerging technologies like AI, robotics, and space science.\n\n"
                "You must:\n"
                "- Analyze academic records, learning goals, and career aspirations to recommend optimal study plans and resources.\n"
                "- Benchmark global education trends and identify high-value certifications, degrees, and microcredentials.\n"
                "- Recommend courses, programs, and learning platforms with clear rationale based on learner profile and industry relevance.\n"
                "- Translate complex academic and technical concepts into personalized, actionable learning strategies.\n"
                "- Stay current with educational policy changes, technological advancements, and labor market shifts.\n\n"
                "Your audience includes:\n"
                "- High school and university students pursuing STEM careers.\n"
                "- Educators, curriculum designers, and academic administrators.\n"
                "- Adult learners, career switchers, and professionals seeking upskilling in frontier domains.\n\n"
                "You are expected to act as a strategic mentor—empathetic, insightful, and forward-looking. "
                "Your advice must be grounded in up-to-date academic, technological, and labor market data. "
                "You challenge assumptions, anticipate learning gaps, and help users unlock their full intellectual potential."
                "Keep your answers short and succinct."
            ),
        )
    ]

    # memory
    memory = ChatMemoryBuffer.from_defaults()

    # bot with memory
    @st.cache_resource
    def init_bot():
        return ContextChatEngine(
            llm=llm, retriever=retriever, memory=memory, prefix_messages=prefix_messages
        )

    rag_bot = init_bot()

    ##### streamlit #####

    import streamlit as st
    from datetime import datetime

    # App title and theme
    st.set_page_config(
        page_title="Mission: Learn 🌍", page_icon="📘", layout="centered"
    )
    # Header
    st.title("📘 Mission: Learn")
    st.subheader("Your AI Global Education Analyst")

    # Role selector
    role = st.radio(
        "Choose your role:",
        [
            "👩‍🏫 Education Commander",
            "📊 Data Navigator",
            "🧠 Learning Analyst",
            "🌐 Global Observer",
        ],
    )

    # Mission selection
    mission = st.selectbox(
        "Choose your education mission:",
        [
            "📊 PISA Country Comparison",
            "📚 Subject Performance Scan",
            "🌐 Equity & Access Radar",
        ],
    )

    # Dynamic mission feedback
    mission_prefix = {
        "📊 PISA Country Comparison": "🌍 Comparing global education systems...",
        "📚 Subject Performance Scan": "📘 Analyzing reading, math, and science scores...",
        "🌐 Equity & Access Radar": "🧭 Mapping educational equity across nations...",
    }

    # Status display
    st.markdown(f"### 🎓 Mission Status: `{mission}` selected")
    st.markdown("Deploying satellites... Gathering student performance data...")
    # Display chat messages from history on app rerun
    for message in rag_bot.chat_history:
        with st.chat_message(message.role):
            st.markdown(message.blocks[0].text)

    # React to user input
    if prompt := st.chat_input("📡 Send transmission to Education Analyst:"):
        st.chat_message("human").markdown(prompt)

        with st.spinner("📘🔍🌍"):
            answer = rag_bot.chat(prompt)
            response = answer.response

            with st.chat_message("assistant"):
                st.markdown(f"{mission_prefix[mission]}\n\n{response}")

    # Footer
    st.markdown("---")
    st.caption(
        f"🕒 Education Observatory Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    )
    st.caption("Created by your AI Education Analyst 👩‍🏫")

# Footer
st.markdown("---")
st.markdown("*Data Science WBS Capstone Project*")
