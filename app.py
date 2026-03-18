import streamlit as st
import json
from engine import final_lethal_hunt, extract_entities  # <--- FIXED IMPORTS
from memory import IlluminusMemory

# 1. PAGE CONFIG
st.set_page_config(page_title="🛡️ ILLUMINUS", layout="wide", page_icon="🛡️")

# CUSTOM CSS FOR THE 'WAR ROOM' FEEL
# CORRECTED CSS INJECTION
st.markdown("""
    <style>
    .stApp { background-color: #0e1117; color: #ffffff; }
    .stMarkdown { font-family: 'Courier New', Courier, monospace; }
    </style>
    """, unsafe_allow_html=True) # <--- THIS IS THE KEY

st.title("🛡️ PROJECT ILLUMINUS: CHRONOS-GRAPH")
st.caption("Forensic Narrative Intelligence & Relational Mapping")

# 2. SIDEBAR STATUS
with st.sidebar:
    st.header("📡 SYSTEM STATUS")
    st.status("Neo4j Database: CONNECTED", state="complete")
    st.divider()
    st.header("🧠 KNOWLEDGE CAPTURE")
    entity_placeholder = st.empty()

# 3. THE COMMAND INPUT
target = st.text_input("ENTER INTELLIGENCE TARGET:", placeholder="e.g., Hidden subsidiaries of offshore entity X")

if st.button("EXECUTE AUDIT", type="primary"):
    if target:
        # 1. DEFINE THE SPACE
        col1, col2 = st.columns([2, 1])
        
        with st.spinner("🕵️ PENETRATING WEB..."):
            report = final_lethal_hunt(target)
            
            # 2. FILL THE LEFT FLANK
            with col1:
                st.subheader("📄 STRATEGIC BRIEFING")
                if "ERROR" in report:
                    st.error(report)
                else:
                    st.markdown(report)
            
            # 3. HARVEST DATA
            entities = extract_entities(report)
            
            # DEBUG LOGGING (Check your sidebar!)
            st.sidebar.write(f"DEBUG: Nodes Found = {len(entities)}")

            # 4. FILL THE RIGHT FLANK
            with col2:
                st.subheader("🕸️ RELATIONAL MAPPING")
                if entities:
                    memory = IlluminusMemory()
                    st.success(f"EXTRACTED {len(entities)} NODES")
                    
                    for item in entities:
                        sub = item.get('subject', 'Unknown')
                        rel = item.get('relation', 'LINK')
                        obj = item.get('object', 'Unknown')
                        
                        # Save to Database
                        memory.add_relation(sub, rel, obj)
                        
                        # Show in UI
                        st.write(f"🔗 **{sub}** → {rel} → **{obj}**")
                    
                    memory.close()
                else:
                    st.warning("GEMINI RETURNED NO DATA. Check terminal for errors.")
    else:
        st.error("PLEASE ENTER A TARGET.")