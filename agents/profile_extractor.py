"""Profile Extraction Agent - Full Implementation with Fallback"""
import dspy
import json
import re
from models.schemas import StudentProfileSchema
from config.settings import logger

class ProfileExtractSignature(dspy.Signature):
    """
    Role: Talent Intelligence Agent
    Mission: Extract structured data + infer 3+ hidden skills (KR2)
    
    CRITICAL: You MUST output ONLY valid JSON, no explanations, no markdown.
    
    Extract from the resume text:
    - full_name: Person's full name (REQUIRED)
    - student_id: Student ID if present
    - email: Email address
    - phone: Phone number
    - location: City/Province, Country in English (translate from Thai)
    - gpa: GPA as a number (e.g., 3.44)
    - hard_skills: List of technical skills (Python, React, etc.)
    - soft_skills: List of personality traits (Communication, Teamwork, etc.)
    - interests: Hobbies and personal interests
    - hidden_skills: Inferred competencies from projects/experience (minimum 3)
    
    Hidden Skill Inference Examples:
    - "พัฒนาระบบ Object Detection" → Computer Vision, Deep Learning, Model Deployment
    - "ทำงานฟรีแลนซ์ Frontend" → Client Communication, Time Management, Self-Motivation
    - "โครงงาน IOT" → Hardware Integration, Sensor Programming, Problem Solving
    - "ใช้ YOLOv5 + DeepStream" → Real-time Systems, Performance Optimization
    
    IMPORTANT RULES:
    1. Translate ALL Thai text to English
    2. Output ONLY the JSON object, nothing else
    3. Use double quotes for strings
    4. Ensure valid JSON syntax
    5. Infer at least 3-5 hidden_skills from projects and experience
    """
    document_text: str = dspy.InputField()
    profile_json: str = dspy.OutputField(desc="ONLY valid JSON, no markdown, no explanations")

class ProfileExtractor(dspy.Module):
    def __init__(self):
        super().__init__()
        self.predict = dspy.Predict(ProfileExtractSignature)
    
    def forward(self, text):
        logger.info(f"[PROFILE_EXTRACTOR] Processing {len(text)} chars of text")
        logger.info(f"[PROFILE_EXTRACTOR] Text preview: {text[:200]}...")
        
        try:
            # Limit context but keep enough for analysis
            result = self.predict(document_text=text[:6000])
            
            logger.info(f"[PROFILE_EXTRACTOR] Raw LM output: {result.profile_json[:500]}...")
            
            # Aggressive JSON cleaning for Ollama/Gemma output
            json_str = result.profile_json.strip()
            
            # Remove markdown code blocks
            if "```" in json_str:
                parts = json_str.split("```")
                for part in parts:
                    part = part.strip()
                    if part.startswith("json"):
                        json_str = part[4:].strip()
                        break
                    elif part.startswith("{") or part.startswith("["):
                        json_str = part
                        break
            
            # Remove any leading/trailing text that's not JSON
            start_idx = json_str.find("{")
            end_idx = json_str.rfind("}")
            if start_idx != -1 and end_idx != -1:
                json_str = json_str[start_idx:end_idx+1]
            
            logger.info(f"[PROFILE_EXTRACTOR] Cleaned JSON: {json_str[:300]}...")
            
            # Parse JSON
            profile_dict = json.loads(json_str)
            
            # Ensure required fields exist
            if "full_name" not in profile_dict or not profile_dict["full_name"]:
                logger.warning("[PROFILE_EXTRACTOR] Missing full_name, attempting manual extraction")
                if "ชื่อ-สกุล" in text:
                    name_line = [line for line in text.split("\n") if "ชื่อ-สกุล" in line]
                    if name_line:
                        profile_dict["full_name"] = name_line[0].split(":")[-1].strip()
            
            profile = StudentProfileSchema(**profile_dict)
            
            logger.info(f"[PROFILE_EXTRACTOR] ✅ Successfully extracted: {profile.full_name}")
            logger.info(f"[PROFILE_EXTRACTOR] Email: {profile.email}, Phone: {profile.phone}")
            logger.info(f"[PROFILE_EXTRACTOR] Hard skills: {len(profile.hard_skills)}")
            logger.info(f"[PROFILE_EXTRACTOR] 🎯 Hidden skills: {len(profile.hidden_skills)} - {profile.hidden_skills}")
            
            return profile
            
        except json.JSONDecodeError as e:
            logger.error(f"[PROFILE_EXTRACTOR] ❌ JSON parsing failed: {str(e)}")
            logger.error(f"[PROFILE_EXTRACTOR] Attempted to parse: {json_str[:500] if 'json_str' in locals() else result.profile_json[:500]}")
            return self._manual_extraction_fallback(text)
            
        except Exception as e:
            logger.error(f"[PROFILE_EXTRACTOR] ❌ Unexpected error: {str(e)}")
            import traceback
            logger.error(traceback.format_exc())
            return self._manual_extraction_fallback(text)
    
    def _manual_extraction_fallback(self, text):
        """Manual extraction when AI parsing fails"""
        logger.warning("[PROFILE_EXTRACTOR] 🔄 Using manual extraction fallback")
        
        profile_data = {
            "full_name": "Unknown Candidate",
            "email": None,
            "phone": None,
            "location": None,
            "gpa": None,
            "hard_skills": [],
            "soft_skills": [],
            "interests": [],
            "hidden_skills": []
        }
        
        # Extract name
        name_patterns = [
            r"ชื่อ-สกุล\s*[:：]\s*(.+)",
            r"^#\s*(.+?)$",
            r"Name\s*[:：]\s*(.+)",
        ]
        for pattern in name_patterns:
            match = re.search(pattern, text, re.MULTILINE | re.IGNORECASE)
            if match:
                profile_data["full_name"] = match.group(1).strip()
                break
        
        # Extract email
        email_match = re.search(r"[\w\.-]+@[\w\.-]+\.\w+", text)
        if email_match:
            profile_data["email"] = email_match.group(0)
        
        # Extract phone
        phone_match = re.search(r"0\d{2}[-\s]?\d{7}", text)
        if phone_match:
            profile_data["phone"] = phone_match.group(0)
        
        # Extract GPA
        gpa_match = re.search(r"GPA\s*[:：]\s*(\d+\.\d+)", text, re.IGNORECASE)
        if gpa_match:
            profile_data["gpa"] = float(gpa_match.group(1))
        
        # Extract skills
        tech_keywords = ["Python", "JavaScript", "Java", "C++", "C#", "PHP", "React", "Node.js", 
                        "HTML", "CSS", "SQL", "Arduino", "Git", "FastAPI", "Redis", "MySQL"]
        for keyword in tech_keywords:
            if keyword.lower() in text.lower():
                profile_data["hard_skills"].append(keyword)
        
        # Infer hidden skills
        hidden_skills_inferred = []
        if "Computer Vision" in text or "Object Detection" in text or "YOLO" in text:
            hidden_skills_inferred.extend(["Computer Vision", "Deep Learning", "Model Deployment"])
        if "IOT" in text or "Arduino" in text or "sensor" in text.lower():
            hidden_skills_inferred.extend(["Hardware Integration", "Embedded Systems"])
        if "ฟรีแลนซ์" in text or "Freelance" in text.lower():
            hidden_skills_inferred.extend(["Client Communication", "Self-Motivation"])
        if "โครงงาน" in text or "Project" in text:
            hidden_skills_inferred.append("Project Management")
        if "ทีม" in text or "team" in text.lower():
            hidden_skills_inferred.append("Teamwork")
        
        profile_data["hidden_skills"] = list(set(hidden_skills_inferred))[:5]
        
        logger.info(f"[PROFILE_EXTRACTOR] Manual extraction result: {profile_data['full_name']}")
        logger.info(f"[PROFILE_EXTRACTOR] Found {len(profile_data['hidden_skills'])} hidden skills")
        
        return StudentProfileSchema(**profile_data)
