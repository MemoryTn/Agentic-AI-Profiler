"""Main Agent Pipeline - Complete with Logging"""
import time
import dspy
import streamlit as st
from datetime import datetime
from tools.pdf_handler import extract_text_layer, pdf_to_images
from tools.vision_ocr import vision_ocr
from agents.tool_selector import ToolSelector
from agents.profile_extractor import ProfileExtractor
from config.settings import logger

def initialize_dspy(settings):
    """Thread-safe DSPy initialization"""
    try:
        logger.info(f"[INIT] Attempting to configure DSPy with model: {settings.text_model}")
        lm = dspy.LM(
            model=f"ollama/{settings.text_model}",
            api_base=settings.text_api_base,
            api_key=settings.api_key,
            temperature=settings.temperature,
            timeout=settings.timeout
        )
        dspy.configure(lm=lm)
        logger.info("[INIT] ✅ DSPy configured successfully")
    except RuntimeError as e:
        if "can only be changed by the thread" in str(e):
            logger.info("[INIT] ℹ️ DSPy already configured, using existing configuration")
        else:
            logger.error(f"[INIT] ❌ Unexpected RuntimeError: {str(e)}")
            raise
    except Exception as e:
        logger.error(f"[INIT] ❌ DSPy configuration failed: {str(e)}")
        raise

def run_pipeline(file_bytes, settings):
    """Main pipeline with comprehensive logging and UI updates"""
    logger.info("="*60)
    logger.info("[PIPELINE] 🚀 Starting agent pipeline")
    logger.info("="*60)
    
    # Initialize DSPy
    initialize_dspy(settings)
    
    # Load Document
    logger.info("[PIPELINE] 📄 Loading PDF document")
    raw_text, doc = extract_text_layer(file_bytes)
    file_size_kb = len(file_bytes) / 1024
    logger.info(f"[PIPELINE] Document loaded: {len(doc)} pages, {file_size_kb:.1f} KB")
    
    text_sample = raw_text[:500] if raw_text else "[EMPTY]"
    
    # Create log container
    log_container = st.empty()
    logs = []
    
    def add_log(level, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_class = f"log-{level}"
        logs.append(f'<span class="{log_class}">[{timestamp}] {message}</span>')
        log_html = "<br>".join(logs[-20:])
        log_container.markdown(f'<div class="log-box">{log_html}</div>', unsafe_allow_html=True)
    
    # PHASE 1: Tool Selection
    with st.status("🧠 **Agent Reasoning Log**", expanded=True) as status:
        st.write("📊 **Phase 1: Strategic Analysis**")
        add_log("info", f"📊 Document: {len(doc)} pages, {file_size_kb:.1f} KB")
        add_log("info", f"📝 Text sample: {len(text_sample)} chars")
        
        st.write("\n🤖 **Activating Tool Selector Agent...**")
        add_log("info", "🤖 Initializing Tool Selector...")
        
        tool_selector = ToolSelector()
        decision = tool_selector(
            text_sample=text_sample,
            pages=len(doc),
            size_kb=file_size_kb
        )
        
        add_log("success", f"✅ Decision: {decision.selected_tool.upper()}")
        add_log("info", f"📝 Reasoning: {decision.reasoning[:100]}...")
        
        # Display Reasoning
        st.markdown(f"""
        <div class="reasoning-box">
        <b>🎯 Decision:</b> <code style="background:#2c3e50;color:#fff;padding:3px 8px;border-radius:3px;">{decision.selected_tool.upper()}</code><br>
        <b>📝 Reasoning:</b> {decision.reasoning}<br>
        <b>⏱️ Est. Time:</b> <b>{decision.estimated_time:.2f}s</b><br>
        <b>🎲 Confidence:</b> <b>{decision.confidence:.0%}</b>
        </div>
        """, unsafe_allow_html=True)
        
        # PHASE 2: Execution
        st.write(f"\n🔧 **Phase 2: Executing '{decision.selected_tool}' Strategy**")
        add_log("info", f"🔧 Executing {decision.selected_tool} strategy...")
        
        extraction_start = time.time()
        final_text = ""
        tool_used = ""
        
        if decision.selected_tool == "speed":
            st.success("⚡ Using **The Speed** (Text Layer Extraction)")
            add_log("success", "⚡ Speed mode activated")
            final_text = raw_text
            tool_used = "⚡ The Speed"
            add_log("success", f"✅ Extracted {len(final_text)} chars in text mode")
            
        elif decision.selected_tool == "vision":
            st.warning("👁️ Using **The Vision** (Typhoon OCR)")
            add_log("warning", "👁️ Vision mode activated")
            tool_used = "👁️ The Vision"
            extracted_pages = []
            progress_bar = st.progress(0)
            
            images = pdf_to_images(doc, settings.ocr_dpi)
            for i, img_bytes in enumerate(images):
                st.write(f"🔍 Scanning Page {i+1}/{len(doc)}...")
                add_log("info", f"🔍 OCR page {i+1}/{len(doc)}")
                
                page_text = vision_ocr(img_bytes, settings.vision_api_base, settings.vision_model)
                
                if len(page_text) > 50:
                    st.success(f"✅ Page {i+1}: {len(page_text)} chars extracted")
                else:
                    st.warning(f"⚠️ Page {i+1}: Only {len(page_text)} chars (suspicious)")
                
                extracted_pages.append(f"--- Page {i+1} ---\n{page_text}")
                progress_bar.progress((i + 1) / len(doc))
                
                add_log("success" if len(page_text) > 50 else "warning", 
                       f"{'✅' if len(page_text) > 50 else '⚠️'} Page {i+1}: {len(page_text)} chars")
            
            final_text = "\n".join(extracted_pages)
            add_log("success", f"✅ OCR complete: {len(final_text)} chars total")
            
        else:  # hybrid
            st.info("🔀 Using **Hybrid Strategy** (Text + Vision)")
            add_log("info", "🔀 Hybrid mode activated")
            tool_used = "🔀 Hybrid"
            
            final_text = raw_text
            if len(doc) > 0:
                st.write("🔍 Verifying with OCR on page 1...")
                add_log("info", "🔍 OCR verification on page 1")
                
                images = pdf_to_images(doc, settings.ocr_dpi)
                ocr_verify = vision_ocr(images[0], settings.vision_api_base, settings.vision_model)
                final_text = f"{final_text}\n\n[OCR Verification]\n{ocr_verify}"
                
                add_log("success", "✅ Hybrid extraction complete")
        
        extraction_time = time.time() - extraction_start
        add_log("success", f"⏱️ Extraction time: {extraction_time:.2f}s")
        status.update(label="✅ Extraction Complete", state="complete", expanded=False)
    
    # PHASE 3: Intelligence Extraction
    st.info("🏗️ **Phase 3: Structuring Intelligence + Hidden Skill Discovery**")
    add_log("info", "🏗️ Starting profile extraction...")
    
    structure_start = time.time()
    extractor = ProfileExtractor()
    profile_data = extractor(final_text)
    structure_time = time.time() - structure_start
    
    add_log("success", f"✅ Profile extracted: {profile_data.full_name}")
    add_log("info", f"🎯 Hidden skills: {len(profile_data.hidden_skills)}")
    add_log("success", f"⏱️ Structure time: {structure_time:.2f}s")
    
    total_time = extraction_time + structure_time
    
    # KPI Evaluation
    kpi1_pass = total_time < settings.kr1_target
    kpi2_pass = len(profile_data.hidden_skills) >= settings.kr2_target
    
    add_log("success" if kpi1_pass else "error", 
            f"KR1: {total_time:.2f}s {'✅ PASS' if kpi1_pass else '❌ FAIL'}")
    add_log("success" if kpi2_pass else "warning", 
            f"KR2: {len(profile_data.hidden_skills)} skills {'✅ PASS' if kpi2_pass else '⚠️ PARTIAL'}")
    
    logger.info("="*60)
    logger.info(f"[PIPELINE] ✅ Pipeline complete in {total_time:.2f}s")
    logger.info("="*60)
    
    return {
        "profile": profile_data,
        "tool_used": tool_used,
        "decision": decision,
        "extracted_text": final_text,
        "timing": {
            "extraction": extraction_time,
            "structure": structure_time,
            "total": total_time
        },
        "kpis": {
            "kr1_pass": kpi1_pass,
            "kr2_pass": kpi2_pass,
            "kr2_count": len(profile_data.hidden_skills)
        }
    }
