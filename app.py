"""The Profiler - Complete Streamlit App"""
import streamlit as st
import json
from config.settings import Settings
from pipeline.agent_pipeline import run_pipeline
from ui.styles import CSS

# Page Config
st.set_page_config(page_title="The Profiler | AI Talent Scouter", page_icon="🕵️", layout="wide")
st.markdown(CSS, unsafe_allow_html=True)

# Header
st.title("🕵️ The Profiler")
st.caption("AI Talent Scouter | Powered by Reasoning Agents")

st.markdown("""
<div class="agent-box">
<b>🎯 Mission:</b> "I ensure you are recognized for your potential, not just your history."<br>
<b>📊 KR1:</b> Parse resumes in <2s | <b>🔍 KR2:</b> Discover 3+ hidden skills
</div>
""", unsafe_allow_html=True)

# Sidebar Configuration
st.sidebar.title("⚙️ Neural Config")
st.sidebar.markdown("---")
vision_api = st.sidebar.text_input("Vision API URL (Ollama)", "https://uneuphonious-inductionless-arvilla.ngrok-free.dev")
text_api = st.sidebar.text_input("Text API URL (Ollama)", "https://uneuphonious-inductionless-arvilla.ngrok-free.dev")
api_key = st.sidebar.text_input("API Key (if needed)", "", type="password")
vision_model = st.sidebar.text_input("Vision Model", "scb10x/typhoon-ocr1.5-3b")
text_model = st.sidebar.text_input("Text Model", "gemma3:12b")

# Display KPIs in Sidebar
st.sidebar.markdown("### 🎯 Mission KPIs")
st.sidebar.success("**KR1:** Parse < 2s")
st.sidebar.info("**KR2:** Discover 3+ Hidden Skills")
st.sidebar.markdown("---")  
st.sidebar.markdown("### 🏛️ The 3 Pillars")
st.sidebar.info("⚡ **The Speed:** Direct Text Layer")
st.sidebar.warning("👁️ **The Vision:** Typhoon OCR")
st.sidebar.success("🏗️ **The Structure:** DSPy Intelligence")

# Create settings
settings = Settings(vision_api, text_api, api_key, vision_model, text_model)

# File Upload
uploaded_file = st.file_uploader("📁 Drop a Resume (PDF)", type=["pdf"])

if uploaded_file is not None:
    if st.button("🚀 Start Profiling", type="primary", use_container_width=True):
        try:
            result = run_pipeline(uploaded_file.read(), settings)
            
            profile = result["profile"]
            timing = result["timing"]
            kpis = result["kpis"]
            decision = result["decision"]
            
            # KPI Dashboard
            st.divider()
            st.subheader("📊 Mission Status Report")
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                kpi_class = "kpi-success" if kpis["kr1_pass"] else "kpi-critical"
                status_icon = "✅" if kpis["kr1_pass"] else "❌"
                st.markdown(f"""
                <div class="kpi-card {kpi_class}">
                    <b>⚡ KR1: Speed</b><br>
                    <h2>{timing['total']:.2f}s</h2>
                    {status_icon} Target: &lt;2s
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                kpi_class = "kpi-success" if kpis["kr2_pass"] else "kpi-warning"
                status_icon = "✅" if kpis["kr2_pass"] else "⚠️"
                st.markdown(f"""
                <div class="kpi-card {kpi_class}">
                    <b>🔍 KR2: Discovery</b><br>
                    <h2>{kpis['kr2_count']}</h2>
                    {status_icon} Target: 3+
                </div>
                """, unsafe_allow_html=True)
            
            with col3:
                st.markdown(f"""
                <div class="kpi-card kpi-info">
                    <b>🛠️ Tool Used</b><br>
                    <h4>{result['tool_used']}</h4>
                    Confidence: {decision.confidence:.0%}
                </div>
                """, unsafe_allow_html=True)
            
            with col4:
                st.markdown(f"""
                <div class="kpi-card kpi-info">
                    <b>👤 Candidate</b><br>
                    <h4>{profile.full_name}</h4>
                    GPA: {profile.gpa or 'N/A'}
                </div>
                """, unsafe_allow_html=True)
            
            # Detailed Tabs
            st.divider()
            tab1, tab2, tab3, tab4, tab5 = st.tabs([
                "👤 Profile Card",
                "🔍 Hidden Skills (KR2)",
                "📄 Extracted Text",
                "💡 Agent Reasoning",
                "💾 Raw JSON"
            ])
            
            with tab1:
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("### 📍 Contact Information")
                    st.write(f"**✉️ Email:** {profile.email or 'N/A'}")
                    st.write(f"**📱 Phone:** {profile.phone or 'N/A'}")
                    st.write(f"**📍 Location:** {profile.location or 'N/A'}")
                    
                    st.markdown("### 🔥 Hard Skills")
                    if profile.hard_skills:
                        for skill in profile.hard_skills:
                            st.markdown(f'<span class="skill-tag">{skill}</span>', unsafe_allow_html=True)
                    else:
                        st.info("No hard skills detected")
                
                with col2:
                    st.markdown("### 🎓 Academic Profile")
                    st.write(f"**🆔 Student ID:** {profile.student_id or 'N/A'}")
                    st.write(f"**📊 GPA:** {profile.gpa if profile.gpa else 'N/A'}")
                    
                    st.markdown("### 🌱 Soft Skills")
                    if profile.soft_skills:
                        for skill in profile.soft_skills:
                            st.markdown(f'<span class="skill-tag">{skill}</span>', unsafe_allow_html=True)
                    else:
                        st.info("No soft skills detected")
                
                st.markdown("### ❤️ Interests & Hobbies")
                if profile.interests:
                    for interest in profile.interests:
                        st.markdown(f'<span class="skill-tag">{interest}</span>', unsafe_allow_html=True)
                else:
                    st.info("No interests detected")
            
            with tab2:
                st.markdown("### 🎯 Discovered Latent Competencies")
                
                if profile.hidden_skills:
                    for i, skill in enumerate(profile.hidden_skills, 1):
                        st.markdown(f'<div style="margin:8px 0;"><b>{i}.</b> <span class="hidden-skill-tag">{skill}</span></div>', 
                                  unsafe_allow_html=True)
                    
                    st.markdown("---")
                    if len(profile.hidden_skills) >= 3:
                        st.success(f"✅ **KR2 Achieved:** {len(profile.hidden_skills)} hidden skills discovered!")
                    else:
                        st.warning(f"⚠️ **KR2 Partial:** Only {len(profile.hidden_skills)} found (target: 3+)")
                else:
                    st.error("❌ No hidden skills discovered")
                    st.info("💡 Try uploading a more detailed resume with project descriptions and achievements.")
            
            with tab3:
                st.markdown("### 📄 Raw Extracted Text")
                st.markdown(f"**Total Characters:** {len(result.get('extracted_text', ''))} chars")
                
                if len(result.get('extracted_text', '')) < 100:
                    st.error("⚠️ **WARNING:** Very little text was extracted.")
                
                with st.expander("📝 View Full Extracted Text", expanded=True):
                    st.text_area(
                        "Extracted Content",
                        value=result.get('extracted_text', '[No text extracted]'),
                        height=400,
                        disabled=True
                    )
            
            with tab4:
                st.markdown("### 🧠 Agent Decision Process")
                
                decision_data = {
                    "selected_strategy": decision.selected_tool,
                    "reasoning": decision.reasoning,
                    "confidence": f"{decision.confidence:.0%}",
                    "estimated_time": f"{decision.estimated_time:.2f}s",
                    "actual_time": f"{timing['total']:.2f}s",
                    "performance": {
                        "kr1_status": "✅ PASS" if kpis['kr1_pass'] else "❌ FAIL",
                        "kr2_status": "✅ PASS" if kpis['kr2_pass'] else "⚠️ PARTIAL",
                        "extraction_time": f"{timing['extraction']:.2f}s",
                        "structuring_time": f"{timing['structure']:.2f}s"
                    }
                }
                
                st.json(decision_data)
            
            with tab5:
                st.markdown("### 📄 Complete Profile Data")
                st.json(profile.model_dump())
                
                json_str = json.dumps(profile.model_dump(), indent=2, ensure_ascii=False)
                st.download_button(
                    label="📥 Download JSON",
                    data=json_str,
                    file_name=f"profile_{profile.full_name.replace(' ', '_')}.json",
                    mime="application/json"
                )
                
        except Exception as e:
            st.error(f"❌ Mission Failed: {str(e)}")
            
            with st.expander("🔍 Debug Information"):
                import traceback
                st.code(traceback.format_exc())

else:
    st.info("👋 Upload a resume to begin talent analysis...")
    
    with st.expander("🧠 How the Agent Reasons"):
        st.markdown("""
        ### Decision Logic (DSPy-Driven)
        
        The agent analyzes **3 critical factors**:
        
        1. **📝 Text Layer Quality**
           - Character count and encoding
           - Language detection (Thai/English)
           
        2. **📄 Document Complexity**
           - Number of pages
           - File size and structure
           
        3. **⏱️ KPI Constraints**
           - Must complete within 2 seconds (KR1)
        
        ### Strategy Selection Matrix:
        
        | Condition | Strategy | Reasoning |
        |-----------|----------|-----------|
        | Text layer > 100 chars + confidence > 70% | ⚡ **Speed** | Fast, reliable text extraction |
        | Text layer < 50 chars OR scanned image | 👁️ **Vision** | OCR required for image-based PDFs |
        | Mixed layouts OR uncertain quality | 🔀 **Hybrid** | Best of both worlds |
        
        ### Hidden Skills Discovery (KR2):
        
        The agent infers competencies from:
        - **Action Verbs:** "led" → Leadership
        - **Context Analysis:** "built REST API" → System Design
        - **Project Outcomes:** "improved efficiency" → Process Optimization
        
        **Target:** Minimum **3 hidden skills** per profile
        """)
