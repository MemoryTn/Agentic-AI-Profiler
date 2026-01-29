"""Tool Selection Agent - Strategic Decision Making"""
import dspy
import json
from models.schemas import ToolDecision
from config.settings import logger

class ToolSelectionSignature(dspy.Signature):
    """
    Role: Strategic Decision Agent
    Mission: Choose optimal extraction strategy to meet KR1 (<2s parsing)
    
    Context:
    - Text Layer Quality: character count, language detection
    - Document Complexity: pages, layout hints
    - KPI Constraint: Must complete within 2 seconds
    
    Decision Rules:
    - IF text_layer > 100 chars AND confidence > 0.7 → speed
    - IF text_layer < 50 chars OR scanned_image_detected → vision
    - IF mixed_layout OR quality_uncertain → hybrid
    
    Output VALID JSON with fields: selected_tool, reasoning, estimated_time, confidence
    """
    text_layer_sample: str = dspy.InputField(desc="First 500 chars of text layer")
    page_count: int = dspy.InputField()
    file_size_kb: float = dspy.InputField()
    
    decision_json: str = dspy.OutputField(desc="JSON: {selected_tool, reasoning, estimated_time, confidence}")

class ToolSelector(dspy.Module):
    def __init__(self):
        super().__init__()
        self.predict = dspy.Predict(ToolSelectionSignature)
    
    def forward(self, text_sample, pages, size_kb):
        logger.info(f"[TOOL_SELECTOR] Analyzing document: {pages} pages, {size_kb:.1f} KB")
        
        try:
            result = self.predict(
                text_layer_sample=text_sample[:500],
                page_count=pages,
                file_size_kb=size_kb
            )
            
            # Parse JSON
            decision_dict = json.loads(result.decision_json)
            decision = ToolDecision(**decision_dict)
            logger.info(f"[TOOL_SELECTOR] ✅ Selected: {decision.selected_tool} (confidence: {decision.confidence:.0%})")
            return decision
            
        except Exception as e:
            logger.warning(f"[TOOL_SELECTOR] ⚠️ Parsing failed, using fallback: {str(e)}")
            # Intelligent fallback
            decision = ToolDecision(
                selected_tool="speed" if len(text_sample) > 100 else "vision",
                reasoning=f"Automatic fallback: text_length={len(text_sample)} chars",
                estimated_time=1.0 if len(text_sample) > 100 else 2.5,
                confidence=0.6
            )
            logger.info(f"[TOOL_SELECTOR] 🔄 Fallback decision: {decision.selected_tool}")
            return decision
