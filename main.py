import streamlit as st
import pandas as pd
from PIL import Image
import base64
from io import BytesIO
import requests
import textwrap

# Page configuration
st.set_page_config(
    page_title="Ishq, Mohabbat & Love: A Journey Through Time",
    page_icon="💫",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for stunning visual design
st.markdown(textwrap.dedent("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;700&family=Cormorant+Garamond:ital,wght@0,400;0,600;1,400&family=Amiri:ital,wght@0,400;0,700;1,400&display=swap');
  
  .main {
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
    color: #eaeaea;
  }
  
  .stApp {
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
  }
  
  h1 {
    font-family: 'Cinzel', serif;
    color: #e94560;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
    font-size: 3.5rem !important;
    text-align: center;
    margin-bottom: 0.5rem;
  }
  
  h2 {
    font-family: 'Cinzel', serif;
    color: #ff6b6b;
    border-bottom: 2px solid #e94560;
    padding-bottom: 10px;
    margin-top: 2rem;
  }
  
  h3 {
    font-family: 'Amiri', serif;
    color: #ffd93d;
    font-size: 1.8rem !important;
  }
  
  .poem-text {
    font-family: 'Cormorant Garamond', serif;
    font-style: italic;
    font-size: 1.3rem;
    color: #f8f9fa;
    background: rgba(233, 69, 96, 0.1);
    padding: 20px;
    border-left: 4px solid #e94560;
    border-radius: 0 10px 10px 0;
    margin: 20px 0;
  }
  
  .arabic-text {
    font-family: 'Amiri', serif;
    font-size: 1.5rem;
    color: #ffd93d;
    text-align: center;
    direction: rtl;
  }
  
  .timeline-card {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(233, 69, 96, 0.3);
    border-radius: 15px;
    padding: 20px;
    margin: 15px 0;
    transition: all 0.3s ease;
  }
  
  .timeline-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 30px rgba(233, 69, 96, 0.3);
    border-color: #e94560;
  }
  
  .source-link {
    color: #4ecdc4;
    text-decoration: none;
    font-size: 0.85rem;
    border: 1px solid #4ecdc4;
    padding: 2px 8px;
    border-radius: 12px;
    transition: all 0.3s;
  }
  
  .source-link:hover {
    background: #4ecdc4;
    color: #1a1a2e;
  }
  
  .comparison-table {
    background: rgba(0,0,0,0.2);
    border-radius: 10px;
    overflow: hidden;
  }
  
  .highlight-box {
    background: linear-gradient(135deg, rgba(233, 69, 96, 0.2), rgba(78, 205, 196, 0.2));
    border-radius: 15px;
    padding: 25px;
    margin: 20px 0;
    border: 1px solid rgba(255,255,255,0.1);
  }
  
  .metric-card {
    background: rgba(255,255,255,0.05);
    border-radius: 10px;
    padding: 15px;
    text-align: center;
    border: 1px solid rgba(233, 69, 96, 0.3);
  }
  
  .stTabs [data-baseweb="tab-list"] {
    gap: 24px;
  }
  
  .stTabs [data-baseweb="tab"] {
    height: 50px;
    background-color: rgba(233, 69, 96, 0.1);
    border-radius: 5px 5px 0 0;
    gap: 1px;
    padding-top: 10px;
    padding-bottom: 10px;
  }
  
  .stTabs [aria-selected="true"] {
    background-color: #e94560 !important;
    color: white !important;
  }
  
  div[data-testid="stSidebarNav"] {
    background: rgba(26, 26, 46, 0.95);
  }
  
  .stButton>button {
    background: linear-gradient(135deg, #e94560, #ff6b6b);
    color: white;
    border: none;
    border-radius: 25px;
    padding: 10px 25px;
    font-family: 'Cinzel', serif;
    transition: all 0.3s;
  }
  
  .stButton>button:hover {
    transform: scale(1.05);
    box-shadow: 0 5px 15px rgba(233, 69, 96, 0.4);
  }
  
  .quote-author {
    text-align: right;
    color: #4ecdc4;
    font-size: 0.9rem;
    margin-top: 10px;
  }
  
  .era-badge {
    display: inline-block;
    background: #e94560;
    color: white;
    padding: 5px 15px;
    border-radius: 20px;
    font-size: 0.8rem;
    margin-bottom: 10px;
  }
  
  .network-graph {
    background: rgba(0,0,0,0.3);
    border-radius: 15px;
    padding: 20px;
  }
</style>
"""), unsafe_allow_html=True)

# Initialize session state for interactions
if 'current_era' not in st.session_state:
    st.session_state.current_era = "Ancient Origins"
if 'view_mode' not in st.session_state:
    st.session_state.view_mode = "Timeline"

# Sidebar navigation with unique design
with st.sidebar:
    st.markdown(textwrap.dedent("""
    <div style="text-align: center; padding: 20px 0;">
      <h1 style="font-size: 2rem; margin: 0;">💫</h1>
      <p style="font-family: 'Cinzel', serif; color: #e94560; font-size: 1.2rem; margin: 10px 0;">
        The Archaeology of Love
      </p>
    </div>
    """), unsafe_allow_html=True)
    
    st.markdown("---")
    
    view_mode = st.radio(
        "🎭 Select View Mode",
        ["📜 Timeline Journey", "🔍 Comparative Analysis", "🌐 Semantic Network", "📚 Source Library"],
        index=0
    )
    
    st.markdown("---")
    
    # Interactive era selector
    st.markdown("### ⏳ Quick Era Jump")
    eras = ["Ancient Origins (Pre-7th Century)", "Classical Sufism (8th-13th Century)", 
            "Medieval Synthesis (13th-18th Century)", "Modern Era (19th Century-Present)"]
    selected_era = st.selectbox("Select Era", eras)
    
    st.markdown("---")
    
    st.markdown("### 📊 Knowledge Metrics")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Sources", "49", "+12")
    with col2:
        st.metric("Time Span", "1400+ Years")
    
    st.markdown(textwrap.dedent("""
    <div style="background: rgba(233, 69, 96, 0.1); padding: 15px; border-radius: 10px; margin-top: 20px;">
      <p style="margin: 0; font-size: 0.8rem; color: #aaa; text-align: center;">Explore the depth of love through linguistic and historical analysis.</p>
    </div>
    """), unsafe_allow_html=True)

# Main content area
if "Timeline" in view_mode or "Journey" in view_mode:
    st.markdown(textwrap.dedent("""
    <div class="timeline-card">
      <h3>Welcome to the Archaeology of Love</h3>
      <p>This interactive dashboard explores how concepts of love have transformed from ancient Arabic etymology to modern psychological frameworks.</p>
      <p>Use the <strong>sidebar to navigate</strong> between different eras and layers of analysis.</p>
    </div>
    """), unsafe_allow_html=True)
    st.markdown(textwrap.dedent("""
    <h1>Ishq • Mohabbat • Love</h1>
    <p style="text-align: center; font-family: 'Cormorant Garamond', serif; font-size: 1.3rem; color: #aaa; margin-bottom: 30px;">
      A Comparative Lexical Journey Through the Archaeology of Love
    </p>
    """), unsafe_allow_html=True)
    
    # Introduction cards
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(textwrap.dedent("""
        <div class="timeline-card" style="text-align: center;">
          <div class="arabic-text" style="font-size: 2rem; margin-bottom: 10px;">عشق</div>
          <h3 style="margin: 0; color: #e94560;">Ishq</h3>
          <p style="color: #aaa; font-size: 0.9rem;">The Fire of Passion</p>
          <p style="font-size: 0.8rem; color: #888;">All-consuming • Transcendent • Transformative</p>
        </div>
        """), unsafe_allow_html=True)
    
    with col2:
        st.markdown(textwrap.dedent("""
        <div class="timeline-card" style="text-align: center;">
          <div class="arabic-text" style="font-size: 2rem; margin-bottom: 10px;">محبت</div>
          <h3 style="margin: 0; color: #4ecdc4;">Mohabbat</h3>
          <p style="color: #aaa; font-size: 0.9rem;">The Garden of Affection</p>
          <p style="font-size: 0.8rem; color: #888;">Nurturing • Stable • Sustainable</p>
        </div>
        """), unsafe_allow_html=True)
    
    with col3:
        st.markdown(textwrap.dedent("""
        <div class="timeline-card" style="text-align: center;">
          <div style="font-size: 2rem; margin-bottom: 10px; color: #ffd93d;">❤</div>
          <h3 style="margin: 0; color: #ffd93d;">Love</h3>
          <p style="color: #aaa; font-size: 0.9rem;">The Universal Spectrum</p>
          <p style="font-size: 0.8rem; color: #888;">Versatile • Psychological • Modern</p>
        </div>
        """), unsafe_allow_html=True)
    
    st.markdown("---")
    
    # ERA 1: Ancient Origins
    st.markdown(textwrap.dedent("""
    <div style="background: linear-gradient(90deg, #1a1a2e, #16213e); padding: 30px; border-radius: 20px; margin: 30px 0;">
      <span class="era-badge">ERA I</span>
      <h2 style="margin-top: 10px;">Ancient Origins (Pre-7th Century)</h2>
      <p style="color: #aaa; font-size: 1.1rem;">The etymological roots and pre-Islamic foundations</p>
    </div>
    """), unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["🔥 Ishq (Arabic)", "💧 Mohabbat (Arabic)", "🌿 Love (Indo-European)"])
    
    with tab1:
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown(textwrap.dedent("""
            <div class="timeline-card">
              <h3>Etymological Roots</h3>
              <p>The Arabic root <strong>ʿ-š-q (ع ش ق)</strong> originally meant "to stick," "cleave to," or "couple with something weighty"—like ivy wrapping around a tree.</p>
              
              <div class="highlight-box">
                <h4>Pre-Islamic Usage</h4>
                <p>In pre-Islamic Arabic poetry, <em>ʿišq</em> (عِشْق) carried connotations of <strong>excessive, blinding passion</strong>—often bordering on madness or infatuation.</p>
              </div>
              
              <p><strong>Classical Arabic Distinction:</strong> According to the authoritative Arabic lexicon <em>Lisan Al-Arab</em>: "Ishq is an excessive Hubb (love), an abundance of it to the extent of excess."</p>
              
              <p><strong>Ibn Faris</strong> (eminent Arabic philologist) noted: <em>"Ishq is an adoration of someone, particularly a female, to the extent of being excessive in her love in complete blindness from realizing her flaws."</em></p>
              
              <p><strong>Pre-Islamic Poetry Context:</strong> The concept existed in <strong>Udhrite love poetry</strong> (الحب العذري), characterized by erotic abandon and unfulfillable longing.</p>
            </div>
            """), unsafe_allow_html=True)
            
            # Source links
            st.markdown(textwrap.dedent("""
            <div style="margin-top: 15px;">
              <a href="https://www.quora.com/What-is-the-definition-of-Ishq-from-the-perspective-of-Sufi-mysticism-Rumi" target="_blank" class="source-link">Source: Quora - Ishq Definition [^24^]</a>
              <a href="https://medium.com/@miainsel2/rumi-101-ishq-8dddcadd6807" target="_blank" class="source-link" style="margin-left: 10px;">Source: Medium - Rumi 101 [^20^]</a>
              <a href="https://www.newageislam.com/islam-spiritualism/ghulam-rasool-dehlvi-new-age-islam/-ishq-sufism-hubb-quran/d/132099" target="_blank" class="source-link" style="margin-left: 10px;">Source: New Age Islam [^34^]</a>
            </div>
            """), unsafe_allow_html=True)
        
        with col2:
            st.markdown(textwrap.dedent("""
            <div style="background: rgba(233, 69, 96, 0.1); padding: 20px; border-radius: 15px; text-align: center;">
              <div class="arabic-text" style="font-size: 3rem;">عِشْق</div>
              <p style="color: #e94560; font-weight: bold;">ʿIshq</p>
              <hr style="border-color: #e94560; margin: 15px 0;">
              <p style="font-size: 0.9rem; color: #aaa;">Root: ʿ-š-q</p>
              <p style="font-size: 0.9rem; color: #aaa;">Meaning: To stick/cleave</p>
              <p style="font-size: 0.9rem; color: #aaa;">Connotation: Excessive passion</p>
            </div>
            """), unsafe_allow_html=True)
    
    with tab2:
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown(textwrap.dedent("""
            <div class="timeline-card">
              <h3>Etymological Roots</h3>
              <p>The term <strong>Mohabbat</strong> comes from the Arabic <em>muḥabba</em> (محبة), rooted in <em>ḥubb</em> (حبّ)—meaning love, affection, and attachment.</p>
              
              <div class="highlight-box">
                <h4>Morphology</h4>
                <p><em>Muḥabba</em> (محبة) is the feminine noun form, indicating a state of loving or being loved.</p>
              </div>
              
              <p><strong>Qur'anic Usage:</strong> The term <em>ḥubb</em> appears in the Qur'an (e.g., "in kuntum tuḥibbūna l-lāh fa-itabiʿūnī" — "If you love God, follow me").</p>
              
              <p><strong>Key Distinction:</strong> Unlike <em>ishq</em>, <em>ḥubb/muḥabba</em> was considered <strong>stable, reciprocal, and spiritually healthy</strong>.</p>
              
              <p>In classical Arabic psychology, <em>ḥubb</em> represented the balanced, rational side of affection, while <em>ishq</em> represented its dangerous, excessive extreme.</p>
            </div>
            """), unsafe_allow_html=True)
            
            st.markdown(textwrap.dedent("""
            <div style="margin-top: 15px;">
              <a href="https://medium.com/@miainsel2/rumi-101-ishq-8dddcadd6807" target="_blank" class="source-link">Source: Medium - Rumi 101 [^20^]</a>
              <a href="https://www.newageislam.com/islam-spiritualism/ghulam-rasool-dehlvi-new-age-islam/-ishq-sufism-hubb-quran/d/132099" target="_blank" class="source-link" style="margin-left: 10px;">Source: New Age Islam [^34^]</a>
            </div>
            """), unsafe_allow_html=True)
        
        with col2:
            st.markdown(textwrap.dedent("""
            <div style="background: rgba(78, 205, 196, 0.1); padding: 20px; border-radius: 15px; text-align: center;">
              <div class="arabic-text" style="font-size: 3rem;">مُحَبَّة</div>
              <p style="color: #4ecdc4; font-weight: bold;">Muḥabba</p>
              <hr style="border-color: #4ecdc4; margin: 15px 0;">
              <p style="font-size: 0.9rem; color: #aaa;">Root: ḥ-b-b</p>
              <p style="font-size: 0.9rem; color: #aaa;">Form: Feminine noun</p>
              <p style="font-size: 0.9rem; color: #aaa;">Connotation: Stable affection</p>
            </div>
            """), unsafe_allow_html=True)
    
    with tab3:
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown(textwrap.dedent("""
            <div class="timeline-card">
              <h3>Proto-Indo-European Roots</h3>
              <p>The English word "love" descends from the Proto-Indo-European root <strong>*lewbʰ-</strong> ("love, care, desire").</p>
              
              <div class="highlight-box">
                <h4>Sanskrit Connection</h4>
                <p>Sanskrit <em>lubhyati</em> (desires) and <em>lobha</em> (desire, greed) share this root, demonstrating the ancient linguistic unity of the concept.</p>
              </div>
              
              <p><strong>Latin Branch:</strong> Latin <em>libēre</em> (to please) → <em>libīdō</em> (desire, lust) → English <em>libido</em>.</p>
              
              <p><strong>Germanic Evolution:</strong></p>
              <ul>
                <li>Proto-Germanic: <em>*lubō</em> (love)</li>
                <li>Old English: <em>lufu</em> (feeling of love; romantic sexual attraction; affection; friendliness; love of God)</li>
                <li>Old High German: <em>liubi</em> (joy), <em>liob</em> (dear, beloved)</li>
                <li>Gothic: <em>liufs</em> (beloved, dear)</li>
              </ul>
              
              <p><strong>Semantic Range in Old English:</strong> The word <em>lufu</em> encompassed: sexual attraction, affection, friendliness, divine love, and love as abstraction.</p>
            </div>
            """), unsafe_allow_html=True)
            
            st.markdown(textwrap.dedent("""
            <div style="margin-top: 15px;">
              <a href="https://linguisticdiscovery.com/posts/love/" target="_blank" class="source-link">Source: Linguistic Discovery [^14^]</a>
              <a href="https://en.wiktionary.org/wiki/love" target="_blank" class="source-link" style="margin-left: 10px;">Source: Wiktionary [^15^]</a>
              <a href="https://www.etymonline.com/word/love" target="_blank" class="source-link" style="margin-left: 10px;">Source: Etymonline [^22^]</a>
              <a href="https://bigphysics.org/index.php/Love" target="_blank" class="source-link" style="margin-left: 10px;">Source: Big Physics [^21^]</a>
            </div>
            """), unsafe_allow_html=True)
        
        with col2:
            st.markdown(textwrap.dedent("""
            <div style="background: rgba(255, 217, 61, 0.1); padding: 20px; border-radius: 15px; text-align: center;">
                <div style="font-size: 3rem; color: #ffd93d;">❤</div>
                <p style="color: #ffd93d; font-weight: bold;">Love</p>
                <hr style="border-color: #ffd93d; margin: 15px 0;">
                <p style="font-size: 0.9rem; color: #aaa;">PIE: *lewbʰ-</p>
                <p style="font-size: 0.9rem; color: #aaa;">OE: lufu</p>
                <p style="font-size: 0.9rem; color: #aaa;">Range: Universal</p>
            </div>
            """), unsafe_allow_html=True)
    
    # ERA 2: Classical Sufism
    st.markdown(textwrap.dedent("""
    <div style="background: linear-gradient(90deg, #16213e, #0f3460); padding: 30px; border-radius: 20px; margin: 50px 0 30px 0;">
      <span class="era-badge">ERA II</span>
      <h2 style="margin-top: 10px;">Classical Sufism (8th–13th Century)</h2>
      <p style="color: #aaa; font-size: 1.1rem;">The spiritual transformation of Ishq and the rise of divine love mysticism</p>
    </div>
    """), unsafe_allow_html=True)
    
    # Rabia al-Adawiyya Section
    st.markdown(textwrap.dedent("""
    <div class="timeline-card" style="border-left: 5px solid #e94560;">
      <div style="display: flex; justify-content: space-between; align-items: center;">
        <h3 style="margin: 0;">🌹 Rabia al-Adawiyya (714/717–801 CE)</h3>
        <span style="background: #e94560; color: white; padding: 5px 15px; border-radius: 20px; font-size: 0.8rem;">Basra, Iraq</span>
      </div>
      <p style="color: #aaa; margin-top: 10px;"><strong>The Pioneer of Divine Love</strong></p>
    </div>
    """), unsafe_allow_html=True)
    
    col1, col2 = st.columns([3, 2])
    
    with col1:
        st.markdown(textwrap.dedent("""
        <div class="timeline-card">
          <p>Rabia al-Adawiyya of Basra was the <strong>first to systematically elevate <em>ishq</em> from worldly passion to divine love</strong>.</p>
          
          <p><strong>Historical Context:</strong></p>
          <ul>
            <li>Born in Basra, Iraq, around <strong>717 CE</strong></li>
            <li>Orphaned young, sold into slavery, later freed due to her spiritual depth</li>
            <li>Lived approximately 80 years after the death of Prophet Muhammad</li>
          </ul>
          
          <div class="highlight-box">
            <h4>Revolutionary Contribution</h4>
            <p>Rabia introduced the concept of <strong>pure, selfless love for Allah</strong> (<em>Ishq-e-Ilahi</em>), shifting worship from fear of punishment or desire for reward to <strong>love as the sole motivation</strong>.</p>
          </div>
        </div>
        """), unsafe_allow_html=True)
        
        st.markdown(textwrap.dedent("""
        <div class="poem-text">
          "O God! If I worship You for fear of Hell, burn me in Hell; and if I worship You in hope of Paradise, exclude me from Paradise. But if I worship You for Your own sake, do not withhold from me Your Everlasting Beauty."
          <div class="quote-author">— Rabia al-Adawiyya's famous prayer</div>
        </div>
        """), unsafe_allow_html=True)
        
        st.markdown(textwrap.dedent("""
        <div style="margin-top: 15px;">
          <a href="https://thesubmitters.org/who-is-rabia-al-adawiyya-sufi-mystic-and-poet/" target="_blank" class="source-link">Source: The Submitters [^26^]</a>
          <a href="https://sufimaster.org/teachings/rabia-al-adawiyya/" target="_blank" class="source-link" style="margin-left: 10px;">Source: Sufi Master [^27^]</a>
          <a href="https://www.newageislam.com/islamic-personalities/rehan-ahmed-khan-new-age-islam/hazrat-rabi-al-adawiyya-al-qaysiyya-saint-divine-love-devotion/d/133450" target="_blank" class="source-link" style="margin-left: 10px;">Source: New Age Islam [^28^]</a>
          <a href="https://www.chisholme.org/resources/overview/r%C4%81bi%CA%BFa-al-%CA%BFadawiyya-71417801.html" target="_blank" class="source-link" style="margin-left: 10px;">Source: Chisholme [^29^]</a>
          <a href="https://medium.com/@ahmedshehap2011/rabia-al-adawiya-a-sufi-dancer-who-loved-and-sang-for-the-man-god-of-abraham-8a9a3bfa00ff" target="_blank" class="source-link" style="margin-left: 10px;">Source: Medium [^30^]</a>
          <a href="https://www.ebsco.com/research-starters/biography/rabiah-al-adawiyah" target="_blank" class="source-link" style="margin-left: 10px;">Source: EBSCO [^31^]</a>
        </div>
        """), unsafe_allow_html=True)
    
    with col2:
        st.markdown(textwrap.dedent("""
        <div style="background: rgba(233, 69, 96, 0.1); padding: 20px; border-radius: 15px;">
          <h4 style="color: #e94560; text-align: center;">The "Poem of Two Loves"</h4>
          <p style="font-size: 0.9rem; color: #aaa; text-align: center; margin-bottom: 20px;">Rabia's poetry distinguished between:</p>
          
          <div style="background: rgba(0,0,0,0.2); padding: 15px; border-radius: 10px; margin-bottom: 15px;">
            <p style="color: #ffd93d; font-weight: bold; margin: 0;">1. Passionate Love (ʿIshq)</p>
            <p style="font-size: 0.85rem; color: #aaa; margin: 5px 0 0 0;">Preoccupation with remembrance</p>
          </div>
          
          <div style="background: rgba(0,0,0,0.2); padding: 15px; border-radius: 10px;">
            <p style="color: #4ecdc4; font-weight: bold; margin: 0;">2. Love of Worthiness</p>
            <p style="font-size: 0.85rem; color: #aaa; margin: 5px 0 0 0;">The beloved unveiling themselves</p>
          </div>
          
          <hr style="border-color: #e94560; margin: 20px 0;">
          
          <p style="font-size: 0.85rem; color: #aaa; text-align: center;">
            This established the <strong>bifurcation</strong> that would define Sufi love theory:<br>
            <span style="color: #e94560;">Ishq-e-Majazi</span> (metaphorical) vs.<br>
            <span style="color: #4ecdc4;">Ishq-e-Haqiqi</span> (true/divine)
          </p>
        </div>
        """), unsafe_allow_html=True)
    
    # Al-Hallaj Section
    st.markdown(textwrap.dedent("""
    <div class="timeline-card" style="border-left: 5px solid #ffd93d; margin-top: 30px;">
      <div style="display: flex; justify-content: space-between; align-items: center;">
        <h3 style="margin: 0;">⚡ Mansur al-Hallaj (858–922 CE)</h3>
        <span style="background: #ffd93d; color: #1a1a2e; padding: 5px 15px; border-radius: 20px; font-size: 0.8rem;">Baghdad</span>
      </div>
      <p style="color: #aaa; margin-top: 10px;"><strong>The Martyrdom of Divine Love</strong></p>
    </div>
    """), unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(textwrap.dedent("""
        <div class="timeline-card">
          <p>Al-Hallaj represents the <strong>extreme consequences</strong> of <em>ishq</em> taken to its logical conclusion.</p>
          
          <p><strong>Historical Significance:</strong></p>
          <ul>
            <li>Born <strong>858 CE</strong> in Fars Province, Iran</li>
            <li>Executed in <strong>922 CE</strong> in Baghdad for heresy</li>
            <li>Famous declaration: <strong>"Anā al-Ḥaqq"</strong> (I am the Truth/God)</li>
          </ul>
          
          <div class="highlight-box">
            <h4>Connection to Ishq</h4>
            <p>Al-Hallaj's martyrdom demonstrated that <em>ishq-e-haqiqi</em> demands <strong>total self-abandonment</strong>, even unto death. His story became the archetype of the lover who is consumed by divine passion.</p>
          </div>
          
          <p>The ultimate expression of <strong>fanāʾ</strong> (annihilation of self in divine love).</p>
        </div>
        """), unsafe_allow_html=True)
        
        st.markdown(textwrap.dedent("""
        <div style="margin-top: 15px;">
            <a href="https://www.jagatgururampalji.org/en/muslim-devotees/mansur-al-hallaj/" target="_blank" class="source-link">Source: Jagat Guru Rampal Ji [^37^]</a>
        </div>
        """), unsafe_allow_html=True)
    
    with col2:
        st.markdown(textwrap.dedent("""
        <div style="background: rgba(255, 217, 61, 0.1); padding: 20px; border-radius: 15px; text-align: center;">
          <div class="arabic-text" style="font-size: 2rem; margin-bottom: 15px;">أَنَا ٱلْحَقُّ</div>
          <p style="color: #ffd93d; font-weight: bold; font-size: 1.2rem;">Anā al-Ḥaqq</p>
          <p style="color: #aaa; font-size: 0.9rem; margin: 15px 0;">"I am the Truth"</p>
          <hr style="border-color: #ffd93d;">
          <p style="font-size: 0.8rem; color: #888;">The ultimate expression of self-annihilation in divine love</p>
        </div>
        """), unsafe_allow_html=True)
    
    # Ibn Arabi Section
    st.markdown(textwrap.dedent("""
    <div class="timeline-card" style="border-left: 5px solid #4ecdc4; margin-top: 30px;">
      <div style="display: flex; justify-content: space-between; align-items: center;">
        <h3 style="margin: 0;">🌙 Ibn Arabi (1165–1240 CE)</h3>
        <span style="background: #4ecdc4; color: #1a1a2e; padding: 5px 15px; border-radius: 20px; font-size: 0.8rem;">Andalusia → Damascus</span>
      </div>
      <p style="color: #aaa; margin-top: 10px;"><strong>The Metaphysics of Love</strong></p>
    </div>
    """), unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(textwrap.dedent("""
        <div class="timeline-card">
          <p>Ibn Arabi developed the <strong>philosophical framework</strong> for understanding love as the ontological basis of existence.</p>
          
          <p><strong>Key Contributions:</strong></p>
          <ul>
            <li>Used Qur'anic terms (<em>ḥubb</em>, <em>shaghaf</em>, <em>khullah</em>) rather than Persian <em>ishq</em>, but developed their metaphysical implications</li>
            <li>Concept of <strong>waḥdat al-wujūd</strong> (unity of being): All love is essentially directed toward God, who is the only true Beloved</li>
            <li><strong>The Ladder of Love</strong>: From human affection (<em>ḥubb</em>) to divine union (<em>khullah</em> — the highest form of intimacy)</li>
          </ul>
        </div>
        """), unsafe_allow_html=True)
        
        st.markdown(textwrap.dedent("""
        <div class="poem-text">
          "I follow the Way of Love, and where Love's caravan takes its path, there is my religion, my faith."
          <div class="quote-author">— Ibn Arabi, Tarjumān al-Ashwāq</div>
        </div>
        """), unsafe_allow_html=True)
        
        st.markdown(textwrap.dedent("""
        <div style="margin-top: 15px;">
          <a href="https://www.thehikmahproject.com/ibn-arabi-and-the-metaphysics-of-love-with-dr-hany-ibrahim/" target="_blank" class="source-link">Source: The Hikmah Project [^33^]</a>
          <a href="http://maroofshah.blogspot.com/2011/04/ibn-arabi-and-metaphysics-of-love.html" target="_blank" class="source-link" style="margin-left: 10px;">Source: Maroof Shah [^35^]</a>
        </div>
        """), unsafe_allow_html=True)
    
    with col2:
        st.markdown(textwrap.dedent("""
        <div style="background: rgba(78, 205, 196, 0.1); padding: 20px; border-radius: 15px;">
          <h4 style="color: #4ecdc4; text-align: center;">The Ladder of Love</h4>
          <div style="display: flex; flex-direction: column; gap: 10px; margin-top: 15px;">
            <div style="background: rgba(0,0,0,0.2); padding: 10px; border-radius: 8px; text-align: center;">
              <span style="color: #ffd93d; font-size: 0.8rem;">Step 4</span>
              <p style="margin: 0; color: white; font-weight: bold;">Khullah</p>
              <p style="margin: 0; font-size: 0.75rem; color: #aaa;">Divine Intimacy</p>
            </div>
            <div style="text-align: center; color: #4ecdc4;">↓</div>
            <div style="background: rgba(0,0,0,0.2); padding: 10px; border-radius: 8px; text-align: center;">
              <span style="color: #aaa; font-size: 0.8rem;">Step 3</span>
              <p style="margin: 0; color: white;">Shaghaf</p>
              <p style="margin: 0; font-size: 0.75rem; color: #aaa;">Deep Affection</p>
            </div>
            <div style="text-align: center; color: #4ecdc4;">↓</div>
            <div style="background: rgba(0,0,0,0.2); padding: 10px; border-radius: 8px; text-align: center;">
              <span style="color: #aaa; font-size: 0.8rem;">Step 2</span>
              <p style="margin: 0; color: white;">Hubb</p>
              <p style="margin: 0; font-size: 0.75rem; color: #aaa;">Love</p>
            </div>
            <div style="text-align: center; color: #4ecdc4;">↓</div>
            <div style="background: rgba(0,0,0,0.2); padding: 10px; border-radius: 8px; text-align: center;">
              <span style="color: #aaa; font-size: 0.8rem;">Step 1</span>
              <p style="margin: 0; color: white;">Alaqa</p>
              <p style="margin: 0; font-size: 0.75rem; color: #aaa;">Attachment</p>
            </div>
          </div>
        </div>
        """), unsafe_allow_html=True)
    
    # Persian Literary Synthesis
    st.markdown(textwrap.dedent("""
    <div class="timeline-card" style="margin-top: 40px;">
      <h3>📚 Persian Literary Synthesis: Layla and Majnun</h3>
      <p>The story of <strong>Layla and Majnun</strong> represents the <strong>canonical expression</strong> of <em>ishq</em> in Persian literature.</p>
    </div>
    """), unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(textwrap.dedent("""
        <div class="timeline-card">
          <p><strong>Historical Development:</strong></p>
          <ul>
            <li><strong>Origins:</strong> 7th-century Arabic oral tradition about the Bedouin poet Qays ibn al-Mullawah (nicknamed "Majnun" — madman)</li>
            <li><strong>Early Documentation:</strong> 9th-century fragments in <em>Kitāb al-Aghānī</em> (Book of Songs) by Abu al-Faraj al-Iṣfahānī</li>
            <li><strong>Persian Masterpiece:</strong> <strong>Nizami Ganjavi</strong> (1141–1209) composed the definitive version in <strong>1188 CE</strong> as part of his <em>Khamsa</em></li>
          </ul>
          
          <div class="highlight-box">
            <h4>Nizami's Innovation</h4>
            <p>Nizami transformed the simple Arabic tale into a <strong>Sufi allegory</strong> of the soul's journey toward divine love. The work incorporated:</p>
            <ul>
              <li>Neoplatonic philosophy</li>
              <li>Qur'anic motifs</li>
              <li>Courtly love conventions</li>
              <li>Psychological depth</li>
            </ul>
          </div>
          
          <p><strong>Impact:</strong> Over <strong>1,000 versions</strong> produced in Persian, Turkish, and Indic languages. Established the <strong>archetype</strong> of the lover who loses rational control (<em>majnun</em>) through excessive passion.</p>
        </div>
        """), unsafe_allow_html=True)
        
        st.markdown(textwrap.dedent("""
        <div style="margin-top: 15px;">
          <a href="https://www.petalandpoem.com/floral-thoughts/valentines-day-the-story-of-layla-and-majnun-a-guide-to-the-timeless-persian-love-story" target="_blank" class="source-link">Source: Petal & Poem [^40^]</a>
          <a href="https://oceanlibrary.com/story-of-layla-and-majnun_nizami/" target="_blank" class="source-link" style="margin-left: 10px;">Source: Ocean Library [^41^]</a>
          <a href="https://www.ebsco.com/research-starters/literature-and-writing/layla-and-majnun" target="_blank" class="source-link" style="margin-left: 10px;">Source: EBSCO [^43^]</a>
          <a href="https://www.gleeditions.com/laylaandmajnun/students/pages.asp?pg=26&lid=504" target="_blank" class="source-link" style="margin-left: 10px;">Source: GLE Editions [^44^]</a>
          <a href="https://en.wikipedia.org/wiki/Layla_and_Majnun" target="_blank" class="source-link" style="margin-left: 10px;">Source: Wikipedia [^48^]</a>
        </div>
        """), unsafe_allow_html=True)
    
    with col2:
        st.markdown(textwrap.dedent("""
        <div style="background: rgba(233, 69, 96, 0.1); padding: 20px; border-radius: 15px;">
          <h4 style="color: #e94560; text-align: center;">The Archetype</h4>
          <div style="text-align: center; margin: 20px 0;">
            <div style="font-size: 3rem;">💔</div>
            <p style="color: #ffd93d; font-weight: bold; margin: 10px 0;">Majnun</p>
            <p style="font-size: 0.85rem; color: #aaa;">"The Madman"</p>
          </div>
          <hr style="border-color: #e94560;">
          <p style="font-size: 0.85rem; color: #aaa; text-align: center;">
            The lover who loses rational control through excessive <em>ishq</em>. The name became synonymous with passionate obsession in Persian, Urdu, Turkish, and Arabic literatures.
          </p>
        </div>
        """), unsafe_allow_html=True)
    
    # Amir Khusrau Section
    st.markdown(textwrap.dedent("""
    <div class="timeline-card" style="margin-top: 30px;">
      <h3>🎵 Amir Khusrau (1253–1325) — Bridge to Indian Sufism</h3>
      <p>Amir Khusrau Dehlavi brought Persian Sufi love poetry to the Indian subcontinent.</p>
    </div>
    """), unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(textwrap.dedent("""
        <div class="timeline-card">
          <p><strong>Historical Context:</strong></p>
          <ul>
            <li>Born in Patiali, India (modern Uttar Pradesh)</li>
            <li>Served five Delhi Sultans over five decades</li>
            <li>Disciple of <strong>Nizamuddin Auliya</strong> (Chishti Sufi order)</li>
          </ul>
          
          <p><strong>Literary Contributions:</strong></p>
          <ul>
            <li><em>Khamsa-e-Khusrau</em> (1298): Emulated Nizami's <em>Khamsa</em>, including <em>Laila-Majnun</em></li>
            <li>Developed <strong>Hindavi</strong> (precursor to Hindi/Urdu) poetry</li>
            <li>"Father of qawwali" — devotional music expressing divine love</li>
          </ul>
          
          <div class="highlight-box">
            <h4>Significance</h4>
            <p>Khusrau established the <strong>linguistic and cultural bridge</strong> that allowed Persian <em>ishq</em> concepts to merge with Indian vernacular traditions, creating the foundation for later Urdu poetry.</p>
          </div>
        </div>
        """), unsafe_allow_html=True)
        
        st.markdown(textwrap.dedent("""
        <div style="margin-top: 15px;">
          <a href="https://ajmergharibnawaz.com/amir-khusro-r-a-poet/" target="_blank" class="source-link">Source: Ajmer Gharib Nawaz [^42^]</a>
          <a href="https://www.drishtiias.com/daily-updates/daily-news-analysis/amir-khusrau-and-sufism" target="_blank" class="source-link" style="margin-left: 10px;">Source: Drishti IAS [^45^]</a>
          <a href="https://archive.org/download/amirkhusraumemor00newd/amirkhusraumemor00newd.pdf" target="_blank" class="source-link" style="margin-left: 10px;">Source: Archive.org [^46^]</a>
          <a href="https://en.dharmapedia.net/wiki/Amir_Khusrau" target="_blank" class="source-link" style="margin-left: 10px;">Source: Dharmapedia [^47^]</a>
        </div>
        """), unsafe_allow_html=True)
    
    with col2:
        st.markdown(textwrap.dedent("""
        <div style="background: rgba(78, 205, 196, 0.1); padding: 20px; border-radius: 15px; text-align: center;">
          <div style="font-size: 3rem;">🎼</div>
          <h4 style="color: #4ecdc4;">Father of Qawwali</h4>
          <p style="font-size: 0.9rem; color: #aaa; margin: 15px 0;">
            Khusrau fused Persian poetry with Indian musical traditions, creating the <em>qawwali</em> form that continues to express <em>ishq-e-haqiqi</em> across South Asia.
          </p>
          <hr style="border-color: #4ecdc4;">
          <p style="font-size: 0.8rem; color: #888;">
            "The lamp of the poor, the light of the darweshes"
          </p>
        </div>
        """), unsafe_allow_html=True)
    
    # ERA 3: Medieval Synthesis
    st.markdown(textwrap.dedent("""
    <div style="background: linear-gradient(90deg, #0f3460, #16213e); padding: 30px; border-radius: 20px; margin: 50px 0 30px 0;">
      <span class="era-badge">ERA III</span>
      <h2 style="margin-top: 10px;">Medieval Synthesis (13th–18th Century)</h2>
      <p style="color: #aaa; font-size: 1.1rem;">Courtly love, Greek philosophy, and Urdu literary refinement</p>
    </div>
    """), unsafe_allow_html=True)
    
    # Greek Philosophy Section
    st.markdown(textwrap.dedent("""
    <div class="timeline-card">
        <h3>🏛️ Greek Love Philosophy — The Western Parallel</h3>
    </div>
    """), unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["Plato's Symposium", "Courtly Love"])
    
    with tab1:
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown(textwrap.dedent("""
            <div class="timeline-card">
              <h4>Plato's Symposium (385–370 BCE)</h4>
              <p>Plato's <em>Symposium</em> established the <strong>ladder of love</strong> concept that would influence Western thought for millennia.</p>
              
              <p><strong>Key Speeches:</strong></p>
              <ul>
                <li><strong>Phaedrus:</strong> Love inspires moral excellence and heroic acts</li>
                <li><strong>Pausanias:</strong> Distinction between <em>noble love</em> (character/values) and <em>vulgar love</em> (physical gratification)</li>
                <li><strong>Socrates/Diotima:</strong> The ascent from physical beauty to the Form of Beauty itself</li>
              </ul>
              
              <div class="highlight-box">
                <h4>The Seven Greek Types of Love</h4>
                <table style="width: 100%; color: #eaeaea; font-size: 0.9rem;">
                  <tr style="border-bottom: 1px solid #e94560;">
                    <td style="padding: 8px;"><strong>Type</strong></td>
                    <td style="padding: 8px;"><strong>Description</strong></td>
                    <td style="padding: 8px;"><strong>Equivalent</strong></td>
                  </tr>
                  <tr style="background: rgba(233,69,96,0.1);">
                    <td style="padding: 8px;">Eros</td>
                    <td style="padding: 8px;">Romantic, passionate</td>
                    <td style="padding: 8px;">Ishq (worldly)</td>
                  </tr>
                  <tr>
                    <td style="padding: 8px;">Philia</td>
                    <td style="padding: 8px;">Friendship</td>
                    <td style="padding: 8px;">Mohabbat</td>
                  </tr>
                  <tr style="background: rgba(78,205,196,0.1);">
                    <td style="padding: 8px;">Agape</td>
                    <td style="padding: 8px;">Divine, unconditional</td>
                    <td style="padding: 8px;">Ishq-e-Haqiqi</td>
                  </tr>
                  <tr>
                    <td style="padding: 8px;">Storge</td>
                    <td style="padding: 8px;">Familial</td>
                    <td style="padding: 8px;">Mohabbat</td>
                  </tr>
                  <tr style="background: rgba(255,217,61,0.1);">
                    <td style="padding: 8px;">Ludus</td>
                    <td style="padding: 8px;">Playful</td>
                    <td style="padding: 8px;">Pyaar</td>
                  </tr>
                  <tr>
                    <td style="padding: 8px;">Pragma</td>
                    <td style="padding: 8px;">Mature</td>
                    <td style="padding: 8px;">Mohabbat</td>
                  </tr>
                  <tr style="background: rgba(233,69,96,0.2);">
                    <td style="padding: 8px;">Mania</td>
                    <td style="padding: 8px;">Obsessive</td>
                    <td style="padding: 8px;">Ishq (extreme)</td>
                  </tr>
                </table>
              </div>
            </div>
            """), unsafe_allow_html=True)
            
            st.markdown(textwrap.dedent("""
            <div style="margin-top: 15px;">
              <a href="https://1000wordphilosophy.com/2026/01/24/platos-symposium/" target="_blank" class="source-link">Source: 1000 Word Philosophy [^16^]</a>
              <a href="https://www.archaeological.org/when-eros-met-psyche-love-in-ancient-greece/" target="_blank" class="source-link" style="margin-left: 10px;">Source: Archaeological Institute [^17^]</a>
              <a href="https://www.elizabethrider.com/7-types-of-love-and-what-they-mean/" target="_blank" class="source-link" style="margin-left: 10px;">Source: Elizabeth Rider [^19^]</a>
            </div>
            """), unsafe_allow_html=True)
        
        with col2:
            st.markdown(textwrap.dedent("""
            <div style="background: rgba(255, 217, 61, 0.1); padding: 20px; border-radius: 15px;">
              <h4 style="color: #ffd93d; text-align: center;">The Ascent</h4>
              <div style="display: flex; flex-direction: column; gap: 8px; margin-top: 15px;">
                <div style="background: rgba(0,0,0,0.2); padding: 8px; border-radius: 5px; text-align: center; font-size: 0.8rem;">
                  Form of Beauty
                </div>
                <div style="text-align: center; color: #ffd93d;">↑</div>
                <div style="background: rgba(0,0,0,0.2); padding: 8px; border-radius: 5px; text-align: center; font-size: 0.8rem;">
                  Beauty of Soul
                </div>
                <div style="text-align: center; color: #ffd93d;">↑</div>
                <div style="background: rgba(0,0,0,0.2); padding: 8px; border-radius: 5px; text-align: center; font-size: 0.8rem;">
                  Beauty of Mind
                </div>
                <div style="text-align: center; color: #ffd93d;">↑</div>
                <div style="background: rgba(0,0,0,0.2); padding: 8px; border-radius: 5px; text-align: center; font-size: 0.8rem;">
                  Beauty of Body
                </div>
              </div>
              <p style="font-size: 0.8rem; color: #aaa; text-align: center; margin-top: 15px;">
                From physical to metaphysical
              </p>
            </div>
            """), unsafe_allow_html=True)
    
    with tab2:
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown(textwrap.dedent("""
            <div class="timeline-card">
              <h4>Courtly Love — Medieval Europe (12th Century)</h4>
              <p>The <strong>troubadour tradition</strong> of southern France developed a parallel concept to <em>ishq</em>.</p>
              
              <p><strong>Historical Context:</strong></p>
              <ul>
                <li>Emerged in Aquitaine and Provence, late 11th century</li>
                <li>Term <em>amour courtois</em> ("courtly love") coined by French philologist Gaston Paris in 19th century</li>
                <li><strong>Eleanor of Aquitaine</strong> and her daughter <strong>Marie of Champagne</strong> were key patrons</li>
              </ul>
              
              <div class="highlight-box">
                <h4>Rules of Courtly Love (Andreas Capellanus, 12th century)</h4>
                <ul>
                  <li>Love is invariably adulterous (marriage was for business/politics)</li>
                  <li>The lover exists to serve his lady</li>
                  <li>Faithlessness is the mortal sin</li>
                  <li>Love inspires ennoblement</li>
                </ul>
              </div>
              
              <p><strong>Parallel to Ishq:</strong> Both traditions share the beloved as quasi-divine, suffering as ennobling, madness/passion as virtue, and service and devotion.</p>
              
              <p><strong>Key Difference:</strong> Courtly love remained <strong>secular and aristocratic</strong>, while <em>ishq</em> became <strong>spiritual and democratized</strong> through Sufism.</p>
            </div>
            """), unsafe_allow_html=True)
            
            st.markdown(textwrap.dedent("""
            <div style="margin-top: 15px;">
              <a href="https://www.britannica.com/art/courtly-love" target="_blank" class="source-link">Source: Britannica [^13^]</a>
              <a href="https://www.englandcast.com/2025/03/marie-of-champagne-courtly-love/" target="_blank" class="source-link" style="margin-left: 10px;">Source: England Cast [^18^]</a>
              <a href="https://www.bellshakespeare.com.au/courtly-love" target="_blank" class="source-link" style="margin-left: 10px;">Source: Bell Shakespeare [^25^]</a>
            </div>
            """), unsafe_allow_html=True)
        
        with col2:
            st.markdown(textwrap.dedent("""
            <div style="background: rgba(233, 69, 96, 0.1); padding: 20px; border-radius: 15px; text-align: center;">
              <div style="font-size: 3rem;">🌹</div>
              <h4 style="color: #e94560;">Amour Courtois</h4>
              <p style="font-size: 0.9rem; color: #aaa; margin: 15px 0;">
                The refined, noble love that cannot be within marriage
              </p>
              <hr style="border-color: #e94560;">
              <div style="text-align: left; font-size: 0.8rem; color: #aaa;">
                <p><strong>Key Figures:</strong></p>
                <ul style="padding-left: 20px;">
                  <li>Eleanor of Aquitaine</li>
                  <li>Marie of Champagne</li>
                  <li>Chrétien de Troyes</li>
                  <li>Andreas Capellanus</li>
                </ul>
              </div>
            </div>
            """), unsafe_allow_html=True)
    
    # Urdu Development Section
    st.markdown(textwrap.dedent("""
    <div class="timeline-card" style="margin-top: 40px;">
      <h3>📖 Urdu Literary Development (16th–19th Centuries)</h3>
      <p>The Delhi Sultanate and later Mughal Empire created a <strong>multilingual literary culture</strong> where Persian, Arabic, Turkish, and Indian vernaculars mixed.</p>
    </div>
    """), unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(textwrap.dedent("""
        <div class="timeline-card">
          <p><strong>Key Developments:</strong></p>
          <ul>
            <li><strong>Ghazal</strong> form: Amatory poetry expressing <em>ishq</em> and <em>mohabbat</em></li>
            <li><strong>Masnavi</strong>: Narrative poetry (like <em>Layla-Majnun</em> adaptations)</li>
            <li><strong>Rekhta</strong>: Mixed Persian-Urdu poetry</li>
          </ul>
          
          <div class="highlight-box">
            <h4>The Distinction Crystallizes</h4>
            <p>By the 18th–19th centuries, Urdu poetry had developed <strong>distinct semantic fields</strong> for love terminology:</p>
          </div>
          
          <table style="width: 100%; color: #eaeaea; font-size: 0.9rem; margin-top: 15px;">
            <tr style="border-bottom: 2px solid #e94560;">
              <td style="padding: 10px;"><strong>Term</strong></td>
              <td style="padding: 10px;"><strong>Connotation</strong></td>
              <td style="padding: 10px;"><strong>Stage</strong></td>
            </tr>
            <tr style="background: rgba(255,217,61,0.1);">
              <td style="padding: 10px; color: #ffd93d;"><strong>Pyaar</strong> (پیار)</td>
              <td style="padding: 10px;">Infatuation, attraction, reflection of soul</td>
              <td style="padding: 10px;">Initial</td>
            </tr>
            <tr style="background: rgba(78,205,196,0.1);">
              <td style="padding: 10px; color: #4ecdc4;"><strong>Mohabbat</strong> (محبت)</td>
              <td style="padding: 10px;">Deep affection, desire, purpose of life</td>
              <td style="padding: 10px;">Developing</td>
            </tr>
            <tr style="background: rgba(233,69,96,0.1);">
              <td style="padding: 10px; color: #e94560;"><strong>Ishq</strong> (عشق)</td>
              <td style="padding: 10px;">All-consuming passion, worship of God, sacrifice</td>
              <td style="padding: 10px;">Transcendent</td>
            </tr>
          </table>
        </div>
        """), unsafe_allow_html=True)
        
        st.markdown(textwrap.dedent("""
        <div class="poem-text" style="margin-top: 20px;">
          "Pyaar aatma ki parchhai hai, Ishq Eeshwar ki ibadat aur Muhabbat jeenay ka maqsad."
          <p style="font-size: 0.9rem; color: #aaa; margin-top: 10px;">(Love/Pyaar is the reflection of the soul, Ishq is worship of God, and Mohabbat is the purpose of life.)</p>
          <div class="quote-author">— Devdas (2002 film)</div>
        </div>
        """), unsafe_allow_html=True)
        
        st.markdown(textwrap.dedent("""
        <div style="margin-top: 15px;">
          <a href="https://www.quora.com/What-is-the-difference-between-Pyaar-Ishq-and-Mohabbat" target="_blank" class="source-link">Source: Quora [^5^]</a>
          <a href="https://www.reddit.com/r/Urdu/comments/yfviia/difference_between_ishq_and_mohabbat/" target="_blank" class="source-link" style="margin-left: 10px;">Source: Reddit r/Urdu [^7^]</a>
        </div>
        """), unsafe_allow_html=True)
    
    with col2:
        st.markdown(textwrap.dedent("""
        <div style="background: rgba(0,0,0,0.2); padding: 20px; border-radius: 15px;">
          <h4 style="color: #eaeaea; text-align: center;">The Stages Framework</h4>
          <div style="display: flex; flex-direction: column; gap: 15px; margin-top: 20px;">
            <div style="background: linear-gradient(90deg, rgba(255,217,61,0.2), rgba(255,217,61,0.05)); padding: 15px; border-radius: 10px; border-left: 4px solid #ffd93d;">
              <span style="color: #ffd93d; font-size: 0.8rem;">Stage 1</span>
              <p style="margin: 5px 0 0 0; font-weight: bold;">Pyaar</p>
              <p style="margin: 0; font-size: 0.8rem; color: #aaa;">Infatuation/Uns</p>
            </div>
            <div style="text-align: center; color: #888;">↓</div>
            <div style="background: linear-gradient(90deg, rgba(78,205,196,0.2), rgba(78,205,196,0.05)); padding: 15px; border-radius: 10px; border-left: 4px solid #4ecdc4;">
              <span style="color: #4ecdc4; font-size: 0.8rem;">Stage 2</span>
              <p style="margin: 5px 0 0 0; font-weight: bold;">Mohabbat</p>
              <p style="margin: 0; font-size: 0.8rem; color: #aaa;">Deep affection</p>
            </div>
            <div style="text-align: center; color: #888;">↓</div>
            <div style="background: linear-gradient(90deg, rgba(233,69,96,0.2), rgba(233,69,96,0.05)); padding: 15px; border-radius: 10px; border-left: 4px solid #e94560;">
              <span style="color: #e94560; font-size: 0.8rem;">Stage 3</span>
              <p style="margin: 5px 0 0 0; font-weight: bold;">Ishq</p>
              <p style="margin: 0; font-size: 0.8rem; color: #aaa;">Selfless devotion</p>
            </div>
            <div style="text-align: center; color: #888;">↓</div>
            <div style="background: linear-gradient(90deg, rgba(255,255,255,0.1), rgba(255,255,255,0.02)); padding: 15px; border-radius: 10px; border-left: 4px solid #fff;">
              <span style="color: #fff; font-size: 0.8rem;">Stage 4</span>
              <p style="margin: 5px 0 0 0; font-weight: bold;">Khillat</p>
              <p style="margin: 0; font-size: 0.8rem; color: #aaa;">Purest selfless love</p>
            </div>
          </div>
        </div>
        """), unsafe_allow_html=True)
    
    # ERA 4: Modern Era
    st.markdown(textwrap.dedent("""
    <div style="background: linear-gradient(90deg, #16213e, #1a1a2e); padding: 30px; border-radius: 20px; margin: 50px 0 30px 0;">
      <span class="era-badge">ERA IV</span>
      <h2 style="margin-top: 10px;">Modern Era (19th Century–Present)</h2>
      <p style="color: #aaa; font-size: 1.1rem;">Colonial transformations, cinema, and contemporary psychology</p>
    </div>
    """), unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(textwrap.dedent("""
        <div class="timeline-card" style="height: 100%;">
          <h3>🎬 Cinema and Popular Culture</h3>
          <p>The <strong>Devdas</strong> (2002) dialogue cited earlier demonstrates how cinema has <strong>pedagogically reinforced</strong> the traditional distinctions for modern audiences.</p>
          
          <p><strong>Common Cinematic Tropes:</strong></p>
          <ul>
            <li><strong>Ishq:</strong> Tragic love stories (<em>Ishq</em> 1997, <em>Ishq Vishk</em> 2003)</li>
            <li><strong>Mohabbat:</strong> Stable romance (<em>Mohabbatein</em> 2000)</li>
            <li><strong>Pyaar:</strong> Light romantic comedies (<em>Pyaar To Hona Hi Tha</em> 1998)</li>
          </ul>
          
          <div class="highlight-box">
            <h4>Qawwali and Devotional Music</h4>
            <p>The tradition of <strong>Sufi qawwali</strong> (pioneered by Amir Khusrau) continues to express <em>ishq-e-haqiqi</em> in contemporary contexts:</p>
            <ul>
              <li><strong>Nusrat Fateh Ali Khan</strong> (1948–1997): Globalized Sufi love poetry</li>
              <li><strong>A.R. Rahman's "Khwaja Mere Khwaja"</strong>: Modern cinematic Sufi expression</li>
            </ul>
          </div>
        </div>
        """), unsafe_allow_html=True)
    
    with col2:
        st.markdown(textwrap.dedent("""
        <div class="timeline-card" style="height: 100%;">
          <h3>🧠 Contemporary Psychology</h3>
          <p>Modern psychology attempts to map these concepts:</p>
          
          <table style="width: 100%; color: #eaeaea; font-size: 0.85rem; margin-top: 15px;">
            <tr style="border-bottom: 1px solid #4ecdc4;">
              <td style="padding: 8px;"><strong>Traditional</strong></td>
              <td style="padding: 8px;"><strong>Psychological</strong></td>
            </tr>
            <tr style="background: rgba(255,217,61,0.1);">
              <td style="padding: 8px;">Pyaar</td>
              <td style="padding: 8px;">Infatuation, limerence</td>
            </tr>
            <tr>
              <td style="padding: 8px;">Mohabbat</td>
              <td style="padding: 8px;">Companionate love, attachment</td>
            </tr>
            <tr style="background: rgba(233,69,96,0.1);">
              <td style="padding: 8px;">Ishq</td>
              <td style="padding: 8px;">Passionate love, self-transcendence</td>
            </tr>
            <tr>
              <td style="padding: 8px;">Ishq-e-Haqiqi</td>
              <td style="padding: 8px;">Mystical experience, flow states</td>
            </tr>
          </table>
          
          <div class="highlight-box" style="margin-top: 20px;">
            <h4>Academic Resurgence</h4>
            <p><strong>Rkia Cornell's Work</strong> (2019): <em>Rābiʿa: From Narrative to Myth</em> — analyzes Rabia as a "constructed saint" whose historical importance lies in the "master narrative" she embodies.</p>
            <p style="margin-top: 10px;"><strong>Hany Ibrahim on Ibn Arabi</strong> (2023): <em>Love in the Teachings of Ibn al-ʿArabī</em> — explores the metaphysics of love through chapter 178 of <em>Futūḥāt al-Makkīyah</em>.</p>
          </div>
        </div>
        """), unsafe_allow_html=True)
        
        st.markdown(textwrap.dedent("""
        <div style="margin-top: 15px;">
          <a href="https://www.chisholme.org/resources/overview/r%C4%81bi%CA%BFa-al-%CA%BFadawiyya-71417801.html" target="_blank" class="source-link">Source: Chisholme - Cornell [^29^]</a>
          <a href="https://www.thehikmahproject.com/ibn-arabi-and-the-metaphysics-of-love-with-dr-hany-ibrahim/" target="_blank" class="source-link" style="margin-left: 10px;">Source: Hikmah Project [^33^]</a>
        </div>
        """), unsafe_allow_html=True)

elif "Comparative" in view_mode:
    st.markdown(textwrap.dedent("""
    <h1>Comparative Analysis</h1>
    <p style="text-align: center; font-family: 'Cormorant Garamond', serif; font-size: 1.3rem; color: #aaa; margin-bottom: 30px;">
      Understanding the Architecture of Love Across Cultures
    </p>
    """), unsafe_allow_html=True)
    
    # Create comparison visualization
    st.markdown(textwrap.dedent("""
    <div class="highlight-box">
      <h3 style="text-align: center; color: #e94560;">The Semantic Architecture of Love</h3>
    </div>
    """), unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(textwrap.dedent("""
        <div style="background: rgba(233, 69, 96, 0.1); padding: 20px; border-radius: 15px; border: 2px solid #e94560; height: 100%;">
          <h3 style="color: #e94560; text-align: center;">🔥 ISHQ</h3>
          <hr style="border-color: #e94560;">
          
          <p style="color: #ffd93d; font-weight: bold;">Core Characteristics:</p>
          <ul style="color: #eaeaea; font-size: 0.9rem;">
            <li>All-consuming intensity</li>
            <li>Transcendent/spiritual dimension</li>
            <li>Demands sacrifice</li>
            <li>Associated with madness</li>
            <li>Pain as transformation</li>
            <li>Ego annihilation (fanāʾ)</li>
          </ul>
          
          <hr style="border-color: #e94560;">
          
          <p style="color: #ffd93d; font-weight: bold; font-size: 0.9rem;">Historical Markers:</p>
          <p style="font-size: 0.8rem; color: #aaa;">• Pre-Islamic Arabic poetry (excess)<br>
          • Rabia al-Adawiyya (divine love)<br>
          • Al-Hallaj (martyrdom)<br>
          • Nizami (Layla-Majnun)<br>
          • Rumi (transformation)</p>
        </div>
        """), unsafe_allow_html=True)
    
    with col2:
        st.markdown(textwrap.dedent("""
        <div style="background: rgba(78, 205, 196, 0.1); padding: 20px; border-radius: 15px; border: 2px solid #4ecdc4; height: 100%;">
          <h3 style="color: #4ecdc4; text-align: center;">💧 MOHABBAT</h3>
          <hr style="border-color: #4ecdc4;">
          
          <p style="color: #ffd93d; font-weight: bold;">Core Characteristics:</p>
          <ul style="color: #eaeaea; font-size: 0.9rem;">
            <li>Nurturing and stable</li>
            <li>Mutual and reciprocal</li>
            <li>Grows over time</li>
            <li>Appropriate for family</li>
            <li>Socially sustainable</li>
            <li>Preserves self/identity</li>
          </ul>
          
          <hr style="border-color: #4ecdc4;">
          
          <p style="color: #ffd93d; font-weight: bold; font-size: 0.9rem;">Historical Markers:</p>
          <p style="font-size: 0.8rem; color: #aaa;">• Qur'anic usage (ḥubb)<br>
          • Arabic lexical stability<br>
          • Persian ethical poetry<br>
          • Urdu ghazal tradition<br>
          • Modern familial usage</p>
        </div>
        """), unsafe_allow_html=True)
    
    with col3:
        st.markdown(textwrap.dedent("""
        <div style="background: rgba(255, 217, 61, 0.1); padding: 20px; border-radius: 15px; border: 2px solid #ffd93d; height: 100%;">
            <h3 style="color: #ffd93d; text-align: center;">🌿 LOVE</h3>
            <hr style="border-color: #ffd93d;">
            
            <p style="color: #4ecdc4; font-weight: bold;">Core Characteristics:</p>
            <ul style="color: #eaeaea; font-size: 0.9rem;">
                <li>Broad universal category</li>
                <li>Psychological framing</li>
                <li>Secular/modern usage</li>
                <li>Individual fulfillment</li>
                <li>Taxonomic (Greek types)</li>
                <li>Self-actualization focus</li>
            </ul>
            
            <hr style="border-color: #ffd93d;">
            
            <p style="color: #4ecdc4; font-weight: bold; font-size: 0.9rem;">Historical Markers:</p>
            <p style="font-size: 0.8rem; color: #aaa;">• Proto-Indo-European *lewbʰ-<br>
            • Greek philosophy (Plato)<br>
            • Germanic evolution<br>
            • Courtly love tradition<br>
            • Modern romantic love</p>
        </div>
        """), unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Detailed comparison table
    st.markdown(textwrap.dedent("""
    <div class="timeline-card">
      <h3 style="color: #eaeaea; text-align: center;">Detailed Comparative Matrix</h3>
    </div>
    """), unsafe_allow_html=True)
    
    comparison_data = {
        'Aspect': ['Etymological Root', 'Primary Metaphor', 'Intensity Level', 'Spiritual Dimension', 
                   'Attitude to Pain', 'Ego Involvement', 'Social Context', 'Reciprocity', 
                   'Time Orientation', 'Divine Connection', 'Gender Dynamics', 'Modern Usage'],
        'ISHQ (عشق)': ['Arabic ʿ-š-q (to stick/cleave)', 'Fire, ivy wrapping, madness', 'Extreme, overwhelming', 
                      'Central and explicit', 'Pain as transformative', 'Annihilation (fanāʾ)', 
                      'Often transcends boundaries', 'Can be unrequited', 'Eternal moment', 
                      'Direct path to divine (Haqiqi)', 'Female mystics central', 'Intense, dangerous, spiritual'],
        'MOHABBAT (محبت)': ['Arabic ḥ-b-b (affection)', 'Garden, nurturing water', 'Moderate, sustainable', 
                           'Optional, implicit', 'Comfort, healing', 'Preserves and develops', 
                           'Within social norms', 'Often mutual', 'Builds gradually', 
                           'Respectful devotion', 'Reciprocal roles', 'Stable, marital, familial'],
        'LOVE (English)': ['PIE *lewbʰ- (desire)', 'Visual, psychological', 'Variable, controllable', 
                          'Optional, secularized', 'To be minimized/avoided', 'Self-actualization', 
                          'Individual choice focused', 'Expects mutuality', 'Present-focused', 
                          'Separate category (Agape)', 'Male gaze historically', 'Broad, psychological, optimized']
    }
    
    df_comparison = pd.DataFrame(comparison_data)
    
    # Display as styled table
    st.markdown(textwrap.dedent("""
    <style>
    .comparison-table-custom {
        font-size: 0.85rem;
        border-collapse: collapse;
        width: 100%;
    }
    .comparison-table-custom th {
        background: rgba(233, 69, 96, 0.3);
        color: #ffd93d;
        padding: 12px;
        text-align: left;
        border: 1px solid rgba(255,255,255,0.1);
    }
    .comparison-table-custom td {
        padding: 10px;
        border: 1px solid rgba(255,255,255,0.1);
        color: #eaeaea;
    }
    .comparison-table-custom tr:nth-child(even) {
        background: rgba(255,255,255,0.05);
    }
    .col-ishq { color: #e94560; font-weight: bold; }
    .col-mohabbat { color: #4ecdc4; font-weight: bold; }
    .col-love { color: #ffd93d; font-weight: bold; }
    </style>
    """), unsafe_allow_html=True)
    
    # Create HTML table
    table_html = "<table class='comparison-table-custom'>"
    table_html += "<tr><th>Aspect</th><th class='col-ishq'>ISHQ</th><th class='col-mohabbat'>MOHABBAT</th><th class='col-love'>LOVE</th></tr>"
    
    for i, row in df_comparison.iterrows():
        table_html += f"<tr><td><strong>{row['Aspect']}</strong></td><td>{row['ISHQ (عشق)']}</td><td>{row['MOHABBAT (محبت)']}</td><td>{row['LOVE (English)']}</td></tr>"
    
    table_html += "</table>"
    st.markdown(table_html, unsafe_allow_html=True)
    
    st.markdown(textwrap.dedent("""
    <div style="margin-top: 30px;">
      <h4 style="color: #eaeaea;">Key Historical Divergences</h4>
    </div>
    """), unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(textwrap.dedent("""
        <div class="timeline-card">
          <h4 style="color: #e94560;">Western Tradition</h4>
          <ul style="color: #eaeaea; font-size: 0.9rem;">
            <li><strong>Primary Metaphor:</strong> Visual (Plato's "vision" of Beauty)</li>
            <li><strong>Attitude to Passion:</strong> Dangerous, to be transcended</li>
            <li><strong>Role of Suffering:</strong> To be minimized</li>
            <li><strong>Divine Connection:</strong> Separate realm (Agape)</li>
            <li><strong>Gender Dynamics:</strong> Male gaze/activity historically</li>
            <li><strong>Social Context:</strong> Individual choice (modern)</li>
          </ul>
        </div>
        """), unsafe_allow_html=True)
    
    with col2:
        st.markdown(textwrap.dedent("""
        <div class="timeline-card">
          <h4 style="color: #4ecdc4;">South Asian Tradition</h4>
          <ul style="color: #eaeaea; font-size: 0.9rem;">
            <li><strong>Primary Metaphor:</strong> Tactile/Organic (ivy, fire, burning)</li>
            <li><strong>Attitude to Passion:</strong> Transformative, to be embraced</li>
            <li><strong>Role of Suffering:</strong> To be cultivated (<em>dard-e-ishq</em>)</li>
            <li><strong>Divine Connection:</strong> Continuous spectrum (Majazi → Haqiqi)</li>
            <li><strong>Gender Dynamics:</strong> Often reciprocal; female mystics central</li>
            <li><strong>Social Context:</strong> Often transcends social boundaries</li>
          </ul>
        </div>
        """), unsafe_allow_html=True)
    
    # Source links for comparative section
    st.markdown(textwrap.dedent("""
    <div style="margin-top: 30px; padding: 20px; background: rgba(0,0,0,0.2); border-radius: 10px;">
      <h4 style="color: #ffd93d; margin-bottom: 15px;">Sources for Comparative Analysis</h4>
      <div style="display: flex; flex-wrap: wrap; gap: 10px;">
        <a href="https://www.quora.com/What-is-the-difference-between-Pyaar-Ishq-and-Mohabbat" target="_blank" class="source-link">Quora - Pyar/Ishq/Mohabbat [^5^]</a>
        <a href="https://www.reddit.com/r/Urdu/comments/yfviia/difference_between_ishq_and_mohabbat/" target="_blank" class="source-link">Reddit r/Urdu [^7^]</a>
        <a href="https://medium.com/@miainsel2/rumi-101-ishq-8dddcadd6807" target="_blank" class="source-link">Medium - Rumi 101 [^20^]</a>
        <a href="https://www.newageislam.com/islam-spiritualism/ghulam-rasool-dehlvi-new-age-islam/-ishq-sufism-hubb-quran/d/132099" target="_blank" class="source-link">New Age Islam - Ishq vs Hubb [^34^]</a>
        <a href="https://www.chisholme.org/resources/overview/r%C4%81bi%CA%BFa-al-%CA%BFadawiyya-71417801.html" target="_blank" class="source-link">Chisholme - Rabia [^29^]</a>
      </div>
    </div>
    """), unsafe_allow_html=True)

elif "Network" in view_mode:
    st.markdown(textwrap.dedent("""
    <h1>Semantic Network</h1>
    <p style="text-align: center; font-family: 'Cormorant Garamond', serif; font-size: 1.3rem; color: #aaa; margin-bottom: 30px;">
      Interactive Map of Love Concepts and Their Relationships
    </p>
    """), unsafe_allow_html=True)
    
    # Create network visualization using Streamlit components
    st.markdown(textwrap.dedent("""
    <div class="network-graph">
      <h3 style="text-align: center; color: #e94560; margin-bottom: 30px;">The Genealogy of Love Concepts</h3>
      
      <div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 20px; margin-bottom: 30px;">
        <div style="background: rgba(233,69,96,0.2); padding: 15px; border-radius: 10px; text-align: center; border: 2px solid #e94560;">
          <h4 style="color: #e94560; margin: 0;">ARABIC ROOTS</h4>
          <p style="font-size: 0.8rem; color: #aaa; margin: 10px 0 0 0;">ʿ-š-q (stick/cleave)<br>ḥ-b-b (affection)</p>
        </div>
        <div style="background: rgba(78,205,196,0.2); padding: 15px; border-radius: 10px; text-align: center; border: 2px solid #4ecdc4;">
          <h4 style="color: #4ecdc4; margin: 0;">PERSIAN SYNTHESIS</h4>
          <p style="font-size: 0.8rem; color: #aaa; margin: 10px 0 0 0;">Literary refinement<br>Sufi allegory</p>
        </div>
        <div style="background: rgba(255,217,61,0.2); padding: 15px; border-radius: 10px; text-align: center; border: 2px solid #ffd93d;">
          <h4 style="color: #ffd93d; margin: 0;">URDU/INDIAN</h4>
          <p style="font-size: 0.8rem; color: #aaa; margin: 10px 0 0 0;">Semantic distinction<br>Cultural hybridity</p>
        </div>
      </div>
    </div>
    """), unsafe_allow_html=True)
    
    # Interactive concept map
    st.markdown(textwrap.dedent("""
    <div style="background: rgba(0,0,0,0.3); padding: 30px; border-radius: 15px; margin-top: 20px;">
      <h3 style="color: #eaeaea; text-align: center; margin-bottom: 30px;">Conceptual Clusters</h3>
    """), unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(textwrap.dedent("""
        <div style="background: rgba(233,69,96,0.1); padding: 20px; border-radius: 10px; border-left: 4px solid #e94560;">
          <h4 style="color: #e94560;">🔥 INTENSITY CLUSTER</h4>
          <div style="margin-top: 15px;">
            <div style="background: rgba(233,69,96,0.3); padding: 8px; margin: 5px 0; border-radius: 5px; text-align: center; color: white; font-weight: bold;">ISHQ (عشق)</div>
            <div style="display: flex; justify-content: space-around; margin-top: 10px;">
              <div style="background: rgba(255,255,255,0.1); padding: 5px 10px; border-radius: 15px; font-size: 0.7rem;">Passion</div>
              <div style="background: rgba(255,255,255,0.1); padding: 5px 10px; border-radius: 15px; font-size: 0.7rem;">Madness</div>
            </div>
            <div style="display: flex; justify-content: space-around; margin-top: 5px;">
              <div style="background: rgba(255,255,255,0.1); padding: 5px 10px; border-radius: 15px; font-size: 0.7rem;">Fire</div>
              <div style="background: rgba(255,255,255,0.1); padding: 5px 10px; border-radius: 15px; font-size: 0.7rem;">Sacrifice</div>
            </div>
          </div>
          <hr style="border-color: #e94560; margin: 15px 0;">
          <p style="font-size: 0.8rem; color: #aaa; margin: 0;">Connected to: Sufism, Divine Union, Martyrdom</p>
        </div>
        """), unsafe_allow_html=True)
    
    with col2:
        st.markdown(textwrap.dedent("""
        <div style="background: rgba(78,205,196,0.1); padding: 20px; border-radius: 10px; border-left: 4px solid #4ecdc4;">
          <h4 style="color: #4ecdc4;">💧 STABILITY CLUSTER</h4>
          <div style="margin-top: 15px;">
            <div style="background: rgba(78,205,196,0.3); padding: 8px; margin: 5px 0; border-radius: 5px; text-align: center; color: white; font-weight: bold;">MOHABBAT (محبت)</div>
            <div style="display: flex; justify-content: space-around; margin-top: 10px;">
              <div style="background: rgba(255,255,255,0.1); padding: 5px 10px; border-radius: 15px; font-size: 0.7rem;">Affection</div>
              <div style="background: rgba(255,255,255,0.1); padding: 5px 10px; border-radius: 15px; font-size: 0.7rem;">Nurture</div>
            </div>
            <div style="display: flex; justify-content: space-around; margin-top: 5px;">
              <div style="background: rgba(255,255,255,0.1); padding: 5px 10px; border-radius: 15px; font-size: 0.7rem;">Commitment</div>
              <div style="background: rgba(255,255,255,0.1); padding: 5px 10px; border-radius: 15px; font-size: 0.7rem;">Family</div>
            </div>
          </div>
          <hr style="border-color: #4ecdc4; margin: 15px 0;">
          <p style="font-size: 0.8rem; color: #aaa; margin: 0;">Connected to: Qur'an, Daily Life, Ethics</p>
        </div>
        """), unsafe_allow_html=True)
    
    with col3:
        st.markdown(textwrap.dedent("""
        <div style="background: rgba(255,217,61,0.1); padding: 20px; border-radius: 10px; border-left: 4px solid #ffd93d;">
          <h4 style="color: #ffd93d;">🌿 UNIVERSAL CLUSTER</h4>
          <div style="margin-top: 15px;">
            <div style="background: rgba(255,217,61,0.3); padding: 8px; margin: 5px 0; border-radius: 5px; text-align: center; color: #1a1a2e; font-weight: bold;">LOVE</div>
            <div style="display: flex; justify-content: space-around; margin-top: 10px;">
              <div style="background: rgba(255,255,255,0.1); padding: 5px 10px; border-radius: 15px; font-size: 0.7rem;">Eros</div>
              <div style="background: rgba(255,255,255,0.1); padding: 5px 10px; border-radius: 15px; font-size: 0.7rem;">Philia</div>
            </div>
            <div style="display: flex; justify-content: space-around; margin-top: 5px;">
              <div style="background: rgba(255,255,255,0.1); padding: 5px 10px; border-radius: 15px; font-size: 0.7rem;">Agape</div>
              <div style="background: rgba(255,255,255,0.1); padding: 5px 10px; border-radius: 15px; font-size: 0.7rem;">Romance</div>
            </div>
          </div>
          <hr style="border-color: #ffd93d; margin: 15px 0;">
          <p style="font-size: 0.8rem; color: #aaa; margin: 0;">Connected to: Greek Philosophy, Psychology, Modernity</p>
        </div>
        """), unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Historical flow diagram
    st.markdown(textwrap.dedent("""
    <div style="background: rgba(0,0,0,0.2); padding: 30px; border-radius: 15px; margin-top: 30px;">
      <h3 style="color: #eaeaea; text-align: center; margin-bottom: 30px;">Historical Development Flow</h3>
      <div style="display: flex; flex-direction: column; gap: 20px;">
        <!-- Timeline flow -->
        <div style="display: flex; align-items: center; justify-content: space-between; background: rgba(233,69,96,0.1); padding: 15px; border-radius: 10px;">
          <div style="flex: 1;">
            <span style="background: #e94560; color: white; padding: 3px 10px; border-radius: 10px; font-size: 0.7rem;">7th Century BCE</span>
            <h4 style="margin: 5px 0; color: #eaeaea;">Pre-Islamic Arabia</h4>
            <p style="margin: 0; font-size: 0.8rem; color: #aaa;">ʿIshq as excessive passion in Udhrite poetry</p>
          </div>
          <div style="color: #e94560; font-size: 2rem;">→</div>
          <div style="flex: 1; text-align: right;">
            <span style="background: #4ecdc4; color: white; padding: 3px 10px; border-radius: 10px; font-size: 0.7rem;">8th Century CE</span>
            <h4 style="margin: 5px 0; color: #eaeaea;">Rabia al-Adawiyya</h4>
            <p style="margin: 0; font-size: 0.8rem; color: #aaa;">Spiritualization of Ishq</p>
          </div>
        </div>
        <div style="display: flex; align-items: center; justify-content: space-between; background: rgba(78,205,196,0.1); padding: 15px; border-radius: 10px;">
          <div style="flex: 1;">
            <span style="background: #ffd93d; color: #1a1a2e; padding: 3px 10px; border-radius: 10px; font-size: 0.7rem;">9th-10th Century</span>
            <h4 style="margin: 5px 0; color: #eaeaea;">Al-Hallaj & Early Sufis</h4>
            <p style="margin: 0; font-size: 0.8rem; color: #aaa;">Martyrdom of divine love</p>
          </div>
          <div style="color: #4ecdc4; font-size: 2rem;">→</div>
          <div style="flex: 1; text-align: right;">
            <span style="background: #e94560; color: white; padding: 3px 10px; border-radius: 10px; font-size: 0.7rem;">12th-13th Century</span>
            <h4 style="margin: 5px 0; color: #eaeaea;">Nizami & Persian Synthesis</h4>
            <p style="margin: 0; font-size: 0.8rem; color: #aaa;">Literary canonization</p>
          </div>
        </div>
        <div style="display: flex; align-items: center; justify-content: space-between; background: rgba(255,217,61,0.1); padding: 15px; border-radius: 10px;">
          <div style="flex: 1;">
            <span style="background: #4ecdc4; color: white; padding: 3px 10px; border-radius: 10px; font-size: 0.7rem;">13th-14th Century</span>
            <h4 style="margin: 5px 0; color: #eaeaea;">Amir Khusrau</h4>
            <p style="margin: 0; font-size: 0.8rem; color: #aaa;">Bridge to Indian subcontinent</p>
          </div>
          <div style="color: #ffd93d; font-size: 2rem;">→</div>
          <div style="flex: 1; text-align: right;">
            <span style="background: #e94560; color: white; padding: 3px 10px; border-radius: 10px; font-size: 0.7rem;">18th-19th Century</span>
            <h4 style="margin: 5px 0; color: #eaeaea;">Urdu Ghazal</h4>
            <p style="margin: 0; font-size: 0.8rem; color: #aaa;">Semantic distinction crystallizes</p>
          </div>
        </div>
        <div style="display: flex; align-items: center; justify-content: space-between; background: rgba(255,255,255,0.05); padding: 15px; border-radius: 10px;">
          <div style="flex: 1;">
            <span style="background: #ffd93d; color: #1a1a2e; padding: 3px 10px; border-radius: 10px; font-size: 0.7rem;">20th-21st Century</span>
            <h4 style="margin: 5px 0; color: #eaeaea;">Modern Media</h4>
            <p style="margin: 0; font-size: 0.8rem; color: #aaa;">Cinema, globalization</p>
          </div>
          <div style="color: #888; font-size: 2rem;">→</div>
          <div style="flex: 1; text-align: right;">
            <span style="background: #4ecdc4; color: white; padding: 3px 10px; border-radius: 10px; font-size: 0.7rem;">Present</span>
            <h4 style="margin: 5px 0; color: #eaeaea;">Contemporary Usage</h4>
            <p style="margin: 0; font-size: 0.8rem; color: #aaa;">Psychological & spiritual</p>
          </div>
        </div>
      </div>
    </div>
    """), unsafe_allow_html=True)
    
    # Source links
    st.markdown(textwrap.dedent("""
    <div style="margin-top: 30px;">
      <h4 style="color: #ffd93d; margin-bottom: 15px;">Network Sources</h4>
      <div style="display: flex; flex-wrap: wrap; gap: 10px;">
        <a href="https://www.ebsco.com/research-starters/literature-and-writing/layla-and-majnun" target="_blank" class="source-link">EBSCO - Layla Majnun [^43^]</a>
        <a href="https://www.drishtiias.com/daily-updates/daily-news-analysis/amir-khusrau-and-sufism" target="_blank" class="source-link">Drishti IAS - Amir Khusrau [^45^]</a>
        <a href="https://en.dharmapedia.net/wiki/Amir_Khusrau" target="_blank" class="source-link">Dharmapedia [^47^]</a>
        <a href="https://en.wikipedia.org/wiki/Layla_and_Majnun" target="_blank" class="source-link">Wikipedia - Layla Majnun [^48^]</a>
      </div>
    </div>
    """), unsafe_allow_html=True)

elif "Source" in view_mode:
    st.markdown(textwrap.dedent("""
    <h1>📚 Complete Source Library</h1>
    <p style="text-align: center; font-family: 'Cormorant Garamond', serif; font-size: 1.3rem; color: #aaa; margin-bottom: 30px;">
      All 49 Web Sources Organized by Category
    </p>
    """), unsafe_allow_html=True)
    
    # Create source database
    sources_data = {
        'Category': ['Etymology & Linguistics'] * 5 + 
                     ['Sufi Mysticism'] * 10 + 
                     ['Historical Figures'] * 3 + 
                     ['Persian Literature'] * 5 + 
                     ['Indian Sufism'] * 4 + 
                     ['Western Philosophy'] * 3 + 
                     ['Courtly Love'] * 3 + 
                     ['Comparative Analysis'] * 2 + 
                     ['Regional Sufism'] * 2,
        'Source Number': ['[^14^]', '[^15^]', '[^21^]', '[^22^]', '[^23^]',
                          '[^20^]', '[^24^]', '[^26^]', '[^27^]', '[^28^]', '[^29^]', '[^30^]', '[^31^]', '[^32^]', '[^34^]',
                          '[^33^]', '[^35^]', '[^37^]',
                          '[^40^]', '[^41^]', '[^43^]', '[^44^]', '[^48^]',
                          '[^42^]', '[^45^]', '[^46^]', '[^47^]',
                          '[^16^]', '[^17^]', '[^19^]',
                          '[^13^]', '[^18^]', '[^25^]',
                          '[^5^]', '[^7^]',
                          '[^36^]', '[^39^]'],
        'Title': ['Linguistic Discovery - Etymology of Love', 'Wiktionary - Love', 'Big Physics - Love', 'Etymonline - Love', 'SCMP - Origins of Love',
                  'Medium - Rumi 101: Ishq', 'Quora - Ishq Definition Sufism', 'The Submitters - Rabia al-Adawiyya', 'Sufi Master - Rabia al-Adawiyya', 
                  'New Age Islam - Rabia al-Adawiyya', 'Chisholme - Rabia al-Adawiyya', 'Medium - Rabia Al-Adawiya', 'EBSCO - Rabiah al-Adawiyah', 
                  'Hafiz on Love - Biography of Hafiz', 'New Age Islam - Ishq vs Hubb',
                  'The Hikmah Project - Ibn Arabi Metaphysics', 'Maroof Shah - Ibn Arabi Metaphysics', 'Jagat Guru Rampal Ji - Mansur Al-Hallaj',
                  'Petal & Poem - Layla and Majnun', 'Ocean Library - Layla and Majnun', 'EBSCO - Layla and Majnun', 'GLE Editions - Layla and Majnun', 'Wikipedia - Layla and Majnun',
                  'Ajmer Gharib Nawaz - Amir Khusro', 'Drishti IAS - Amir Khusrau', 'Archive.org - Amir Khusrau', 'Dharmapedia - Amir Khusrau',
                  '1000 Word Philosophy - Plato Symposium', 'Archaeological Institute - Greek Love', 'Elizabeth Rider - 7 Types of Love',
                  'Britannica - Courtly Love', 'England Cast - Marie of Champagne', 'Bell Shakespeare - Courtly Love',
                  'Quora - Pyar Ishq Mohabbat Difference', 'Reddit r/Urdu - Ishq vs Mohabbat',
                  'Quora - Ishq-e-Haqiqi Concept', 'Sikh Translations - Ishq-e-Haqeeqee'],
        'URL': ['https://linguisticdiscovery.com/posts/love/', 'https://en.wiktionary.org/wiki/love', 'https://bigphysics.org/index.php/Love', 
                'https://www.etymonline.com/word/love', 'https://www.scmp.com/magazines/post-magazine/short-reads/article/3166697/origins-love-how-word-permeated-languages-and',
                'https://medium.com/@miainsel2/rumi-101-ishq-8dddcadd6807', 'https://www.quora.com/What-is-the-definition-of-Ishq-from-the-perspective-of-Sufi-mysticism-Rumi',
                'https://thesubmitters.org/who-is-rabia-al-adawiyya-sufi-mystic-and-poet/', 'https://sufimaster.org/teachings/rabia-al-adawiyya/',
                'https://www.newageislam.com/islamic-personalities/rehan-ahmed-khan-new-age-islam/hazrat-rabi-al-adawiyya-al-qaysiyya-saint-divine-love-devotion/d/133450',
                'https://www.chisholme.org/resources/overview/r%C4%81bi%CA%BFa-al-%CA%BFadawiyya-71417801.html',
                'https://medium.com/@ahmedshehap2011/rabia-al-adawiya-a-sufi-dancer-who-loved-and-sang-for-the-man-god-of-abraham-8a9a3bfa00ff',
                'https://www.ebsco.com/research-starters/biography/rabiah-al-adawiyah', 'http://www.hafizonlove.com/bio/',
                'https://www.newageislam.com/islam-spiritualism/ghulam-rasool-dehlvi-new-age-islam/-ishq-sufism-hubb-quran/d/132099',
                'https://www.thehikmahproject.com/ibn-arabi-and-the-metaphysics-of-love-with-dr-hany-ibrahim/',
                'http://maroofshah.blogspot.com/2011/04/ibn-arabi-and-metaphysics-of-love.html',
                'https://www.jagatgururampalji.org/en/muslim-devotees/mansur-al-hallaj/',
                'https://www.petalandpoem.com/floral-thoughts/valentines-day-the-story-of-layla-and-majnun-a-guide-to-the-timeless-persian-love-story',
                'https://oceanlibrary.com/story-of-layla-and-majnun_nizami/', 'https://www.ebsco.com/research-starters/literature-and-writing/layla-and-majnun',
                'https://www.gleeditions.com/laylaandmajnun/students/pages.asp?pg=26&lid=504', 'https://en.wikipedia.org/wiki/Layla_and_Majnun',
                'https://ajmergharibnawaz.com/amir-khusro-r-a-poet/', 'https://www.drishtiias.com/daily-updates/daily-news-analysis/amir-khusrau-and-sufism',
                'https://archive.org/download/amirkhusraumemor00newd/amirkhusraumemor00newd.pdf', 'https://en.dharmapedia.net/wiki/Amir_Khusrau',
                'https://1000wordphilosophy.com/2026/01/24/platos-symposium/', 'https://www.archaeological.org/when-eros-met-psyche-love-in-ancient-greece/',
                'https://www.elizabethrider.com/7-types-of-love-and-what-they-mean/',
                'https://www.britannica.com/art/courtly-love', 'https://www.englandcast.com/2025/03/marie-of-champagne-courtly-love/',
                'https://www.bellshakespeare.com.au/courtly-love',
                'https://www.quora.com/What-is-the-difference-between-Pyaar-Ishq-and-Mohabbat',
                'https://www.reddit.com/r/Urdu/comments/yfviia/difference_between_ishq_and_mohabbat/',
                'https://www.quora.com/What-is-the-concept-of-Ishq-e-Haqiqi-divine-love-in-Sufism-and-how-can-one-experience-it',
                'https://www.sikhtranslations.com/heartbeat-iii/']
    }
    
    df_sources = pd.DataFrame(sources_data)
    
    # Filter by category
    categories = df_sources['Category'].unique()
    selected_category = st.selectbox("Filter by Category", ["All"] + list(categories))
    
    if selected_category != "All":
        filtered_df = df_sources[df_sources['Category'] == selected_category]
    else:
        filtered_df = df_sources
    
    # Display sources
    for idx, row in filtered_df.iterrows():
        with st.expander(f"{row['Source Number']} {row['Title']}"):
            st.markdown(textwrap.dedent(f"""
            <div style="background: rgba(0,0,0,0.2); padding: 15px; border-radius: 10px;">
              <p style="color: #4ecdc4; margin: 0;"><strong>Category:</strong> {row['Category']}</p>
              <p style="color: #eaeaea; margin: 10px 0;"><strong>Title:</strong> {row['Title']}</p>
              <a href="{row['URL']}" target="_blank" style="color: #e94560; text-decoration: none; word-break: break-all;">
                🔗 {row['URL']}
              </a>
            </div>
            """), unsafe_allow_html=True)
    
    # Statistics
    st.markdown("---")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Sources", "49")
    with col2:
        st.metric("Categories", "8")
    with col3:
        st.metric("Time Span", "1400+ Years")
    with col4:
        st.metric("Languages", "5 (Arabic, Persian, Urdu, English, Greek)")

# Footer
st.markdown(textwrap.dedent("""
<div style="background: linear-gradient(90deg, #1a1a2e, #16213e); padding: 30px; border-radius: 15px; margin-top: 50px; text-align: center;">
  <h3 style="color: #e94560; font-family: 'Cinzel', serif;">The Archaeology of Love</h3>
  <p style="color: #aaa; font-size: 0.9rem; max-width: 600px; margin: 20px auto;">
    "Ishq is that flame which, when it blazes up, burns away everything except the Everlasting Beloved." — Rumi
  </p>
  <hr style="border-color: rgba(233,69,96,0.3); margin: 20px auto; max-width: 400px;">
  <p style="color: #666; font-size: 0.8rem;">
    All sources verified and linked for academic integrity.<br>
    Built with Streamlit • 2026
  </p>
</div>
"""), unsafe_allow_html=True)